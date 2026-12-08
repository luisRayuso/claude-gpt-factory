#!/home/fabricabot/venv/bin/python
"""md2pdf.py ENTRADA.md SALIDA.pdf [TITULO] -- convierte un informe Markdown en un PDF legible
(A4, tablas con bordes, letra de 11 pt). Usa Chromium de playwright (venv de fabricabot). 06/12/2026."""
import html
import re
import sys

import markdown
import subprocess

CSS = """
@page { size: A4; margin: 18mm 16mm; }
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 11pt; line-height: 1.45; color: #1d1d1f; }
h1 { font-size: 19pt; color: #0b3d63; border-bottom: 2px solid #0b3d63; padding-bottom: 4px; }
h2 { font-size: 14.5pt; color: #0b3d63; margin-top: 18px; }
h3 { font-size: 12pt; color: #333; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 14px; font-size: 9.5pt; page-break-inside: auto; }
th, td { border: 1px solid #b8c4ce; padding: 4px 6px; text-align: left; vertical-align: top; }
th { background: #e8eef3; }
tr { page-break-inside: avoid; }
code { font-size: 9.5pt; background: #f2f2f2; padding: 0 3px; }
a { color: #0b5cad; word-break: break-all; }
.pie { margin-top: 24px; font-size: 8.5pt; color: #777; border-top: 1px solid #ccc; padding-top: 4px; }
"""


def main():
    entrada, salida = sys.argv[1], sys.argv[2]
    titulo = sys.argv[3] if len(sys.argv) > 3 else "Informe de la Fabrica"
    with open(entrada, encoding="utf-8") as f:
        lineas = f.read().splitlines()
    # Markdown "estricto" necesita una linea en blanco antes de cada lista; los informes no siempre la ponen
    arreglado, anterior = [], ""
    for l in lineas:
        es_lista = bool(re.match(r"^\s*([-*+]|\d+[.)])\s+", l))
        anterior_lista = bool(re.match(r"^\s*([-*+]|\d+[.)])\s+", anterior))
        if es_lista and anterior.strip() and not anterior_lista and not anterior.lstrip().startswith("|"):
            arreglado.append("")
        arreglado.append(l)
        anterior = l
    cuerpo = markdown.markdown("\n".join(arreglado), extensions=["tables", "sane_lists", "fenced_code"])
    pagina = (f"<!DOCTYPE html><html lang='es'><head><meta charset='utf-8'><title>{html.escape(titulo)}</title>"
              f"<style>{CSS}</style></head><body>{cuerpo}"
              f"<div class='pie'>Fabrica IA · {html.escape(titulo)}</div></body></html>")
    # 08/12 paso I: Chromium ya no corre con el usuario del bot (que tiene las claves), sino con fabricapdf
    r = subprocess.run(["sudo", "-n", "-u", "fabricapdf", "/usr/local/lib/fabrica-pdf/html2pdf"],
                       input=pagina.encode("utf-8"), capture_output=True, timeout=170)
    if r.returncode != 0 or not r.stdout.startswith(b"%PDF-"):
        sys.stderr.write("md2pdf: no se pudo hacer el PDF: " + r.stderr.decode("utf-8", "replace")[-300:] + "\n")
        sys.exit(1)
    with open(salida, "wb") as f:
        f.write(r.stdout)
    print(salida)


if __name__ == "__main__":
    main()
