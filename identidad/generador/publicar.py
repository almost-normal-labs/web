"""Arma la carpeta publicar/ para Cloudflare Pages (proyecto almost-normal-labs).
Uso:  py -3.14 identidad/generador/publicar.py
      npx wrangler pages deploy publicar --project-name almost-normal-labs --branch main

Portada (/) = web/diseno/ronda-2/a6.html, que se genera con ronda2.py a partir de c-excepcion.html.
Las otras versiones de ronda-2 son borradores y no se suben.
Las demás versiones quedan en /diseno/ (la portada anterior es b-frecuencia-v3), /versiones/ y /original.
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB, DST = ROOT / 'web', ROOT / 'publicar'
GRAF_SRC = ROOT / 'identidad' / 'kit' / '09-Mori' / 'graficas' / 'es'

# copiar las gráficas oficiales de mori. (Nocturno) a web/graficas/ para diseno/
graf_web = WEB / 'graficas'
graf_web.mkdir(parents=True, exist_ok=True)
for name in ('01-ap-por-continente-nocturno.png', '02-tamano-vs-precision-nocturno.png',
             '03-resumen-5-continentes-nocturno.png', '04-paquetes-sin-conexion-nocturno.png'):
    src = GRAF_SRC / name
    if src.exists():
        shutil.copy2(src, graf_web / name)

if DST.exists():
    shutil.rmtree(DST)
shutil.copytree(WEB, DST, ignore=shutil.ignore_patterns('LEEME.md', '_capturas-*', 'ronda-2'))

# la página estática original pasa a /original
(DST / 'index.html').rename(DST / 'original.html')

# a6 como portada: sus rutas relativas suben dos niveles y se lleva sus dos scripts 3D
RONDA = WEB / 'diseno' / 'ronda-2'
portada = (RONDA / 'a6.html').read_text(encoding='utf-8')
portada = portada.replace('../../fonts/', 'fonts/').replace('../../favicon.svg', 'favicon.svg')
(DST / 'lib').mkdir()
for name in ('three.min.js', 'enjambre3d.js'):
    assert f"'lib/{name}'" in portada, name
    shutil.copy2(RONDA / 'lib' / name, DST / 'lib' / name)
assert '../' not in portada, 'queda una ruta relativa sin ajustar'
(DST / 'index.html').write_text(portada, encoding='utf-8')

files = [p for p in DST.rglob('*') if p.is_file()]
print(len(files), 'archivos,', sum(p.stat().st_size for p in files) // 1024, 'KB en', DST)
