"""Ronda 2 · versiones sobre la página publicada → web/diseno/ronda-2/a1…a6.html
Uso: py -3.14 identidad/generador/ronda2.py

Parte de web/diseno/c-excepcion.html (portada y aplicaciones intactas) y cambia todo lo que sigue.
Cada versión vive en ronda2/aN.txt; las piezas que comparten, en ronda2/comun.css y comun.js.
a6 es a3 con objetos 3D; sus modelos están en web/diseno/ronda-2/lib/enjambre3d.js.
Las cinco versiones con diseño propio (b1…b5.html) se editan a mano en web/diseno/ronda-2/.
"""
import re
from pathlib import Path

AQUI = Path(__file__).parent
WEB = AQUI.parents[1] / 'web' / 'diseno'
base = (WEB / 'c-excepcion.html').read_text(encoding='utf-8').replace('../fonts/', '../../fonts/').replace('../favicon', '../../favicon')
css, js = ((AQUI / 'ronda2' / f'comun.{x}').read_text(encoding='utf-8') for x in ('css', 'js'))


def corta(t, a, b):
    i, j = t.index(a), t.index(b)
    return t[:i], t[j:]


ini, fin = corta(base, '/* investigación */', 'footer{padding')
base = ini + '@@CSS1@@' + fin
ini, fin = corta(base, '<section id="investigacion"', '</main>')
base = ini + '@@HTML@@\n' + fin
ini, fin = corta(base, '/* mori. v1: mismas', '/* mandos */')
base = ini + '@@JS@@\n' + fin
base = base.replace('<a class="e" href="https://github.com/almost-normal-labs/mori">mori.</a><a class="e" href="#inicio">',
                    '<a class="e" href="https://github.com/almost-normal-labs/mori">mori.</a><a class="e" href="https://erickxsan.github.io/impostor-mexa/">Impostor Mexa</a><a class="e" href="#inicio">')
assert 'impostor-mexa' in base

for n in range(1, 7):
    p = dict(re.findall(r'===(\w+)===\n(.*?)(?=^===|\Z)', (AQUI / 'ronda2' / f'a{n}.txt').read_text(encoding='utf-8'), re.S | re.M))
    t = base.replace('@@CSS1@@', css + p['CSS']).replace('@@HTML@@', p['HTML']).replace('@@JS@@', js + p['JS'])
    if p['PLIEGO'].strip():
        ancla = '  </article>\n </div>\n</section>'
        assert t.count(ancla) == 1
        t = t.replace(ancla, '  </article>\n' + p['PLIEGO'] + ' </div>\n</section>')
        for a, b in (('<h2>Aplicaciones</h2><p>Cuatro láminas, cada una con su excepción. Tócalas: todas responden.</p>',
                      '<h2>Proyectos</h2><p>Apps, investigación y un juego. Cada lámina tiene una excepción: tócala.</p>'),
                     ('<a href="#aplicaciones">Aplicaciones</a><a href="#investigacion">Investigación</a>', '<a href="#aplicaciones">Proyectos</a>'),
                     ('<a class="e" href="#aplicaciones">Ver aplicaciones</a><a class="e" href="#investigacion">Ver investigación</a>', '<a class="e" href="#aplicaciones">Ver proyectos</a>')):
            assert a in t, a
            t = t.replace(a, b)
    if n == 6:  # «Estudio» ya muestra el logo en 3D: el pie se queda solo con los enlaces
        for a, b in ((' <svg class="firma" viewBox="0 0 716 104" role="img" aria-label="almost normal labs"><use href="#firma"/></svg>\n', ''),
                     ('footer{padding:clamp(88px,11vw,180px) var(--m) 28px}\nfooter .firma{width:100%;height:auto}\n', 'footer{padding:28px var(--m)}\nfooter .colofon{margin-top:0}\n')):
            assert t.count(a) == 1, a
            t = t.replace(a, b)
    assert '@@' not in t
    (WEB / 'ronda-2' / f'a{n}.html').write_text(t, encoding='utf-8', newline='\n')
    print(f'a{n}', len(t) // 1024, 'KB')
