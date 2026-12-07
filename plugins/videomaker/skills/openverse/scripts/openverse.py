#!/usr/bin/env python3
"""Busca y baja imágenes y audios con licencia abierta desde Openverse (api.openverse.org).

Solo usa la biblioteca estándar de Python. No necesita clave.

  python openverse.py buscar audio "whoosh" [--licencia libre|comercial|todas] [--n 8]
  python openverse.py buscar imagen "paper texture" [--formato vertical|horizontal|cuadrado]
  python openverse.py bajar audio <ID> --a CARPETA_DEL_PROYECTO/audio/sfx
  python openverse.py bajar imagen <ID> --a CARPETA_DEL_PROYECTO/img/openverse

"bajar" guarda el archivo y agrega su crédito a creditos.md en la carpeta de destino.
"""
import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request

API = os.environ.get("OPENVERSE_API", "https://api.openverse.org/v1").rstrip("/")
UA = "videomaker-openverse/1.0"
RUTA = {"audio": "audio", "imagen": "images"}
# libre: sin atribución obligatoria (CC0 y dominio público). comercial: se puede usar en trabajos comerciales y modificar.
LICENCIAS = {"libre": {"license": "cc0,pdm"}, "comercial": {"license_type": "commercial,modification"}, "todas": {}}
FORMATO = {"vertical": "tall", "horizontal": "wide", "cuadrado": "square"}


def pedir(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def buscar(tipo, consulta, licencia, n, formato):
    q = {"q": consulta, "page_size": str(n), "mature": "false"}
    q.update(LICENCIAS[licencia])
    if tipo == "imagen" and formato:
        q["aspect_ratio"] = FORMATO[formato]
    datos = pedir(f"{API}/{RUTA[tipo]}/?{urllib.parse.urlencode(q)}")
    filas = []
    for r in datos.get("results", []):
        fila = {"id": r.get("id"), "titulo": r.get("title"), "licencia": f"{r.get('license')} {r.get('license_version') or ''}".strip(),
                "autor": r.get("creator"), "fuente": r.get("source"), "archivo": r.get("filetype")}
        if tipo == "audio":
            fila["segundos"] = round((r.get("duration") or 0) / 1000, 2)
        else:
            fila["tamano"] = f"{r.get('width')}x{r.get('height')}"
        filas.append(fila)
    print(json.dumps({"total": datos.get("result_count"), "resultados": filas}, ensure_ascii=False, indent=2))


def nombre_seguro(texto):
    s = re.sub(r"[^a-zA-Z0-9]+", "-", (texto or "sin-titulo").lower()).strip("-")
    return s[:50] or "sin-titulo"


def bajar(tipo, ident, destino):
    r = pedir(f"{API}/{RUTA[tipo]}/{urllib.parse.quote(ident)}/")
    url = r.get("url")
    if not url:
        sys.exit("Openverse no trae el archivo de este resultado; elige otro.")
    ext = (r.get("filetype") or os.path.splitext(urllib.parse.urlparse(url).path)[1].lstrip(".") or "bin").lower()
    os.makedirs(destino, exist_ok=True)
    ruta = os.path.join(destino, f"{nombre_seguro(r.get('title'))}-{ident[:8]}.{ext}")
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as resp, open(ruta, "wb") as f:
        f.write(resp.read())
    credito = r.get("attribution") or f"\"{r.get('title')}\" de {r.get('creator')}, {r.get('license')} {r.get('license_version') or ''}"
    with open(os.path.join(destino, "creditos.md"), "a", encoding="utf-8") as f:
        f.write(f"- {os.path.basename(ruta)}: {credito} ({r.get('foreign_landing_url') or url})\n")
    print(json.dumps({"archivo": ruta, "licencia": r.get("license"), "credito": credito}, ensure_ascii=False, indent=2))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="accion", required=True)
    b = sub.add_parser("buscar")
    b.add_argument("tipo", choices=RUTA)
    b.add_argument("consulta")
    b.add_argument("--licencia", choices=LICENCIAS, default="libre")
    b.add_argument("--n", type=int, default=8)
    b.add_argument("--formato", choices=FORMATO)
    d = sub.add_parser("bajar")
    d.add_argument("tipo", choices=RUTA)
    d.add_argument("id")
    d.add_argument("--a", dest="destino", required=True)
    a = p.parse_args()
    try:
        if a.accion == "buscar":
            buscar(a.tipo, a.consulta, a.licencia, max(1, min(a.n, 50)), a.formato)
        else:
            bajar(a.tipo, a.id, a.destino)
    except urllib.error.HTTPError as e:
        sys.exit(f"Openverse respondió {e.code}. Si es 429, espera un minuto y vuelve a intentar.")
    except urllib.error.URLError as e:
        sys.exit(f"No pude conectar con Openverse: {e.reason}")


if __name__ == "__main__":
    main()
