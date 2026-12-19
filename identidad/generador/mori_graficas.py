"""Almost Normal Labs · Gráficas de desempeño de mori. (mori. v1 y mori. v1 Pocket) en modos Riso y Nocturno.
Uso:  py -3.14 mori_graficas.py            SVG + PNG (1600×900, para X/Twitter y el README), en español (es/) e inglés (en/)
      py -3.14 mori_graficas.py quick      solo SVG

Regla de la marca aplicada a datos: todo es regular salvo una cosa → mori. es la única serie con color
(ultramar); los modelos base y competidores van en tinta neutra y se distinguen por forma de marcador y etiqueta directa.
Nombres públicos: mori. v1 = release interno mori-v12-p1.1 (PC/servidor); mori. v1 Pocket = paquetes ONNX INT8/FP16 sin conexión.
Cifras mori. v1 (gráficas 01 y 03): models/mori-v12/report_v12_vs_baselines_completo.json y docs/REPORT_MORI_V12.md.
Cifras mori. v1 Pocket (182.43 MB) y competidores BirdSet XCL (BirdMAE, ConvNeXT-Base): benchmark 5 continentes WABAD v4 (5.48 h, 3-view TTA).
Tamaños mori. v1 Pocket (gráfica 04): scripts/v11/build_regional_mobile_pack.py --head v12.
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
    'Oceanía': 'Oceania', 'Sudamérica': 'South America', 'Europa': 'Europe', 'África': 'Africa', 'México': 'Mexico',
    'v11 (archivo)': 'v11 (archive)',
    '≤ 200 MB sin conexión': '≤ 200 MB offline',
    'F1 por ventana (5 continentes)': 'Window F1 (5 continents)',
    'Macro AP por especie (5 continentes)': 'Per-species Macro AP (5 continents)',
    'Micro AP global (5 continentes)': 'Global Micro AP (5 continents)',
    'Tamaño del modelo (escala logarítmica)': 'Model size (log scale)',
    'MORI. V1 POCKET · 5 CONTINENTES': 'MORI. V1 POCKET · 5 CONTINENTS',
    'Más F1 en menos megas que los modelos completos': 'Higher F1 in fewer megabytes than full models',
    'Window F1 contra tamaño en 5 sitios no vistos (5.48 h, misma TTA). Arriba a la izquierda es mejor.':
        'Window F1 vs. size on 5 unseen sites (5.48 h, same TTA). Top-left is better.',
    'MORI. V1 POCKET · PRECISIÓN SIN UMBRAL': 'MORI. V1 POCKET · THRESHOLD-FREE AP',
    'Más Macro AP en 182 MB que en 345–413 MB': 'Higher Macro AP in 182 MB than in 345–413 MB',
    'Macro AP (≥3 ventanas) contra tamaño en 5 continentes (5.48 h, misma TTA). Arriba a la izquierda es mejor.':
        'Macro AP (≥3 windows) vs. size across 5 continents (5.48 h, same TTA). Top-left is better.',
    'Retiene el 97.7 % del Micro AP con 4.2× menos peso': 'Retains 97.7% of Micro AP at 4.2× smaller size',
    'Micro AP (µAP) contra tamaño en 5 continentes (5.48 h, misma TTA). Arriba a la izquierda es mejor.':
        'Micro AP (µAP) vs. size across 5 continents (5.48 h, same TTA). Top-left is better.',
    'WABAD v4 · Pocket (182 MB INT8) y BirdSet XCL evaluados por sitio (~475 spp.) · BirdMAE crudo; resto + GeoV3':
        'WABAD v4 · Pocket (182 MB INT8) and BirdSet XCL evaluated per site (~475 spp.) · BirdMAE raw; others + GeoV3',
    'WABAD v4 · métrica libre de umbral · Pocket (182 MB INT8) retiene 95.9 % del Macro AP del PC (~760 MB)':
        'WABAD v4 · threshold-free metric · Pocket (182 MB INT8) retains 95.9% of PC (~760 MB) Macro AP',
    'WABAD v4 · métrica libre de umbral · Pocket y BirdSet XCL evaluados por sitio (~475 spp.) vs 1 500 cols en PC':
        'WABAD v4 · threshold-free metric · Pocket and BirdSet XCL evaluated per site (~475 spp.) vs 1,500 cols on PC',
    'Macro AP (≥3)': 'Macro AP (≥3)', 'F1 por ventana': 'Window F1', 'Especies fantasma': 'Ghost species',
    'más es mejor': 'higher is better', 'menos es mejor': 'lower is better',
    'MORI. V1 · 5 SITIOS NO VISTOS': 'MORI. V1 · 5 UNSEEN SITES',
    'Supera a Perch, BirdNET+, BirdMAE y ConvNeXT': 'Outperforms Perch, BirdNET+, BirdMAE & ConvNeXT',
    'Promedio en Oceanía, Sudamérica, Asia, Europa y África: 5.48 h, misma TTA de 3 vistas para todos.':
        'Mean over Oceania, South America, Asia, Europe and Africa: 5.48 h, same 3-view TTA for all.',
    'mori. v1 y Pocket inductivos · Pocket adaptive reduce fantasma a 57 · v9 Dual (8 fantasma) empata en AP (0.538)':
        'mori. v1 & Pocket inductive · Pocket adaptive cuts ghosts to 57 · v9 Dual (8 ghosts) ties on AP (0.538)',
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

# ------------------------------------------------------------------ datos (verificados contra los JSON de benchmark)
MODELS = ['Perch 2.0', 'BirdNET+ V3.0', 'v11 (archivo)', 'mori. v1']
MORI = 3   # índice de la única serie con color en chart_ap
AP_SITES = [  # (sitio, detalle, Perch, BN3, v11 Noisy-OR, mori. v1 inductivo) · macro AP con ≥3 ventanas, TTA igual
    ('Oceanía', 'Nueva Caledonia · 7 spp.', .6753, .7567, .7569, .7659),
    ('Sudamérica', 'Pantanal, Brasil · 41 spp.', .3807, .4597, .4675, .4733),
    ('Asia', 'Cát Tiên, Vietnam · 18 spp.', .4399, .4660, .4905, .5307),
    ('Europa', 'Doñana, España · 19 spp.', .3574, .3436, .3731, .3947),
    ('África', 'Burkina Faso · 11 spp.', .5386, .4707, .5203, .5403),
]

# Gráfica 02 · 5 continentes (WABAD v4 · 5.48 h · 3-view TTA): (nombre, MB, WinF1, AP, es_mori, dx, dy, anchor)
SIZE_F1 = [
    ('mori. v1 Pocket',  182.4, .3879, .5190, True,   24,  24, 'start'),
    ('mori. v1 PC',      760.0, .4216, .5410, True,  -24, -30, 'end'),
    ('BirdMAE (XCL)',    355.0, .2872, .4284, False,  22,  -8, 'start'),
    ('ConvNeXT (XCL)',   365.0, .2201, .3739, False, -22,  -4, 'end'),
    ('Perch 2.0',        413.0, .2049, .4784, False,  22,   6, 'start'),
    ('BirdNET+ V3.0',    345.0, .1113, .4993, False,  22,  -2, 'start'),
]
# Gráfica 05 · Tamaño vs Macro AP (≥3 ventanas, libre de umbral): (nombre, MB, AP, WinF1, es_mori, dx, dy, anchor)
SIZE_MAP = [
    ('mori. v1 Pocket',  182.4, .5190, .3879, True,   22, -44, 'start'),
    ('mori. v1 PC',      760.0, .5410, .4216, True,  -24, -30, 'end'),
    ('BirdNET+ V3.0',    345.0, .4993, .1113, False, -22,  10, 'end'),
    ('Perch 2.0',        413.0, .4784, .2049, False,  22,  -4, 'start'),
    ('BirdMAE (XCL)',    355.0, .4284, .2872, False,  22,  -4, 'start'),
    ('ConvNeXT (XCL)',   365.0, .3739, .2201, False,  22,  -4, 'start'),
]
# Gráfica 06 · Tamaño vs Micro AP (µAP, libre de umbral): (nombre, MB, uAP, AP, es_mori, dx, dy, anchor)
SIZE_UAP = [
    ('mori. v1 Pocket',  182.4, .4192, .5190, True,   24,  24, 'start'),
    ('mori. v1 PC',      760.0, .4291, .5410, True,  -24, -30, 'end'),
    ('BirdMAE (XCL)',    355.0, .3427, .4284, False,  22,  -8, 'start'),
    ('ConvNeXT (XCL)',   365.0, .3090, .3739, False, -22,   4, 'end'),
    ('BirdNET+ V3.0',    345.0, .2030, .4993, False, -22, -10, 'end'),
    ('Perch 2.0',        413.0, .1854, .4784, False,  22,   4, 'start'),
]

# Gráfica 03 · Resumen 5 continentes (6 modelos, todos 3-view TTA)
COMP_MODELS = [
    ('mori. v1',       True,  1.0),
    ('mori. v1 Pocket',True,  0.72),
    ('BirdMAE (XCL)',  False, 1.0),
    ('ConvNeXT (XCL)', False, 1.0),
    ('Perch 2.0',      False, 1.0),
    ('BirdNET+ V3.0',  False, 1.0),
]
SUMMARY = [
    ('Macro AP (≥3)',     'más es mejor',   (.5410, .5190, .4284, .3739, .4784, .4993), '{:.3f}'),
    ('F1 por ventana',    'más es mejor',   (.4216, .3879, .2872, .2201, .2049, .1113), '{:.3f}'),
    ('Especies fantasma', 'menos es mejor', (36,    78,    96,    75,    25,    33),    '{:d}'),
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

# ------------------------------------------------------------------ 2, 5, 6 · tamaño vs métrica (5 continentes, Pocket 182 MB real)
def _chart_size_metric(c, rows, ymin, ymax, yticks, ylabel, subfmt, eyebrow, title, sub, note):
    x0, x1, y0, y1 = 220, 1450, 300, 695   # y0 arriba
    lmin, lmax = math.log10(110), math.log10(1000)
    sx = lambda mb: x0 + (math.log10(mb) - lmin) / (lmax - lmin) * (x1 - x0)
    sy = lambda v:  y1 - (v - ymin) / (ymax - ymin) * (y1 - y0)
    b = ''
    zx = sx(210)   # zona «≤ 200 MB sin conexión»
    b += f'<rect x="{x0}" y="{y0 - 20}" width="{zx - x0:.1f}" height="{y1 - y0 + 20}" fill="{c["p"]}" fill-opacity=".08"/>'
    b += t('≤ 200 MB sin conexión', x0 + 14, y0 + 6, 15.5, c['p'], 700, .4, op=.9)
    for v in yticks:
        y = sy(v)
        b += f'<path d="M{x0} {y:.1f}H{x1}" stroke="{c["ink"]}" stroke-opacity=".12"/>'
        b += t(f'{v:.2f}', x0 - 16, y + 6, 16, c['ink'], 500, 0, 'end', op=.55)
    for mb in [120, 200, 350, 500, 1000]:
        x = sx(mb)
        b += t(f'{mb} MB' if mb < 1000 else '1 GB', x, y1 + 32, 16, c['ink'], 500, 0, 'middle', op=.55)
        b += f'<path d="M{x:.1f} {y1}v6" stroke="{c["ink"]}" stroke-opacity=".3"/>'
    b += f'<path d="M{x0} {y1}H{x1}" stroke="{c["ink"]}" stroke-opacity=".3"/>'
    b += t(ylabel, x0 - 16, y0 - 34, 16, c['ink'], 700, 0, 'start', op=.7)
    b += t('Tamaño del modelo (escala logarítmica)', x1, y1 + 62, 16, c['ink'], 700, 0, 'end', op=.7)

    # Línea punteada conectando mori. v1 PC -> mori. v1 Pocket (frontera de eficiencia)
    p_pk, p_pc = rows[0], rows[1]
    b += (f'<path d="M{sx(p_pc[1]):.1f} {sy(p_pc[2]):.1f}L{sx(p_pk[1]):.1f} {sy(p_pk[2]):.1f}" '
          f'stroke="{c["p"]}" stroke-opacity=".45" stroke-width="2.5" stroke-dasharray="7 6"/>')

    for name, mb, val, extra, mori, dx, dy, anc in rows:
        x, y = sx(mb), sy(val)
        if mori:
            b += marker(c, MORI, x, y, 1.15 if 'Pocket' in name else .92)
        else:
            b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{GRAY[c["key"]]}" stroke="{c["bg"]}" stroke-width="2"/>'
        b += t(name, x + dx, y + dy, 21 if mori else 18.5, c['ink'], 780 if mori else 600, 0, anc)
        b += t(subfmt(mb, val, extra), x + dx, y + dy + 23, 15, c['ink'], 500, 0, anc, op=.62)
    return frame(c, eyebrow, title, sub, b, note)

def chart_size(c):
    return _chart_size_metric(
        c, SIZE_F1, .05, .48, [.1, .2, .3, .4],
        'F1 por ventana (5 continentes)', lambda mb, f1, ap: f'{mb:g} MB · F1 {f1:.3f} · AP {ap:.3f}',
        'MORI. V1 POCKET · 5 CONTINENTES', 'Más F1 en menos megas que los modelos completos',
        'Window F1 contra tamaño en 5 sitios no vistos (5.48 h, misma TTA). Arriba a la izquierda es mejor.',
        'WABAD v4 · Pocket (182 MB INT8) y BirdSet XCL evaluados por sitio (~475 spp.) · BirdMAE crudo; resto + GeoV3',
    )

def chart_size_map(c):
    return _chart_size_metric(
        c, SIZE_MAP, .34, .58, [.35, .40, .45, .50, .55],
        'Macro AP por especie (5 continentes)', lambda mb, ap, f1: f'{mb:g} MB · AP {ap:.3f} · F1 {f1:.3f}',
        'MORI. V1 POCKET · PRECISIÓN SIN UMBRAL', 'Más Macro AP en 182 MB que en 345–413 MB',
        'Macro AP (≥3 ventanas) contra tamaño en 5 continentes (5.48 h, misma TTA). Arriba a la izquierda es mejor.',
        'WABAD v4 · métrica libre de umbral · Pocket (182 MB INT8) retiene 95.9 % del Macro AP del PC (~760 MB)',
    )

def chart_size_uap(c):
    return _chart_size_metric(
        c, SIZE_UAP, .14, .47, [.15, .25, .35, .45],
        'Micro AP global (5 continentes)', lambda mb, uap, ap: f'{mb:g} MB · µAP {uap:.3f} · AP {ap:.3f}',
        'MORI. V1 POCKET · PRECISIÓN SIN UMBRAL', 'Retiene el 97.7 % del Micro AP con 4.2× menos peso',
        'Micro AP (µAP) contra tamaño en 5 continentes (5.48 h, misma TTA). Arriba a la izquierda es mejor.',
        'WABAD v4 · métrica libre de umbral · Pocket y BirdSet XCL evaluados por sitio (~475 spp.) vs 1 500 cols en PC',
    )

# ------------------------------------------------------------------ 3 · resumen 5 continentes (6 modelos, múltiplos pequeños)
def chart_summary(c):
    b, pw, gap, x = '', 415, 65, 90
    for title, dirn, vals, f in SUMMARY:
        b += t(title, x, 282, 25, c['ink'], 780, -.3) + t(dirn, x, 306, 15.5, c['ink'], 550, .3, op=.55)
        mx = max(vals) * 1.16
        for k, ((name, is_mori, op_bar), v) in enumerate(zip(COMP_MODELS, vals)):
            y = 342 + k * 66
            bw = max(8.0, v / mx * pw)
            col = c['p'] if is_mori else GRAY[c['key']]
            b += t(name, x, y, 16.5, c['ink'], 760 if is_mori else 550, 0)
            b += f'<rect x="{x}" y="{y + 8}" width="{bw:.1f}" height="28" rx="4" fill="{col}" fill-opacity="{op_bar}"/>'
            b += f'<rect x="{x}" y="{y + 8}" width="5" height="28" fill="{col}" fill-opacity="{op_bar}"/>'
            b += t(f.format(v), x + bw + 10, y + 29, 19, c['ink'], 780 if is_mori else 550, 0)
        x += pw + gap + 20
    return frame(c, 'MORI. V1 · 5 SITIOS NO VISTOS', 'Supera a Perch, BirdNET+, BirdMAE y ConvNeXT',
                 'Promedio en Oceanía, Sudamérica, Asia, Europa y África: 5.48 h, misma TTA de 3 vistas para todos.',
                 b, 'mori. v1 y Pocket inductivos · Pocket adaptive reduce fantasma a 57 · v9 Dual (8 fantasma) empata en AP (0.538)')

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
          ('03-resumen-5-continentes', chart_summary), ('04-paquetes-sin-conexion', chart_packs),
          ('05-tamano-vs-macro-ap', chart_size_map), ('06-tamano-vs-micro-ap', chart_size_uap)]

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
