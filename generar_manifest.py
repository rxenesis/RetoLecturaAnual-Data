"""Regenera el manifiesto desde los JSON locales, sin modificar los datos."""
import argparse
import hashlib
import json
from pathlib import Path

raiz = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("version")
args = parser.parse_args()
archivos = []
for ruta in sorted((raiz / "data").glob("*.json")):
    contenido = ruta.read_bytes()
    json.loads(contenido.decode("utf-8-sig"))
    archivos.append({"nombre": ruta.name, "ruta": ruta.relative_to(raiz).as_posix(),
                     "bytes": len(contenido), "sha256": hashlib.sha256(contenido).hexdigest()})
if not archivos or not (raiz / "data/estructura_biblica_rvr1960.json").is_file():
    raise SystemExit("Faltan datos requeridos")
manifest = {"version_esquema": 1, "version_datos": args.version, "archivos": archivos}
(raiz / "manifest.json").write_bytes((json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
print(f"Manifiesto generado: {len(archivos)} archivos")
