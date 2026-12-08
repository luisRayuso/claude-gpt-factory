#!/usr/bin/python3 -u
"""Lanzador de estudios de la Fabrica SIN Telegram (08/12/2026).

Hace EXACTAMENTE el mismo flujo que el bot al recibir un encargo: reutiliza bot.trabajar() tal cual
(misma carpeta FABRICA/estudios/<fecha-hora-tema>/, mismo PROTOCOLO, modelo, herramientas, tope de horas,
AVANCE.md, PDF con md2pdf, DESTINO.txt, copia al cliente y gasto al final). Lo unico que cambia es que los
avisos se escriben en un fichero de registro en vez de mandarse a Telegram. La API de Telegram queda
bloqueada: cualquier intento de llamarla falla.

Uso: estudio_cli.py "texto del encargo"      (o:  estudio_cli.py -f fichero_con_el_encargo.txt)
Registro de avisos: /home/fabricabot/fabrica-bot/avisos.log
"""
import sys
import threading
from datetime import datetime

sys.path.insert(0, "/home/fabricabot/fabrica-bot")
import bot  # noqa: E402  (solo lee telegram.txt; no llama a Telegram al importarse)

REGISTRO = "/home/fabricabot/fabrica-bot/avisos.log"
_cerrojo = threading.Lock()


def anotar(texto):
    marca = datetime.now(bot.ZONA).strftime("%Y-%m-%d %H:%M:%S")
    with _cerrojo, open(REGISTRO, "a", encoding="utf-8") as f:
        for linea in str(texto).splitlines() or [""]:
            f.write(f"{marca} {linea}\n")
    print(f"{marca} {texto}", flush=True)


def sin_telegram(*args, **kwargs):
    raise RuntimeError("Telegram bloqueado en estudio_cli (fase 5): no se llama a la API de Telegram")


def mandar_fichero(ruta, titulo=""):
    anotar(f"[FICHERO] {titulo} -> {ruta}")


bot.tg = sin_telegram
bot.decir = anotar
bot.mandar_fichero = mandar_fichero


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "-f":
        texto = open(sys.argv[2], encoding="utf-8").read().strip()
    elif len(sys.argv) == 2:
        texto = sys.argv[1].strip()
    else:
        print(__doc__)
        sys.exit(2)
    if len(texto) < 15:
        print("Encargo demasiado corto")
        sys.exit(2)
    anotar("=== estudio_cli: inicio (sin Telegram) ===")
    threading.Thread(target=bot.vigilar_avance, daemon=True).start()
    bot.trabajar(texto)
    anotar("=== estudio_cli: fin ===")


if __name__ == "__main__":
    main()
