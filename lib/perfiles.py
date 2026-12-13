"""Perfiles de proveedor y cálculo de costes de la Fábrica (v1.5, paso B).

Lo usan el trabajador (usuario fabrica) y fabrica-preparar / fabrica-limpiar (root).
Un perfil que no pasa TODAS las comprobaciones no se usa: se bloquea el intento.
"""
import ipaddress
import json
import math
import re
import urllib.parse

RUTA_PERFILES = "/etc/fabrica/perfiles.json"
RUTA_CONFIG = "/etc/fabrica/fabrica.json"
RE_ID = re.compile(r"^[0-9]{8}-[0-9]{6}-[a-f0-9]{8}$")
RE_NOMBRE = re.compile(r"^[a-z0-9][a-z0-9-]{0,40}$")
MAX_BYTES_EXPEDIENTE = 1_000_000
MAX_BYTES_RESPUESTA = 2_000_000
CLASES = {"ficticio", "propio_sin_datos", "tercero_sin_datos_autorizado", "tercero_confidencial", "con_datos_reales"}
CLASES_QUE_NUNCA_SALEN = {"tercero_confidencial", "con_datos_reales"}

CAMPOS = {
    "proveedor": str, "base_url": str, "modelo": str, "credencial": str,
    "precio_entrada_mtok": (int, float), "precio_cache_mtok": (int, float), "precio_salida_mtok": (int, float),
    "max_entrada_tokens": int, "max_salida_tokens": int, "tiempo_max_s": int,
    "clases": list, "activo": bool,
}
OPCIONALES = {"proxy": str, "simulador": bool, "nota": str,
              # Buscador web del proveedor (06/12/2026). La búsqueda la hace el proveedor en sus
              # servidores: el trabajador sigue hablando SOLO con su destino, por el proxy.
              "busquedas_max": int, "precio_busqueda": (int, float), "tokens_por_busqueda": int,
              # 13/12/2026 revision de codigo: esfuerzo de razonamiento de GPT (menos = mas rapido y barato)
              "razonamiento": str}
RAZONAMIENTOS = {"low", "medium", "high"}


class ErrorPerfil(Exception):
    pass


def _leer(ruta):
    try:
        with open(ruta, encoding="utf-8") as f:
            return json.load(f)
    except OSError as e:
        raise ErrorPerfil(f"no se puede leer {ruta}: {type(e).__name__}")
    except ValueError:
        raise ErrorPerfil(f"{ruta} no es JSON válido")


def cargar_config():
    cfg = _leer(RUTA_CONFIG)
    for k, t in (("modelos_permitidos", list), ("destinos_permitidos", list), ("max_por_encargo", (int, float)),
                 ("tope_mensual", (int, float)), ("aviso_mensual", (int, float))):
        if not isinstance(cfg.get(k), t) or isinstance(cfg.get(k), bool):
            raise ErrorPerfil(f"fabrica.json: falta o es incorrecto '{k}'")
    if not 0 < cfg["max_por_encargo"] <= cfg["tope_mensual"]:
        raise ErrorPerfil("fabrica.json: límites incoherentes")
    return cfg


def perfil_valido(nombre, cfg, clase=None):
    """Devuelve el perfil si es válido; si no, ErrorPerfil con el motivo."""
    if not isinstance(nombre, str) or not RE_NOMBRE.match(nombre):
        raise ErrorPerfil("nombre de perfil no válido")
    datos = _leer(RUTA_PERFILES)
    if not isinstance(datos, dict) or datos.get("version") != 1 or not isinstance(datos.get("perfiles"), dict):
        raise ErrorPerfil("perfiles.json mal formado")
    p = datos["perfiles"].get(nombre)
    if p is None:
        raise ErrorPerfil(f"el perfil '{nombre}' no existe")
    if not isinstance(p, dict):
        raise ErrorPerfil(f"perfil '{nombre}' mal formado")
    for k, t in CAMPOS.items():
        v = p.get(k)
        if v is None or not isinstance(v, t) or (t is not bool and isinstance(v, bool)):
            raise ErrorPerfil(f"perfil '{nombre}': falta o es incorrecto '{k}'")
    for k, t in OPCIONALES.items():
        if k in p and not isinstance(p[k], t):
            raise ErrorPerfil(f"perfil '{nombre}': '{k}' incorrecto")
    extra = set(p) - set(CAMPOS) - set(OPCIONALES)
    if extra:
        raise ErrorPerfil(f"perfil '{nombre}': campos desconocidos {sorted(extra)}")
    if not p["activo"]:
        raise ErrorPerfil(f"el perfil '{nombre}' está desactivado")
    if p["modelo"] not in cfg["modelos_permitidos"]:
        raise ErrorPerfil(f"perfil '{nombre}': modelo no permitido")
    if not RE_NOMBRE.match(p["credencial"]):
        raise ErrorPerfil(f"perfil '{nombre}': nombre de credencial no válido")
    for k in ("precio_entrada_mtok", "precio_cache_mtok", "precio_salida_mtok"):
        if not 0 < p[k] < 1000:
            raise ErrorPerfil(f"perfil '{nombre}': precio fuera de rango")
    if not (1 <= p["max_entrada_tokens"] <= 1_000_000 and 1 <= p["max_salida_tokens"] <= 100_000
            and 10 <= p["tiempo_max_s"] <= 900):
        raise ErrorPerfil(f"perfil '{nombre}': límites fuera de rango")
    if "busquedas_max" in p:
        if isinstance(p["busquedas_max"], bool) or not 0 <= p["busquedas_max"] <= 20:
            raise ErrorPerfil(f"perfil '{nombre}': busquedas_max fuera de rango (0-20)")
        if p["busquedas_max"] > 0:
            pb, tb = p.get("precio_busqueda"), p.get("tokens_por_busqueda")
            if pb is None or isinstance(pb, bool) or not 0 < pb < 1:
                raise ErrorPerfil(f"perfil '{nombre}': con buscador hace falta precio_busqueda (0-1 $)")
            if tb is None or isinstance(tb, bool) or not 1 <= tb <= 100_000:
                raise ErrorPerfil(f"perfil '{nombre}': con buscador hace falta tokens_por_busqueda (1-100000)")
    if "razonamiento" in p and p["razonamiento"] not in RAZONAMIENTOS:
        raise ErrorPerfil(f"perfil '{nombre}': razonamiento no valido (low, medium o high)")
    if not p["clases"] or any(c not in CLASES for c in p["clases"]):
        raise ErrorPerfil(f"perfil '{nombre}': clases no válidas")
    if CLASES_QUE_NUNCA_SALEN & set(p["clases"]):
        raise ErrorPerfil(f"perfil '{nombre}': admite clases que nunca pueden salir")
    if clase is not None and clase not in p["clases"]:
        raise ErrorPerfil(f"perfil '{nombre}': no admite documentos de clase '{clase}'")

    # Destino: solo HTTPS a un destino de la lista, o el simulador local si el perfil lo dice
    u = urllib.parse.urlsplit(p["base_url"])
    if u.username or u.password or u.query or u.fragment:
        raise ErrorPerfil(f"perfil '{nombre}': dirección con partes no permitidas")
    if p.get("simulador"):
        if u.scheme != "http" or u.hostname != "127.0.0.1" or u.port is None:
            raise ErrorPerfil(f"perfil '{nombre}': el simulador solo puede estar en http://127.0.0.1:<puerto>")
    else:
        if u.scheme != "https" or (u.port not in (None, 443)):
            raise ErrorPerfil(f"perfil '{nombre}': el destino tiene que ser https en el puerto 443")
        if u.hostname not in cfg["destinos_permitidos"]:
            raise ErrorPerfil(f"perfil '{nombre}': destino no autorizado")
    if "proxy" in p:
        pu = urllib.parse.urlsplit(p["proxy"])
        try:
            local = ipaddress.ip_address(pu.hostname or "").is_loopback
        except ValueError:
            local = False
        if pu.scheme != "http" or not local or pu.port is None or pu.path not in ("", "/"):
            raise ErrorPerfil(f"perfil '{nombre}': el proxy solo puede ser http://127.0.0.1:<puerto>")
    elif not p.get("simulador"):
        raise ErrorPerfil(f"perfil '{nombre}': un proveedor real siempre sale por el proxy")
    return p


def estimar_tokens(datos):
    """Estimación prudente (por exceso): 1 token cada 3 bytes."""
    return math.ceil(len(datos) / 3) + 50


def coste_maximo(p, tok_entrada):
    """Lo máximo que puede costar una llamada: toda la entrada sin caché y la salida al máximo.
    Con buscador: además, todas las búsquedas permitidas y el texto que traen, cobrado como entrada."""
    base = (tok_entrada * p["precio_entrada_mtok"] + p["max_salida_tokens"] * p["precio_salida_mtok"]) / 1_000_000
    n = p.get("busquedas_max", 0)
    if n:
        base += n * (p["precio_busqueda"] + p["tokens_por_busqueda"] * p["precio_entrada_mtok"] / 1_000_000)
    return base


def coste_real(p, uso):
    """Tokens según el consumo que informa el proveedor (incluye el texto de las búsquedas) y,
    aparte, cada búsqueda a su precio."""
    sin_cache = max(uso["entrada"] - uso["cache"], 0)
    coste = (sin_cache * p["precio_entrada_mtok"] + uso["cache"] * p["precio_cache_mtok"]
             + uso["salida"] * p["precio_salida_mtok"]) / 1_000_000
    busquedas = int(uso.get("busquedas") or 0)
    if busquedas:
        coste += busquedas * p.get("precio_busqueda", 0)
    return coste


def extraer_uso(resp):
    u = resp.get("usage") if isinstance(resp, dict) else None
    if not isinstance(u, dict):
        return None
    try:
        entrada = int(u["input_tokens"])
        salida = int(u["output_tokens"])
        cache = int((u.get("input_tokens_details") or {}).get("cached_tokens") or 0)
    except (KeyError, TypeError, ValueError):
        return None
    if entrada < 0 or salida < 0 or not 0 <= cache <= entrada:
        return None
    return {"entrada": entrada, "cache": cache, "salida": salida}
