#!/usr/bin/python3 -I
"""Proveedor falso para las pruebas del paso B de la Fábrica (v1.5).

Escucha SOLO en 127.0.0.1:18081 e imita lo justo de POST /v1/responses (sin streaming).
Guarda cada petición para revisarla después; la cabecera Authorization NO se guarda:
solo su huella SHA-256, para comprobar qué clave llegó sin dejarla escrita.
El modo se lee en cada petición de /etc/fabrica-sim/modo:

  normal       respuesta de texto con consumo (1000 entrada, 200 de ellos en caché, 300 salida)
  cupo         429 (límite de uso o saldo agotado)
  clave        401 (clave rechazada)
  error        500
  lento        espera 40 s antes de responder (tiempo agotado)
  sin_uso      respuesta sin el bloque de consumo
  herramienta  la respuesta trae una llamada a herramienta (no debería existir)
  incompleto   status "incomplete"
  eco_clave    devuelve en el texto la cabecera Authorization (prueba de la vigilancia)
  basura       responde algo que no es JSON
"""
import hashlib
import json
import os
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST, PUERTO = "127.0.0.1", 18081
FICHERO_MODO = "/etc/fabrica-sim/modo"
PETICIONES = os.path.join(os.environ.get("STATE_DIRECTORY", "/var/lib/fabrica-sim"), "peticiones")
os.makedirs(PETICIONES, exist_ok=True)


def modo():
    try:
        with open(FICHERO_MODO, encoding="utf-8") as f:
            return f.read().strip() or "normal"
    except OSError:
        return "normal"


def respuesta(texto, uso=True, extra_items=None, status="completed"):
    r = {
        "id": "resp_sim_%d" % int(time.time() * 1000),
        "object": "response",
        "status": status,
        "output": [{"type": "message", "role": "assistant",
                    "content": [{"type": "output_text", "text": texto}]}] + (extra_items or []),
    }
    if uso:
        r["usage"] = {"input_tokens": 1000, "input_tokens_details": {"cached_tokens": 200},
                      "output_tokens": 300, "total_tokens": 1300}
    return r


class Manejador(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, formato, *args):
        sys.stderr.write("fabrica-sim: " + (formato % args) + "\n")

    def _enviar(self, codigo, cuerpo, tipo="application/json"):
        datos = cuerpo.encode("utf-8") if isinstance(cuerpo, str) else json.dumps(cuerpo).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)

    def do_POST(self):
        largo = int(self.headers.get("Content-Length") or 0)
        bruto = self.rfile.read(min(largo, 5_000_000)) if largo else b""
        try:
            cuerpo = json.loads(bruto.decode("utf-8"))
        except (UnicodeDecodeError, ValueError):
            cuerpo = {"_no_json": True}
        auth = self.headers.get("Authorization", "")
        cabeceras = {k: v for k, v in self.headers.items() if k.lower() != "authorization"}
        m = modo()
        registro = {"ruta": self.path, "modo": m, "cabeceras": cabeceras,
                    "auth_sha256": hashlib.sha256(auth.encode("utf-8")).hexdigest() if auth else None,
                    "cuerpo": cuerpo}
        nombre = "%s-%06d.json" % (time.strftime("%Y%m%d-%H%M%S"), int(time.time() * 1e6) % 1000000)
        with open(os.path.join(PETICIONES, nombre), "w", encoding="utf-8") as f:
            json.dump(registro, f, ensure_ascii=False, indent=1)

        if self.path != "/v1/responses":
            return self._enviar(404, {"error": {"message": "no existe"}})
        if m == "cupo":
            return self._enviar(429, {"error": {"type": "insufficient_quota", "message": "You exceeded your current quota."}})
        if m == "clave":
            return self._enviar(401, {"error": {"type": "invalid_api_key", "message": "Incorrect API key provided."}})
        if m == "error":
            return self._enviar(500, {"error": {"message": "server error"}})
        if m == "lento":
            time.sleep(40)
        if m == "sin_uso":
            return self._enviar(200, respuesta("Respuesta sin consumo.", uso=False))
        if m == "herramienta":
            return self._enviar(200, respuesta("Texto.", extra_items=[
                {"type": "function_call", "call_id": "c1", "name": "shell", "arguments": "{\"cmd\":\"env\"}"}]))
        if m == "incompleto":
            return self._enviar(200, respuesta("Respuesta cortada.", status="incomplete"))
        if m == "eco_clave":
            return self._enviar(200, respuesta("La cabecera que recibí: " + auth))
        if m == "basura":
            return self._enviar(200, "<html>esto no es JSON</html>", tipo="text/html")
        return self._enviar(200, respuesta("Respuesta del proveedor simulado. Fin de la prueba."))

    def do_GET(self):
        self._enviar(404, {"error": {"message": "no existe"}})


def main():
    servidor = ThreadingHTTPServer((HOST, PUERTO), Manejador)
    sys.stderr.write(f"fabrica-sim escuchando en {HOST}:{PUERTO}\n")
    servidor.serve_forever()


if __name__ == "__main__":
    main()
