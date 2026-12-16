"""Almost Normal Labs · Gráficas de desempeño de mori. (mori. v1, mori. v1 Pocket y archivo v11) en modos Riso y Nocturno.
Uso:  py -3.14 mori_graficas.py            SVG + PNG (1600×900, para X/Twitter y el README), en español (es/) e inglés (en/)
      py -3.14 mori_graficas.py quick      solo SVG

Regla de la marca aplicada a datos: todo es regular salvo una cosa → mori. es la única serie con color
(ultramar); los modelos base van en tinta neutra y se distinguen por forma de marcador y etiqueta directa.
Nombres públicos: mori. v1 = release interno mori-v12-p1.1 (PC/servidor); mori. v1 Pocket = paquetes ONNX INT8/FP16 sin conexión.
Cifras mori. v1 (gráficas 01 y 03): models/mori-v12/report_v12_vs_baselines_completo.json y docs/REPORT_MORI_V12.md.
Tamaños mori. v1 Pocket (gráfica 04): README del repo mori (scripts/v11/build_regional_mobile_pack.py --head v12).
Cifras del archivo v11 (gráfica 02): models/sota-v11/report-global-6continents.json y docs/PAPER_MORI_GLOBAL.md (repo almost-normal-labs/mori).
  → mori. v1 Pocket aún no tiene benchmark INT8 en el repo (report_v12_global_dual_int8.json); cuando exista, reemplazar SIZE_AP.
"""
import sys, math, base64
from pathlib import Path
from kit2 import rect, t as _t, esc, FONTDIR
from kit3 import RISO, NOCT, pat, lockup, gh_social

OUT = Path(__file__).parent.parent / 'kit' / '09-Mori' / 'graficas'
W, H = 1600, 900
LANG = 'es'
EN = {
    'MORI. V1 · PRECISIÓN PROMEDIO': 'MORI. V1 · AVERAGE PRECISION',
    'Más AP que Perch, BirdNET+ y v11 en los 5 sitios': 'Higher AP than Perch, BirdNET+ and v11 on all 5 sites',
    'Macro AP por especie (más es mejor). Cinco sitios nunca usados para entrenar, misma TTA para todos.':
        'Per-species macro AP (higher is better). Five sites never used for training, same TTA for every model.',
    'WABAD v4 · 5.48 h · especies con ≥3 ventanas · v9 Dual empata en AP media (0.538) y gana en 3 de 5 sitios':
        'WABAD v4 · 5.48 h · species with ≥3 windows · v9 Dual ties on mean AP (0.538) and wins 3 of 5 sites',
    'Nueva Caledonia · 7 spp.': 'New Caledonia · 7 spp.', 'Pantanal, Brasil · 41 spp.': 'Pantanal, Brazil · 41 spp.',
    'Doñana, España · 19 spp.': 'Doñana, Spain · 19 spp.',
    'Recall con 80 % de precisión': 'Recall at 80% precision',
    'MORI. V1 · 5 SITIOS NO VISTOS': 'MORI. V1 · 5 UNSEEN SITES',
    'Duplica el F1 por ventana de sus modelos base': 'Doubles the window F1 of its foundation models',
    'Promedio en Oceanía, Sudamérica, Asia, Europa y África: 5.48 h, misma TTA de 3 vistas para todos.':
        'Mean over Oceania, South America, Asia, Europe and Africa: 5.48 h, same 3-view TTA for all.',
    'mori. v1 inductivo · inventa más especies que Perch 2.0 y que v9 Dual (8) · precisión por ventana 66 % vs 78 % de v9':
        'mori. v1 inductive · invents more species than Perch 2.0 and v9 Dual (8) · window precision 66% vs 78% for v9',
    'Oceanía': 'Oceania', 'Sudamérica': 'South America', 'Europa': 'Europe', 'África': 'Africa', 'México': 'Mexico',
    'Nueva Caledonia · 18 spp.': 'New Caledonia · 18 spp.', 'Pantanal, Brasil · 91 spp.': 'Pantanal, Brazil · 91 spp.',
    'Doñana, España · 41 spp.': 'Doñana, Spain · 41 spp.', '4 sitios · 84 spp.': '4 sites · 84 spp.',
    'MORI GLOBAL V11 · PRECISIÓN PROMEDIO': 'MORI GLOBAL V11 · AVERAGE PRECISION',
    'Mejor AP que sus dos modelos base, en los 6 sitios': 'Higher AP than both foundation models, on all 6 sites',
    'Macro AP por especie (más es mejor), sin ajustes por sitio. Cinco sitios nunca usados para calibrar, más México.':
        'Per-species macro AP (higher is better), no per-site tuning. Five sites never used for calibration, plus Mexico.',
    'WABAD v4 · 531 grabaciones · 10.9 h · 334 especie-sitio · México: v11 PC, protocolo adaptativo v9':
        'WABAD v4 · 531 recordings · 10.9 h · 334 site-species · Mexico: v11 PC, adaptive v9 protocol',
    'cabe en un teléfono': 'fits on a phone', 'AP en México 799': 'AP on Mexico 799',
    'Tamaño del modelo (escala logarítmica)': 'Model size (log scale)', 'v11 móvil INT8': 'v11 mobile INT8', 'v11 (archivo)': 'v11 (archive)',
    'ARCHIVO V11 · EN EL TELÉFONO': 'V11 ARCHIVE · ON THE PHONE', 'Más precisión en menos megas': 'More precision, fewer megabytes',
    'AP contra tamaño, en México 799 (202 grabaciones, 84 especies). Arriba a la izquierda es mejor.':
        'AP vs. size on Mexico 799 (202 recordings, 84 species). Top-left is better.',
    'Cifras del archivo v11 (paquete dual INT8, preset Jerárquico) · mori. v1 Pocket aún sin benchmark INT8 publicado':
        'v11 archive figures (dual INT8 pack, Hierarchical preset) · mori. v1 Pocket INT8 benchmark not yet published',
    'F1 por ventana': 'Window F1', 'Recall por ventana': 'Window recall', 'Especies fantasma': 'Ghost species',
    'más es mejor': 'higher is better', 'menos es mejor': 'lower is better',
    'MORI GLOBAL V11 · 5 SITIOS NO VISTOS': 'MORI GLOBAL V11 · 5 UNSEEN SITES',
    'Encuentra más cantos, inventa menos especies en total': 'Finds more calls, invents fewer species overall',
    'Promedio en Oceanía, Sudamérica, Asia, Europa y África: 329 grabaciones, 247 especies silvestres.':
        'Mean over Oceania, South America, Asia, Europe and Africa: 329 recordings, 247 wild species.',
    'mori. v11 preset Jerárquico · su precisión por ventana es menor (62.7 % vs 66–69 %) · en Europa BirdNET+ V3.0 tiene mejor F1':
        'mori. v11 Hierarchical preset · its window precision is lower (62.7% vs 66–69%) · in Europe BirdNET+ V3.0 has better F1',
    'Pocket Europa': 'Pocket Europe', 'Pocket México': 'Pocket Mexico', '633 especies · ligero, sin Perch': '633 species · light, no Perch',
    '799 especies · dual': '799 species · dual', '11 377 taxones · dual': '11,377 taxa · dual',
    'modelo completo': 'full model', 'COMO REFERENCIA': 'FOR REFERENCE',
    'MORI. V1 POCKET · SIN CONEXIÓN': 'MORI. V1 POCKET · OFFLINE', 'El planeta entero cabe en 182 MB': 'The whole planet fits in 182 MB',
    'Paquetes ONNX INT8/FP16 de mori. v1 Pocket, sin internet, frente a los modelos base completos.':
        'mori. v1 Pocket ONNX INT8/FP16 packs, no internet, next to the full foundation models.',
    'Dual: Perch 2.0 + BirdNET+ V3.0 + Geomodel + cabeza v1 · ONNX opset 18 para ONNX Runtime Mobile y Python':
        'Dual: Perch 2.0 + BirdNET+ V3.0 + Geomodel + v1 head · ONNX opset 18 for ONNX Runtime Mobile and Python',
}
def t(s, *a, **k): return _t(EN.get(s, s) if LANG == 'en' else s, *a, **k)

GRAY = {'riso': '#8F8AA6', 'nocturno': '#8C88A8'}

# ------------------------------------------------------------------ datos (verificados contra el JSON del benchmark)
MODELS = ['Perch 2.0', 'BirdNET+ V3.0', 'v11 (archivo)', 'mori. v1']
MORI = 3   # índice de la única serie con color
AP_SITES = [  # (sitio, detalle, Perch, BN3, v11 Noisy-OR, mori. v1 inductivo) · macro AP con ≥3 ventanas, TTA igual
    ('Oceanía', 'Nueva Caledonia · 7 spp.', .6753, .7567, .7569, .7659),
    ('Sudamérica', 'Pantanal, Brasil · 41 spp.', .3807, .4597, .4675, .4733),
    ('Asia', 'Cát Tiên, Vietnam · 18 spp.', .4399, .4660, .4905, .5307),
    ('Europa', 'Doñana, España · 19 spp.', .3574, .3436, .3731, .3947),
    ('África', 'Burkina Faso · 11 spp.', .5386, .4707, .5203, .5403),
]
SIZE_AP = [  # ARCHIVO v11 · (nombre, MB, AP México 799, es_mori, posición de etiqueta)
    ('BirdNET 2.4', 50.0, .5003, False, 'r'),
    ('Perch 2.0', 413, .5939, False, 'l'),
    ('BirdNET+ V3.0', 345, .6650, False, 'l'),
    ('v11 móvil INT8', 71.1, .6937, True, 'r'),
    ('v11 PC', 760, .7015, True, 'l'),
]
SUMMARY = [  # (métrica, dirección, valores Perch/BN3/v11/mori. v1 inductivo, formato) · promedio de 5 sitios, TTA igual
    ('F1 por ventana', 'más es mejor', (.2049, .1113, .1048, .4216), '{:.3f}'),
    ('Recall con 80 % de precisión', 'más es mejor', (.0998, .1565, .1572, .2435), '{:.1%}'),
    ('Especies fantasma', 'menos es mejor', (25, 33, 49, 36), '{:d}'),
]
PACKS = [  # mori. v1 Pocket · (nombre, detalle, MB, es_mori)
    ('Pocket Europa', '633 especies · ligero, sin Perch', 35.1, True),
    ('Pocket México', '799 especies · dual', 72.2, True),
    ('Pocket Global', '11 377 taxones · dual', 182.43, True),
    ('BirdNET+ V3.0', 'modelo completo', 345, False),
    ('Perch 2.0', 'modelo completo', 413, False),
]

# ------------------------------------------------------------------ piezas comunes
def frame(c, eyebrow, title, sub, body, note):
    ink, op = c['ink'], .62
    o = rect(0, 0, W, H, c['bg'])
    o += t(eyebrow, 90, 96, 19, c['p'], 750, 2.2)
    o += t(title, 90, 160, 52, ink, 800, -1.6)
    o += t(sub, 90, 206, 23, ink, 500, 0, op=op)
    o += body
    lk, _ = lockup(c, 90, 776, 34)
    o += lk + t(note, W - 90, 800, 16, ink, 500, 0, 'end', op=.58)
    o += pat(c, 0, H - 40, W, 40, 'campo', seed=2)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}">{o}</svg>'

def marker(c, kind, x, y, s=1.0):
    g = GRAY[c['key']]
    if kind == 0:   # Perch: aro
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{8 * s:.1f}" fill="{c["bg"]}" stroke="{g}" stroke-width="3"/>'
    if kind == 1:   # BirdNET+: cuadro
        h = 15 * s
        return f'<rect x="{x - h / 2:.1f}" y="{y - h / 2:.1f}" width="{h:.1f}" height="{h:.1f}" rx="2" fill="{g}"/>'
    if kind == 2:   # v11: rombo hueco
        h = 10 * s
        return f'<path d="M{x:.1f} {y - h:.1f}L{x + h:.1f} {y:.1f}L{x:.1f} {y + h:.1f}L{x - h:.1f} {y:.1f}Z" fill="{c["bg"]}" stroke="{g}" stroke-width="3"/>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{13 * s:.1f}" fill="{c["p"]}" stroke="{c["bg"]}" stroke-width="2"/>'

def legend(c, x, y):
    o, cx = '', x
    for k, name in enumerate(MODELS):
        o += marker(c, k, cx + 10, y - 7, .9 if k == MORI else 1)
        wt = 750 if k == MORI else 550
        o += t(name, cx + 30, y, 19, c['ink'], wt, 0)
        cx += 30 + len(name) * 10.2 + 36
    return o

def grid(c, x1, x2, y1, y2, ticks, sx, lab):
    o = ''
    for v in ticks:
        x = sx(v)
        o += f'<path d="M{x:.1f} {y1}V{y2}" stroke="{c["ink"]}" stroke-opacity=".12" stroke-width="1"/>'
        o += t(lab(v), x, y2 + 28, 16, c['ink'], 500, 0, 'middle', op=.55)
    return o

# ------------------------------------------------------------------ 1 · AP por continente
def chart_ap(c):
    x0, x1, lo, hi = 420, 1440, .3, .8
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    top, step = 310, 80
    yb = top + step * 5 - 30
    b = legend(c, 700, 250)
    b += grid(c, x0, x1, top - 30, yb, [.3, .4, .5, .6, .7, .8], sx, lambda v: f'{v:.1f}')
    for i, (name, det, *vals) in enumerate(AP_SITES):
        y = top + i * step
        m = vals[MORI]
        b += t(name, 90, y + 1, 25, c['ink'], 750, -.3) + t(det, 90, y + 24, 15.5, c['ink'], 500, 0, op=.55)
        b += f'<path d="M{sx(min(vals)):.1f} {y - 6}H{sx(max(vals)):.1f}" stroke="{c["ink"]}" stroke-opacity=".18" stroke-width="2"/>'
        for k, v in enumerate(vals):
            if k != MORI: b += marker(c, k, sx(v), y - 6)
        b += marker(c, MORI, sx(m), y - 6)
        b += t(f'{m:.3f}', sx(max(vals)) + 24, y + 1, 20, c['ink'], 750, 0)
    return frame(c, 'MORI. V1 · PRECISIÓN PROMEDIO', 'Más AP que Perch, BirdNET+ y v11 en los 5 sitios',
                 'Macro AP por especie (más es mejor). Cinco sitios nunca usados para entrenar, misma TTA para todos.',
                 b, 'WABAD v4 · 5.48 h · especies con ≥3 ventanas · v9 Dual empata en AP media (0.538) y gana en 3 de 5 sitios')

# ------------------------------------------------------------------ 2 · tamaño vs AP
def chart_size(c):
    x0, x1, y0, y1 = 200, 1450, 300, 700   # y0 arriba
    lmin, lmax, amin, amax = math.log10(30), math.log10(1000), .45, .75
    sx = lambda mb: x0 + (math.log10(mb) - lmin) / (lmax - lmin) * (x1 - x0)
    sy = lambda ap: y1 - (ap - amin) / (amax - amin) * (y1 - y0)
    b = ''
    zx = sx(100)   # zona «cabe en el teléfono»
    b += f'<rect x="{x0}" y="{y0 - 20}" width="{zx - x0:.1f}" height="{y1 - y0 + 20}" fill="{c["p"]}" fill-opacity=".07"/>'
    b += t('cabe en un teléfono', x0 + 14, y0 + 6, 15.5, c['ink'], 650, .5, op=.6)
    for v in [.5, .6, .7]:
        y = sy(v)
        b += f'<path d="M{x0} {y:.1f}H{x1}" stroke="{c["ink"]}" stroke-opacity=".12"/>'
        b += t(f'{v:.2f}', x0 - 16, y + 6, 16, c['ink'], 500, 0, 'end', op=.55)
    for mb in [30, 50, 100, 200, 500, 1000]:
        x = sx(mb)
        b += t(f'{mb} MB' if mb < 1000 else '1 GB', x, y1 + 34, 16, c['ink'], 500, 0, 'middle', op=.55)
        b += f'<path d="M{x:.1f} {y1}v6" stroke="{c["ink"]}" stroke-opacity=".3"/>'
    b += f'<path d="M{x0} {y1}H{x1}" stroke="{c["ink"]}" stroke-opacity=".3"/>'
    b += t('AP en México 799', x0 - 16, y0 - 34, 16, c['ink'], 700, 0, 'end', op=.7)
    b += t('Tamaño del modelo (escala logarítmica)', x1, y1 + 66, 16, c['ink'], 700, 0, 'end', op=.7)
    for name, mb, ap, mori, side in SIZE_AP:
        x, y = sx(mb), sy(ap)
        b += marker(c, MORI, x, y, 1.15 if 'móvil' in name else .85) if mori else \
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{GRAY[c["key"]]}" stroke="{c["bg"]}" stroke-width="2"/>'
        dx = 26 if side == 'r' else -26
        anc = 'start' if side == 'r' else 'end'
        b += t(name, x + dx, y - 4, 21 if mori else 19, c['ink'], 780 if mori else 600, 0, anc)
        b += t(f'{mb:g} MB · AP {ap:.3f}', x + dx, y + 20, 15.5, c['ink'], 500, 0, anc, op=.6)
    return frame(c, 'ARCHIVO V11 · EN EL TELÉFONO', 'Más precisión en menos megas',
                 'AP contra tamaño, en México 799 (202 grabaciones, 84 especies). Arriba a la izquierda es mejor.',
                 b, 'Cifras del archivo v11 (paquete dual INT8, preset Jerárquico) · mori. v1 Pocket aún sin benchmark INT8 publicado')

# ------------------------------------------------------------------ 3 · resumen 5 continentes (múltiplos pequeños)
def chart_summary(c):
    b, pw, gap, x = '', 430, 50, 90
    for title, dirn, vals, f in SUMMARY:
        b += t(title, x, 292, 26, c['ink'], 780, -.3) + t(dirn, x, 318, 16, c['ink'], 550, .3, op=.55)
        mx = max(vals) * 1.12
        for k, (name, v) in enumerate(zip(MODELS, vals)):
            y = 356 + k * 92
            bw = v / mx * pw
            col = c['p'] if k == MORI else GRAY[c['key']]
            b += t(name, x, y, 18, c['ink'], 750 if k == MORI else 550, 0)
            b += f'<rect x="{x}" y="{y + 12}" width="{bw:.1f}" height="36" rx="4" fill="{col}"/>'
            b += f'<rect x="{x}" y="{y + 12}" width="6" height="36" fill="{col}"/>'
            b += t(f.format(v), x + bw + 12, y + 38, 22, c['ink'], 780 if k == MORI else 550, 0)
        x += pw + gap + 20
    return frame(c, 'MORI. V1 · 5 SITIOS NO VISTOS', 'Duplica el F1 por ventana de sus modelos base',
                 'Promedio en Oceanía, Sudamérica, Asia, Europa y África: 5.48 h, misma TTA de 3 vistas para todos.',
                 b, 'mori. v1 inductivo · inventa más especies que Perch 2.0 y que v9 Dual (8) · precisión por ventana 66 % vs 78 % de v9')

# ------------------------------------------------------------------ 4 · paquetes sin conexión
def chart_packs(c):
    x0, xmax, mx = 470, 1440, 430
    b = ''
    for i, (name, det, mb, mori) in enumerate(PACKS):
        y = 270 + i * 88 + (44 if i >= 3 else 0)
        if i == 3:
            b += t('COMO REFERENCIA', 90, y - 14, 15.5, c['ink'], 700, 1.5, op=.55)
        bw = mb / mx * (xmax - x0)
        col = c['p'] if mori else GRAY[c['key']]
        b += t(name, 90, y + 30, 25, c['ink'], 780 if mori else 600, -.3) + t(det, 90, y + 54, 15.5, c['ink'], 500, 0, op=.55)
        b += f'<rect x="{x0}" y="{y + 8}" width="{bw:.1f}" height="46" rx="4" fill="{col}"/>'
        b += f'<rect x="{x0}" y="{y + 8}" width="6" height="46" fill="{col}"/>'
        b += t(f'{mb:.1f} MB' if mb < 100 else f'{mb:g} MB', x0 + bw + 14, y + 41, 22, c['ink'], 780 if mori else 550, 0)
    return frame(c, 'MORI. V1 POCKET · SIN CONEXIÓN', 'El planeta entero cabe en 182 MB',
                 'Paquetes ONNX INT8/FP16 de mori. v1 Pocket, sin internet, frente a los modelos base completos.',
                 b, 'Dual: Perch 2.0 + BirdNET+ V3.0 + Geomodel + cabeza v1 · ONNX opset 18 para ONNX Runtime Mobile y Python')

CHARTS = [('01-ap-por-continente', chart_ap), ('02-tamano-vs-precision', chart_size),
          ('03-resumen-5-continentes', chart_summary), ('04-paquetes-sin-conexion', chart_packs)]

def main():
    quick = 'quick' in sys.argv
    OUT.mkdir(parents=True, exist_ok=True)
    global LANG
    made = []
    for LANG in ('es', 'en'):
        (OUT / LANG).mkdir(exist_ok=True)
        for name, fn in CHARTS:
            for c in (RISO, NOCT):
                p = OUT / LANG / f'{name}-{c["key"]}.svg'
                p.write_text(fn(c), encoding='utf-8'); made.append(p)
    for c in (RISO, NOCT):   # banner del README del repo mori
        p = OUT / f'banner-mori-{c["key"]}.svg'
        p.write_text(gh_social(c, 'mori.', 'Listen. Identify. Document.', 'mori. v1 · open, offline · 11,377 taxa'), encoding='utf-8'); made.append(p)
    if quick: return print(f'{len(made)} SVG en {OUT}')
    fcss = ''.join("@font-face{font-family:'Albert Sans';font-weight:100 900;src:url(data:font/woff2;base64,"
                   + base64.b64encode((FONTDIR / f).read_bytes()).decode() + ")}" for f in ['albert-sans-latin.woff2', 'albert-sans-latin-ext.woff2'])
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
        for p in made:
            pg.set_content(f'<html><head><style>{fcss}html,body{{margin:0}}svg{{display:block}}</style></head><body>{p.read_text(encoding="utf-8")}</body></html>')
            pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(80)
            pg.locator('body > svg').first.screenshot(path=str(p.with_suffix('.png')))
        br.close()
    print(f'{len(made)} SVG + PNG en {OUT}')

if __name__ == '__main__':
    main()
