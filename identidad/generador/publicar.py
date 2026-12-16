"""Arma la carpeta publicar/ para Cloudflare Pages (proyecto almost-normal-labs).
Uso:  py -3.14 identidad/generador/publicar.py
      npx wrangler pages deploy publicar --project-name almost-normal-labs --branch main

Portada (/) = Frecuencia v3. Las demás versiones quedan en /diseno/, /versiones/ y /original.
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB, DST = ROOT / 'web', ROOT / 'publicar'

if DST.exists():
    shutil.rmtree(DST)
shutil.copytree(WEB, DST, ignore=shutil.ignore_patterns('LEEME.md', '_capturas-*'))

# la página estática original pasa a /original
(DST / 'index.html').rename(DST / 'original.html')

# v3 como portada: sus rutas relativas suben un nivel
v3 = (WEB / 'diseno' / 'b-frecuencia-v3.html').read_text(encoding='utf-8')
v3 = (v3.replace('../fonts/', 'fonts/').replace('../favicon.svg', 'favicon.svg')
        .replace('href="index.html">Otras versiones', 'href="diseno/">Otras versiones'))
(DST / 'index.html').write_text(v3, encoding='utf-8')

files = [p for p in DST.rglob('*') if p.is_file()]
print(len(files), 'archivos,', sum(p.stat().st_size for p in files) // 1024, 'KB en', DST)
