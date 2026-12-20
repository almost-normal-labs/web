"""Almost Normal Labs · Kit final W «Doble tinta» — modos Riso (día) y Nocturno (noche).
Uso:  py -3.14 kit3.py          kit completo + sitio + perfil de GitHub
      py -3.14 kit3.py quick    sin PNG
"""
import sys, math, json, shutil, zipfile, base64, re, random
from pathlib import Path
from kit2 import (label, svg, svgvb, embed, rect, t, lines, hx, contrast, cmyk, band, ICONS, TOPICS, put, esc, uid, FONTDIR, TTF)

BASE = Path(__file__).parent
OUT = BASE.parent / 'kit'
HIBI = Path('C:/Users/m69n3/OneDrive/Documentos/Organizador de clases/hibi-jornada/public/brand')

def multiply(a, b): return '#%02X%02X%02X' % tuple(round(x * y / 255) for x, y in zip(hx(a), hx(b)))
def screen(a, b): return '#%02X%02X%02X' % tuple(round(255 - (255 - x) * (255 - y) / 255) for x, y in zip(hx(a), hx(b)))

RISO = dict(key='riso', name='Riso', mode='Día', bg='#F5F1E8', ink='#17123F', p='#2F4BFF', s='#FF5AA8', a='#FFD23F', dark=False,
            names=['Papel', 'Tinta', 'Ultramar', 'Rosa riso', 'Amarillo'])
NOCT = dict(key='nocturno', name='Nocturno', mode='Noche', bg='#14123A', ink='#F3F0FF', p='#5468FF', s='#FF5C93', a='#F5E65B', dark=True,
            names=['Noche', 'Luz', 'Ultramar eléctrico', 'Rosa neón', 'Amarillo luna'])
RISO['mix'] = multiply(RISO['p'], RISO['s'])
NOCT['mix'] = screen(NOCT['p'], NOCT['s'])
MODES = [RISO, NOCT]
WHITE = '#FFFFFF'

def on(c, h):
    """Color de texto legible sobre h, elegido entre la tinta y el papel del modo (o blanco)."""
    opts = [c['ink'], c['bg'], WHITE, '#17123F']
    return max(opts, key=lambda o: contrast(o, h))

# ------------------------------------------------------------------ símbolo y firma
BAND = 'M2 28Q30 4 56 20T110 15V37Q83 59 56 42T2 50Z'
VB = (0, 8, 124, 78)
OFF, OFF_MONO = (7, 18), (7, 32)

def symbol(c, col=None, anim=False):
    if col:
        return f'<path d="{BAND}" fill="{col}"/><path d="{BAND}" transform="translate({OFF_MONO[0]} {OFF_MONO[1]})" fill="{col}"/>'
    cid = uid('c')
    mv = (f'<animateTransform attributeName="transform" type="translate" values="0 32;0 32;7 18;7 18;0 32" keyTimes="0;.15;.45;.9;1" '
          f'dur="5s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .2 1;.4 0 .2 1;.4 0 .2 1;.4 0 .2 1"/>') if anim else ''
    tr = '' if anim else f' transform="translate({OFF[0]} {OFF[1]})"'
    return (f'<defs><clipPath id="{cid}"><path d="{BAND}"/></clipPath></defs><path d="{BAND}" fill="{c["p"]}"/>'
            f'<path d="{BAND}" fill="{c["s"]}"{tr}>{mv}</path>'
            f'<g clip-path="url(#{cid})"><path d="{BAND}" fill="{c["mix"]}"{tr}>{mv}</path></g>')

def sym_at(c, x, y, h, col=None, anim=False):
    w = h * VB[2] / VB[3]
    return (f'<svg x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" viewBox="{" ".join(map(str, VB))}" overflow="visible">'
            f'{symbol(c, col, anim)}</svg>'), w

WT, TR, FS, GAP = 720, -.02, .62, .34
def word(x, base, size, col, text='almost normal labs', wt=WT, tr=TR):
    return label(text, x, base, size, wt, tr, col)

def lockup(c, x, y, h, col=None, tcol=None, anim=False):
    s, w = sym_at(c, x, y, h, col, anim); fs = h * FS
    g, tw = word(x + w + h * GAP, y + h / 2 + fs * .3, fs, tcol or col or c['ink'])
    return s + g, w + h * GAP + tw

def lockup_w(h): return h * VB[2] / VB[3] + h * GAP + word(0, 0, h * FS, '#000')[1]

def lockup_v(c, cx, y, h, col=None, tcol=None):
    w = h * VB[2] / VB[3]; s, _ = sym_at(c, cx - w / 2, y, h, col); fs = h * .36
    tw = word(0, 0, fs, '#000')[1]
    g, _ = word(cx - tw / 2, y + h + fs * 1.3, fs, tcol or col or c['ink'])
    return s + g, max(w, tw), h + fs * 1.5

def product(c, x, y, h, name, col=None):
    """Submarca: nombre del producto + «una app de» + firma pequeña."""
    g, tw = label(name, x, y + h * .8, h, 800, -.03, col or c['ink'])
    dot = ''
    lk, lw = lockup(c, x, y + h * 1.15, h * .32, col, col)
    return g + label('una app de', x, y + h * 1.15 - h * .06, h * .17, 600, 0, col or c['ink'])[0] + lk, max(tw, lw)

# ------------------------------------------------------------------ gráficos
def pattern(c, w, h, v='campo', seed=0):
    """campo · linea · grabado · negativo · signo"""
    bg, ink, p, s, a, mix = c['bg'], c['ink'], c['p'], c['s'], c['a'], c['mix']
    mono = v in ('grabado', 'negativo')
    if v == 'grabado': p = s = a = ink
    if v == 'negativo': bg, p, s, a = c['p'], c['bg'], c['bg'], c['bg']
    o = rect(0, 0, w, h, bg)
    if v == 'signo':   # súper gráfico: el símbolo enorme y recortado
        hh = h * 1.5; ww = hh * VB[2] / VB[3]
        return o + sym_at(c, w * .55 - ww / 2, -h * .22, hh)[0]
    g = max(h / 6.2, 60); thin = v in ('linea', 'negativo'); th = g * (.16 if thin else .6)
    amp = g * .55; wl = max(w * .62, 420); ph0 = seed * .7
    blue, pink, acc = [], [], ''
    k, i = -2, 0
    while k * g < h + g:
        blue.append(band(k * g, amp, wl, th, ph0, w))
        pb = band(k * g + g * .42, amp, wl, th, ph0 + .42, w)
        if i == 4 and not mono: acc = pb
        else: pink.append(pb)
        k += 1; i += 1
    o += ''.join(f'<path d="{d}" fill="{p}"/>' for d in blue) + ''.join(f'<path d="{d}" fill="{s}"/>' for d in pink)
    if not mono:
        cid = uid('c')
        o += f'<defs><clipPath id="{cid}">' + ''.join(f'<path d="{d}"/>' for d in blue) + '</clipPath></defs>'
        o += f'<g clip-path="url(#{cid})">' + ''.join(f'<path d="{d}" fill="{mix}"/>' for d in pink) + '</g>'
    if acc: o += f'<path d="{acc}" fill="{a}"/>'
    return o

def pat(c, x, y, w, h, v='campo', r=0, seed=0):
    inner = pattern(c, w, h, v, seed)
    if r:
        cid = uid('r')
        inner = f'<defs><clipPath id="{cid}"><rect width="{w:g}" height="{h:g}" rx="{r}"/></clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'
    return f'<svg x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}" overflow="hidden">{inner}</svg>'

def regmark(x, y, r, col):
    """Marca de registro de imprenta (guiño a la risografía)."""
    return (f'<g stroke="{col}" stroke-width="{max(r / 9, 1):.1f}" fill="none"><circle cx="{x}" cy="{y}" r="{r * .55:.1f}"/>'
            f'<path d="M{x - r} {y}H{x + r}M{x} {y - r}V{y + r}"/></g>')

def colorbar(c, x, y, s):
    return ''.join(rect(x + i * s, y, s, s, col) for i, col in enumerate([c['p'], c['mix'], c['s'], c['a']]))

def icon(j, col, sw=2.4):
    return f'<path d="{ICONS[j]}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def icon_at(j, x, y, s, col): return f'<svg x="{x}" y="{y}" width="{s}" height="{s}" viewBox="0 0 32 32">{icon(j, col)}</svg>'

def hairline(x1, y1, x2, y2, col, op=.15, w=1):
    return f'<path d="M{x1:g} {y1:g}L{x2:g} {y2:g}" stroke="{col}" stroke-opacity="{op}" stroke-width="{w}"/>'

# ------------------------------------------------------------------ hibi (identidad propia)
def hibi_logo(dark=False):
    f = HIBI / ('hibi-logo-horizontal-dark.svg' if dark else 'hibi-logo-horizontal.svg')
    return f.read_text(encoding='utf-8') if f.exists() else None

def img_svg(src, x, y, w):
    m = re.search(r'viewBox="([-\d. ]+)"', src); vb = list(map(float, m.group(1).split()))
    h = w * vb[3] / vb[2]
    b64 = base64.b64encode(src.encode('utf-8')).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{h:.1f}" href="data:image/svg+xml;base64,{b64}"/>', h

# ------------------------------------------------------------------ contenido del estudio (datos públicos)
STUDIO = dict(
    claim='Herramientas tranquilas para la vida diaria.|Ciencia abierta para el mundo real.',
    about='Somos un estudio independiente en México. Hacemos aplicaciones pequeñas y serenas para el día a día, y publicamos investigación abierta y reproducible en IA, física y matemáticas.',
    products=[('hibi.', 'Educación', 'La gestión de tus clases, sin el ruido. Alumnos, asistencia, calificaciones y pagos en un solo lugar para docentes independientes.', 'usehibi.pages.dev'),
              ('zeni', 'Finanzas personales', 'Seguimiento del dinero claro y en calma.', ''),
              ('mori.', 'Naturaleza y bioacústica', 'Escucha, identifica, documenta. 11 377 especies, sin conexión con mori. v1 Pocket (182 MB). 100 % Apache-2.0.', 'github.com/almost-normal-labs/mori'),
              ('tomo.', 'Accesibilidad e IA local', 'Agente Android por voz 100 % sin conexión con aceleración en NPU Qualcomm Hexagon (807 ms por toque, APK de 43 MB).', 'github.com/almost-normal-labs/tomo')],
)

# ------------------------------------------------------------------ plantillas
def T_all():
    T = {}
    R, N = RISO, NOCT
    # --- papelería
    for c in MODES:
        W, H = 1050, 600
        hh = 150; ww = hh * VB[2] / VB[3]
        T[f'papeleria/Tarjeta-frente-{c["key"]}'] = svg(pat(c, 0, 0, W, H) + rect(W / 2 - 200, H / 2 - 125, 400, 250, c['bg'], 6) + sym_at(c, W / 2 - ww / 2, H / 2 - hh / 2, hh)[0], W, H)
    lk, _ = lockup(R, 64, 64, 50)
    T['papeleria/Tarjeta-reverso'] = svg(rect(0, 0, 1050, 600, R['bg']) + lk + t('[Nombre Apellido]', 66, 380, 42, R['ink'], 720)
        + t('[Cargo]', 66, 430, 28, R['ink'], 500, op=.75) + t('[correo]  ·  almostnormallabs.com', 66, 530, 26, R['ink'], 600)
        + regmark(990, 60, 18, R['ink']) + colorbar(R, 880, 524, 26), 1050, 600)
    lk, _ = lockup(R, 62, 60, 42)
    T['papeleria/Membrete-carta'] = svg(rect(0, 0, 850, 1100, WHITE) + lk + pat(R, 640, 50, 150, 60)
        + hairline(62, 146, 788, 146, R['ink']) + t('México, [fecha]', 62, 216, 18, R['ink'])
        + t('[Asunto]', 62, 296, 30, R['ink'], 720) + lines('[Destinatario]| |[Texto de la carta]| | |[Nombre y cargo]', 62, 376, 19, R['ink'])
        + hairline(62, 1000, 788, 1000, R['ink']) + t('Almost Normal Labs  ·  México  ·  almostnormallabs.com', 62, 1046, 16, R['ink'])
        + colorbar(R, 700, 1030, 22), 850, 1100)
    lk, _ = lockup(R, 50, 50, 36)
    T['papeleria/Sobre-DL'] = svg(rect(0, 0, 880, 440, R['bg']) + lk + pat(R, 0, 360, 880, 80)
        + lines('[Destinatario]|[Dirección]|[Ciudad, CP]', 480, 210, 22, R['ink'], 550) + regmark(830, 50, 14, R['ink']), 880, 440)
    lk, _ = lockup(R, 16, 18, 34)
    T['papeleria/Firma-correo'] = svg(rect(0, 0, 664, 172, WHITE) + lk + t('[Nombre]  /  [Cargo]', 18, 100, 20, R['ink'], 650)
        + t('[Correo]  ·  almostnormallabs.com', 18, 134, 18, R['ink']) + pat(R, 500, 20, 144, 132, r=8), 664, 172)
    lv, _, _ = lockup_v(N, 300, 380, 150)
    T['papeleria/Gafete'] = svg(rect(0, 0, 600, 900, N['bg']) + pat(N, 0, 0, 600, 300) + rect(240, 30, 120, 22, N['bg'], 11)
        + lv + t('[Nombre Apellido]', 300, 700, 40, N['ink'], 750, anchor='middle') + t('[Rol] · [Evento]', 300, 748, 24, N['ink'], 500, anchor='middle', op=.75)
        + colorbar(N, 248, 820, 26), 600, 900)
    # --- presentación
    def slide(c, body): return svg(rect(0, 0, 1600, 900, c['bg']) + body, 1600, 900)
    lk, _ = lockup(R, 72, 66, 46)
    T['presentacion/01-Portada'] = slide(R, lk + t('INVESTIGACIÓN ABIERTA  /  01', 76, 340, 18, R['ink'], 750, 2.4)
        + t('mori. v1', 70, 470, 96, R['ink'], 790, -3) + t('Escuchar el planeta', 70, 572, 96, R['ink'], 790, -3, op=.55)
        + t('[Nombre]  /  [Fecha]', 76, 800, 28, R['ink'], 500) + pat(R, 980, 0, 620, 900))
    T['presentacion/02-Seccion'] = svg(pat(R, 0, 0, 1600, 900, 'campo', seed=2) + rect(72, 560, 760, 260, R['bg'])
        + t('02', 112, 640, 28, R['ink'], 750) + t('Resultados', 108, 760, 104, R['ink'], 790, -3), 1600, 900)
    T['presentacion/03-Contenido'] = slide(R, t('Qué encontramos', 72, 150, 64, R['ink'], 780, -2)
        + ''.join(t(f'{i + 1:02}', 76, 300 + i * 150, 20, R['p'], 800) + t(a, 140, 300 + i * 150, 34, R['ink'], 650)
                  + t(b, 140, 344 + i * 150, 22, R['ink'], 500, op=.75) for i, (a, b) in enumerate([
                      ('Mejor en cinco sitios nuevos', 'Supera a Perch 2.0 y a BirdNET+ V3.0 en AP macro y F1 por ventana.'),
                      ('Una red de 2 MB', 'Combina los modelos base sin cambiarlos. Sin conexión: mori. v1 Pocket, 182 MB.'),
                      ('Encuentra más cantos', 'Duplica el F1 por ventana de sus modelos base.')]))
        + pat(R, 1180, 0, 420, 900, 'linea'))
    T['presentacion/04-Cifra'] = svg(rect(0, 0, 1600, 900, N['bg']) + pat(N, 0, 640, 1600, 260)
        + t('11 377', 72, 420, 260, N['ink'], 800, -9) + t('especies, sin conexión, en 182 MB', 80, 510, 40, N['ink'], 600, op=.8)
        + lockup(N, 72, 66, 40)[0], 1600, 900)
    lv, _, _ = lockup_v(N, 800, 300, 200)
    T['presentacion/05-Cierre'] = svg(rect(0, 0, 1600, 900, N['bg']) + lv + t('Gracias.', 800, 700, 44, N['ink'], 700, anchor='middle')
        + t('almostnormallabs.com  ·  github.com/almost-normal-labs', 800, 760, 24, N['ink'], 500, anchor='middle', op=.75), 1600, 900)
    # --- informe
    lk, _ = lockup(R, 64, 1000, 30)
    T['informe/Portada'] = svg(rect(0, 0, 850, 1100, R['bg']) + pat(R, 0, 0, 850, 560) + t('INFORME ABIERTO 03 · 2026', 66, 640, 18, R['ink'], 750, 2.4)
        + t('Óptica del PM₂.₅', 62, 730, 72, R['ink'], 790, -2.4) + t('en sensores de bajo costo', 62, 806, 48, R['ink'], 700, -1.2)
        + lines('Deconvolución con núcleos complementarios|para separar partículas submicrónicas.', 66, 870, 22, R['ink'], op=.8)
        + lk + regmark(790, 1030, 16, R['ink']), 850, 1100)
    body = ''.join(rect(64, 420 + i * 26, 340 if i % 6 != 5 else 220, 10, R['ink'], 2, 'opacity=".14"') for i in range(14))
    body += ''.join(rect(446, 420 + i * 26, 340 if i % 7 != 6 else 180, 10, R['ink'], 2, 'opacity=".14"') for i in range(14))
    T['informe/Interior'] = svg(rect(0, 0, 850, 1100, WHITE) + t('2 · MÉTODO', 64, 90, 14, R['p'], 800, 2)
        + t('Dos núcleos que se complementan', 62, 150, 38, R['ink'], 760, -1) + pat(R, 64, 190, 722, 190, 'linea', 8)
        + t('Fig. 1 · Las dos respuestas ópticas se enciman como dos tintas.', 64, 404, 13, R['ink'], 600, op=.7) + body
        + hairline(64, 1040, 786, 1040, R['ink']) + t('Almost Normal Labs · Informe abierto 03', 64, 1068, 13, R['ink'], 600) + t('7', 786, 1068, 13, R['ink'], 700, anchor='end'), 850, 1100)
    # --- carteles (serie)
    posters = [('Bioacústica', 'Escuchar', 'el planeta', 'mori. reconoce 11 377 especies sin conexión.', RISO, 0),
               ('Atmósfera', 'Lo que cambia', 'en el aire', 'Física óptica para medir mejor con sensores baratos.', NOCT, 1),
               ('Matemáticas', 'Demostrado,', 'no supuesto', 'Congruencias verificadas en Lean 4.', RISO, 2)]
    for tag, l1, l2, sub, c, sd in posters:
        lk, _ = lockup(c, 72, 1520, 56)
        T[f'carteles/Cartel-{tag}'] = svg(rect(0, 0, 1200, 1640, c['bg']) + pat(c, 0, 0, 1200, 900, 'campo', seed=sd)
            + regmark(1130, 70, 26, c['bg']) + t(tag.upper() + ' · INVESTIGACIÓN ABIERTA', 74, 1020, 26, c['ink'], 750, 3)
            + t(l1, 68, 1150, 124, c['ink'], 800, -4) + t(l2, 68, 1276, 124, c['ink'], 800, -4)
            + t(sub, 74, 1368, 34, c['ink'], 500, op=.8) + hairline(72, 1460, 1128, 1460, c['ink'], .2, 2) + lk
            + colorbar(c, 984, 1530, 36), 1200, 1640)
    # --- redes
    for c in MODES:
        lw = lockup_w(46)
        T[f'redes/Publicacion-{c["key"]}'] = svg(rect(0, 0, 1080, 1080, c['s'] if not c['dark'] else c['bg'])
            + lines('Casi normal|también se|puede medir.', 64, 190, 112, on(c, c['s']) if not c['dark'] else c['ink'], 800, 1.0)
            + pat(c, 0, 640, 1080, 440) + rect(64, 940, lw + 56, 86, c['bg']) + lockup(c, 92, 960, 46)[0], 1080, 1080)
    car = [('1/3', 'mori. v1', 'Un detector de especies|por su canto, abierto,|con una red de 2 MB.'),
           ('2/3', '5 de 5', 'sitios nunca vistos donde|supera a sus modelos base.'),
           ('3/3', '182 MB', 'mori. v1 Pocket: 11 377|especies, sin conexión.')]
    for i, (n, big, small) in enumerate(car):
        c = RISO
        T[f'redes/Carrusel-{i + 1}'] = svg(rect(0, 0, 1080, 1080, c['bg']) + pat(c, 0, 0, 1080, 380, seed=i)
            + t(n, 1016, 452, 22, c['ink'], 700, anchor='end') + t(big, 64, 600, 118 if len(big) < 10 else 92, c['ink'], 800, -4)
            + lines(small, 68, 700, 44, c['ink'], 600, 1.25) + lockup(c, 64, 976, 40)[0], 1080, 1080)
    T['redes/Historia'] = svg(rect(0, 0, 1080, 1920, NOCT['bg']) + pat(NOCT, 0, 0, 1080, 1100)
        + t('NUEVO', 80, 1240, 30, NOCT['a'], 800, 4) + t('mori.', 72, 1420, 200, NOCT['ink'], 800, -7)
        + lines('Escucha, identifica|y documenta. Sin conexión.', 80, 1520, 52, NOCT['ink'], 600, 1.2)
        + lockup(NOCT, 80, 1760, 50)[0], 1080, 1920)
    for nm, (w, h, lh) in {'Cabecera-LinkedIn': (1584, 396, 64), 'Cabecera-X': (1500, 500, 70), 'Cabecera-boletin': (1200, 400, 60)}.items():
        lw = lockup_w(lh)
        T[f'redes/{nm}'] = svg(pat(RISO, 0, 0, w, h) + rect(80, h - lh - 120, lw + 80, lh + 70, RISO['bg']) + lockup(RISO, 120, h - lh - 85, lh)[0], w, h)
    # --- pantalla
    lw = lockup_w(52)
    T['pantalla/Imagen-OG'] = svg(rect(0, 0, 1200, 630, RISO['bg']) + pat(RISO, 640, 0, 560, 630) + lockup(RISO, 64, 70, 52)[0]
        + lines('Herramientas tranquilas|para la vida diaria.|Ciencia abierta para|el mundo real.', 64, 250, 44, RISO['ink'], 770, 1.15) + t('almostnormallabs.com', 66, 560, 22, RISO['ink'], 600, op=.75), 1200, 630)
    T['pantalla/Fondo-videollamada'] = svg(rect(0, 0, 1920, 1080, NOCT['bg']) + pat(NOCT, 1200, 0, 720, 1080, 'linea')
        + lockup(NOCT, 80, 960, 50)[0], 1920, 1080)
    for c in MODES:
        T[f'pantalla/Fondo-escritorio-{c["key"]}'] = svg(pat(c, 0, 0, 2560, 1440, 'campo', seed=1) + rect(96, 1240, lockup_w(52) + 64, 120, c['bg'])
            + lockup(c, 128, 1274, 52)[0], 2560, 1440)
        hh = 1100; ww = hh * VB[2] / VB[3]
        T[f'pantalla/Fondo-movil-{c["key"]}'] = svg(rect(0, 0, 1170, 2532, c['bg']) + pat(c, 0, 1500, 1170, 1032, 'linea')
            + sym_at(c, 585 - 320, 560, 640 * VB[3] / VB[2] * 0 + 300)[0], 1170, 2532)
    lk, _ = lockup(RISO, 64, 44, 36)
    nav = ''.join(t(n, 1000 + i * 140, 70, 18, RISO['ink'], 620) for i, n in enumerate(['Productos', 'Investigación', 'Nosotros']))
    T['pantalla/Inicio-web'] = svg(rect(0, 0, 1440, 900, RISO['bg']) + lk + nav
        + lines('Herramientas|tranquilas para|la vida diaria.', 64, 290, 84, RISO['ink'], 790, 1.08)
        + t('Y ciencia abierta para el mundo real.', 68, 590, 26, RISO['ink'], 500, op=.8)
        + rect(64, 640, 240, 64, RISO['p'], 32) + t('Ver productos', 184, 680, 20, WHITE, 700, anchor='middle')
        + t('Leer investigación →', 336, 680, 20, RISO['ink'], 650) + pat(RISO, 760, 140, 620, 700, r=18), 1440, 900)
    # --- productos (submarcas)
    for c in MODES:
        b = rect(0, 0, 1500, 500, c['bg'])
        for i, (nm, area, _, _) in enumerate(STUDIO['products']):
            x = 80 + i * 470
            g, _ = product(c, x, 150, 120, nm)
            b += g + t(area.upper(), x, 120, 16, c['ink'], 750, 2, op=.7)
        T[f'productos/Submarcas-{c["key"]}'] = svg(b, 1500, 500)
    # --- merch (planos)
    def tee(c, fabric, print_):
        o = (f'<path d="M300 60L190 100L80 220L170 300L230 250V860H770V250L830 300L920 220L810 100L700 60Q650 140 500 140Q350 140 300 60Z" fill="{fabric}"/>'
             f'<path d="M300 60Q350 140 500 140Q650 140 700 60" fill="none" stroke="#000" stroke-opacity=".15" stroke-width="6"/>')
        return svg(rect(0, 0, 1000, 940, '#ECE8E1') + o + print_, 1000, 940)
    s, w = sym_at(RISO, 0, 0, 1)
    T['merch/Playera-riso'] = tee(RISO, RISO['bg'], sym_at(RISO, 500 - 100 * VB[2] / VB[3], 300, 200)[0] + word(500 - word(0, 0, 48, '#000')[1] / 2, 590, 48, RISO['ink'])[0])
    T['merch/Playera-nocturno'] = tee(NOCT, NOCT['bg'], pat(NOCT, 330, 230, 340, 340, r=0) + rect(330, 520, 340, 50, NOCT['bg']) + word(360, 556, 32, NOCT['ink'])[0])
    tote = (f'<path d="M390 120Q390 40 500 40Q610 40 610 120" fill="none" stroke="{RISO["bg"]}" stroke-width="26"/>'
            + rect(250, 120, 500, 620, RISO['bg']) + pat(RISO, 290, 160, 420, 420) + word(300, 660, 46, RISO['ink'])[0])
    T['merch/Bolsa'] = svg(rect(0, 0, 1000, 800, '#ECE8E1') + tote.replace(RISO['bg'], '#F4EEDF', 2), 1000, 800)
    mug = (f'<path d="M700 300Q820 300 820 420Q820 540 700 540" fill="none" stroke="{NOCT["bg"]}" stroke-width="40"/>'
           + rect(250, 220, 470, 420, NOCT['bg'], 24) + sym_at(NOCT, 360, 340, 160)[0])
    T['merch/Taza'] = svg(rect(0, 0, 1000, 800, '#ECE8E1') + mug, 1000, 800)
    st = rect(0, 0, 1200, 900, '#ECE8E1') + rect(60, 60, 1080, 780, WHITE, 18)
    st += f'<circle cx="300" cy="300" r="170" fill="{RISO["bg"]}" stroke="#fff" stroke-width="12"/>' + sym_at(RISO, 300 - 104, 300 - 64, 128)[0]
    st += f'<circle cx="300" cy="640" r="130" fill="{NOCT["bg"]}"/>' + sym_at(NOCT, 300 - 80, 640 - 50, 98)[0]
    lw = lockup_w(46)
    st += rect(520, 160, lw + 80, 130, RISO['p'], 65) + lockup(RISO, 560, 202, 46, WHITE)[0]
    st += rect(520, 360, 300, 300, RISO['s'], 30) + t('casi', 670, 500, 92, RISO['ink'], 800, -3, 'middle') + t('normal', 670, 592, 92, RISO['ink'], 800, -3, 'middle')
    st += f'<g transform="rotate(-8 1000 520)">{rect(860, 380, 240, 280, NOCT["bg"], 20)}{pat(NOCT, 880, 400, 200, 200, r=10)}{t("labs", 980, 640, 40, NOCT["ink"], 800, anchor="middle")}</g>'
    st += rect(520, 700, 560, 90, RISO['a'], 45) + t('Todo regular salvo una cosa.', 800, 758, 30, RISO['ink'], 750, anchor='middle')
    T['merch/Hoja-stickers'] = svg(st, 1200, 900)
    cap_ = (f'<path d="M260 520Q260 250 500 240Q740 250 740 520Z" fill="{NOCT["bg"]}"/><path d="M240 520H860Q860 580 760 580H240Z" fill="{NOCT["bg"]}" opacity=".9"/>'
            + sym_at(NOCT, 420, 360, 100)[0])
    T['merch/Gorra'] = svg(rect(0, 0, 1000, 800, '#ECE8E1') + cap_, 1000, 800)
    # --- movimiento (cuadros fijos para el manual; los animados se exportan aparte)
    return T

def avatar(c, size=512, round_=False):
    h = 250; w = h * VB[2] / VB[3]
    inner = (f'<circle cx="256" cy="256" r="256" fill="{c["bg"]}"/>' if round_ else rect(0, 0, 512, 512, c['bg'])) + sym_at(c, 256 - w / 2, 256 - h / 2 + 6, h)[0]
    return svg(inner, 512, 512)

def favicon():
    """SVG que cambia de modo con el sistema."""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><style>.b{fill:#F5F1E8}.p{fill:#2F4BFF}.s{fill:#FF5AA8}'
            '@media (prefers-color-scheme:dark){.b{fill:#14123A}.p{fill:#5468FF}.s{fill:#FF5C93}}</style>'
            '<rect class="b" width="64" height="64" rx="14"/><g transform="translate(5 13) scale(.44)">'
            f'<path class="p" d="{BAND}"/><path class="s" d="{BAND}" transform="translate(7 26)"/></g></svg>')

def animated_logo(c, w=900):
    lk, lw = lockup(c, 30, 30, 100, anim=True)
    return svg(rect(0, 0, lw + 60, 160, c['bg']) + lk, round(lw + 60), 160)

def loader(c):
    return svg(rect(0, 0, 200, 200, c['bg']) + sym_at(c, 40, 52, 80, anim=True)[0], 200, 200)

# ------------------------------------------------------------------ GitHub
def gh_banner(c, w=1280, h=320):
    lw = lockup_w(64)
    return svg(pat(c, 0, 0, w, h, 'campo') + rect(40, h - 150, lw + 70, 110, c['bg'], 6) + lockup(c, 75, h - 128, 64, anim=True)[0]
               + regmark(w - 40, 40, 16, c['bg']), w, h)

def gh_social(c, name, line1, line2):
    return svg(rect(0, 0, 1280, 640, c['bg']) + pat(c, 760, 0, 520, 640) + label(name, 72, 300, 150, 800, -.03, c['ink'])[0]
               + lines(f'{line1}|{line2}', 80, 390, 34, c['ink'], 600, 1.3) + lockup(c, 72, 530, 44)[0], 1280, 640)

# ------------------------------------------------------------------ manual
def page(c, n, title, body, total):
    ink = c['ink']
    return svg(rect(0, 0, 1200, 800, c['bg']) + t(f'{title.upper()}', 48, 52, 14, ink, 750, 2)
               + t('Almost Normal Labs · Manual de identidad', 1152, 52, 15, ink, 600, anchor='end') + hairline(48, 72, 1152, 72, ink)
               + body + t(f'Doble tinta / {n:02} — {total:02}', 48, 768, 14, ink, 650)
               + t('Estudio independiente · México', 1152, 768, 14, ink, 500, anchor='end'), 1200, 800)

def tile(x, y, w, h, fill, ink, line=True, r=10):
    return rect(x, y, w, h, fill, r, f'stroke="{ink}" stroke-opacity="{.15 if line else 0}"')

def manual(T):
    R, N = RISO, NOCT; P = []; TOT = 16
    ink = R['ink']
    # 1 portada
    lw = lockup_w(62)
    P.append(svg(pat(R, 0, 0, 1200, 800) + rect(40, 560, max(640, lw + 64), 200, R['bg']) + lockup(R, 72, 596, 62)[0]
                 + t('Manual de identidad · Aplicaciones e investigación abierta · México', 74, 718, 16, ink, 550, op=.8)
                 + regmark(1150, 50, 18, R['bg']), 1200, 800))
    # 2 concepto
    b = lines('Dos tintas que se enciman,|como en risografía.', 48, 160, 42, ink, 780, 1.1)
    b += lines('Las dos ondas del signo ≈ se imprimen en tintas distintas.|Donde se cruzan aparece un tercer color. La segunda|tinta queda fuera de registro: ese desfase es el «casi».', 48, 300, 20, ink)
    notes = ['Un signo de aproximación: casi igual, casi normal.|Habla de medir, estimar y de lo que no sabemos.',
             'Dos modos con la misma lógica. Riso para el día y el|papel. Nocturno para pantallas, escenarios y la noche.',
             'Una sola familia tipográfica, una sola regla gráfica|y un acento que aparece una vez por pieza.']
    for i, n in enumerate(notes):
        y = 150 + i * 120
        b += hairline(660, y - 34, 1152, y - 34, ink) + t(f'{i + 1:02}', 660, y, 13, ink, 750, op=.6) + lines(n, 700, y, 18, ink)
    b += pat(R, 48, 440, 540, 280, r=10) + pat(N, 612, 520, 260, 200, r=10)
    b += t('LA REGLA', 900, 548, 13, ink, 750, 2) + lines('Todo es regular|salvo una cosa.', 900, 594, 30, ink, 760, 1.2)
    P.append(page(R, 2, 'Concepto', b, TOT))
    # 3 construcción del símbolo
    b = tile(48, 100, 1104, 420, WHITE, ink)
    S = 2.2; ox, oy = 100, 170
    b += f'<g transform="translate({ox} {oy}) scale({S})"><path d="{BAND}" fill="{R["p"]}"/></g>'
    b += f'<g transform="translate({ox + 320} {oy}) scale({S})"><path d="{BAND}" fill="{R["s"]}" transform="translate(7 18)"/></g>'
    b += f'<g transform="translate({ox + 680} {oy - 18}) scale({S})">{symbol(R)}</g>'
    b += t('+', ox + 290, 290, 60, ink, 300, anchor='middle') + t('=', ox + 640, 290, 60, ink, 300, anchor='middle')
    b += t('TINTA 1 · ULTRAMAR', ox, 470, 13, ink, 750, 2) + t('TINTA 2 · ROSA, +7 / +18', ox + 320, 470, 13, ink, 750, 2) + t('CRUCE = TERCER COLOR', ox + 680, 470, 13, ink, 750, 2)
    b += t('Construcción', 48, 590, 40, ink, 760, -1)
    b += lines('Las dos ondas son la misma forma. La segunda se desplaza 7 unidades a la derecha|y 18 hacia abajo sobre una onda de 110. El cruce se pinta como sobreimpresión:|multiplicar en Riso y trama clara en Nocturno. No redibujes la forma ni cambies el desfase.', 48, 634, 19, ink)
    P.append(page(R, 3, 'Símbolo', b, TOT))
    # 4 firma y proporciones
    b = rect(48, 100, 1104, 300, R['s'], 10)
    lw = lockup_w(90); x0 = 600 - lw / 2
    b += rect(x0 - 45, 160, lw + 90, 180, R['bg']) + lockup(R, x0, 205, 90)[0]
    b += f'<path d="M{x0 - 45} 150h45M{x0 - 45} 144v12M{x0} 144v12" stroke="{ink}" stroke-width="1.5"/>' + t('½ x', x0 - 34, 138, 13, ink, 650)
    b += f'<path d="M{x0 - 14} 205v90M{x0 - 20} 205h12M{x0 - 20} 295h12" stroke="{ink}" stroke-width="1.5"/>' + t('x', x0 - 30, 256, 14, ink, 700)
    b += t('ÁREA LIBRE', 70, 382, 12, ink, 750, 2)
    b += t('Escala y uso', 48, 468, 40, ink, 760, -1) + lines('x es el alto del símbolo. Deja al menos medio x libre|alrededor de la firma. No muevas el símbolo ni cambies|el espaciado del nombre. Las firmas están en curvas.', 48, 510, 19, ink)
    b += t('MÍNIMOS', 640, 456, 13, ink, 750, 2)
    b += lockup(R, 640, 480, 28)[0] + t('160 px  /  34 mm', 1152, 500, 18, ink, 550, anchor='end')
    b += sym_at(R, 640, 540, 24)[0] + t('24 px  /  6 mm', 1152, 559, 18, ink, 550, anchor='end')
    lv, _, _ = lockup_v(R, 700, 590, 56)
    b += lv + t('Firma vertical', 1152, 630, 18, ink, 650, anchor='end') + t('para formatos cuadrados', 1152, 656, 16, ink, 500, anchor='end', op=.7)
    P.append(page(R, 4, 'Firma y proporciones', b, TOT))
    # 5 versiones
    b = ''
    tiles_ = [('Riso · principal', R['bg'], R, None), ('Nocturno · principal', N['bg'], N, None), ('Una tinta', R['p'], R, WHITE),
              ('Inverso', R['ink'], R, R['bg']), ('Sobre secundario', R['s'], R, R['ink']), ('Sobre patrón, con caja', None, R, None)]
    for i, (nm, f, c, col) in enumerate(tiles_):
        x = 48 + (i % 3) * 372; y = 100 + (i // 3) * 316
        lw = lockup_w(34)
        if f is None:
            b += pat(R, x, y, 360, 270, r=10) + rect(x + 180 - lw / 2 - 22, y + 100, lw + 44, 74, R['bg'])
        else:
            b += tile(x, y, 360, 270, f, ink, f == R['bg'])
        b += lockup(c, x + 180 - lw / 2, y + 120, 34, col)[0]
        b += t(nm, x, y + 300, 17, ink, 650)
    P.append(page(R, 5, 'Versiones', b, TOT))
    # 6 usos incorrectos
    b = ''; bad = ['No lo estires', 'No cambies los colores', 'No lo gires', 'No alinees las dos ondas', 'No lo pongas sobre el patrón sin caja', 'No cambies la letra']
    for i, nm in enumerate(bad):
        x = 48 + (i % 3) * 372; y = 100 + (i // 3) * 316
        b += tile(x, y, 360, 250, WHITE, ink)
        lw = lockup_w(34); cx = x + 180 - lw / 2; cy = y + 108
        if i == 0: b += f'<g transform="translate({x + 180} {cy + 17}) scale(1.3 .65) translate({-lw / 2} -17)">{lockup(R, 0, 0, 34)[0]}</g>'
        elif i == 1: b += lockup(dict(R, p='#3BA55C', s='#F29E2E', mix='#7A6A20'), cx, cy, 34, None, '#7A5CFF')[0]
        elif i == 2: b += f'<g transform="rotate(-14 {x + 180} {cy + 17})">{lockup(R, cx, cy, 34)[0]}</g>'
        elif i == 3:
            ww = 34 * VB[2] / VB[3]
            b += (f'<svg x="{cx}" y="{cy}" width="{ww}" height="34" viewBox="{" ".join(map(str, VB))}"><path d="{BAND}" fill="{R["p"]}"/>'
                  f'<path d="{BAND}" transform="translate(0 32)" fill="{R["s"]}"/></svg>') + word(cx + ww + 34 * GAP, cy + 17 + 34 * FS * .3, 34 * FS, ink)[0]
        elif i == 4: b += pat(R, x, y, 360, 250, r=10) + lockup(R, cx, cy, 34)[0]
        else:
            ww = 34 * VB[2] / VB[3]
            b += sym_at(R, cx, cy, 34)[0] + f'<text x="{cx + ww + 10}" y="{cy + 26}" font-family="Georgia,serif" font-style="italic" font-size="24" fill="{ink}">Almost Normal Labs</text>'
        b += f'<path d="M{x + 324} {y + 20}l18 18m0 -18l-18 18" stroke="#D0021B" stroke-width="3" stroke-linecap="round"/>' + t(nm, x, y + 282, 18, ink, 650)
    P.append(page(R, 6, 'Usos incorrectos', b, TOT))
    # 7 dos modos
    b = ''
    for i, c in enumerate(MODES):
        x = 48 + i * 558
        b += tile(x, 100, 546, 600, c['bg'], ink, not c['dark'])
        b += t(f'{c["name"].upper()} · {c["mode"].upper()}', x + 28, 140, 13, c['ink'], 750, 2)
        b += lockup(c, x + 28, 170, 44)[0] + pat(c, x + 28, 250, 490, 220, r=8)
        b += lines('Para papel, impresión y luz de día.|El cruce de tintas se multiplica.' if not c['dark'] else
                   'Para pantallas, escenarios y noche.|El cruce de tintas se aclara (trama).', x + 28, 510, 18, c['ink'])
        for j, col in enumerate([c['bg'], c['ink'], c['p'], c['s'], c['mix'], c['a']]):
            b += rect(x + 28 + j * 80, 590, 72, 72, col, 8, f'stroke="{c["ink"]}" stroke-opacity=".2"')
        b += t('papel · tinta · ultramar · rosa · cruce · acento', x + 28, 686, 12, c['ink'], 600, op=.7)
    P.append(page(R, 7, 'Dos modos: Riso y Nocturno', b, TOT))
    # 8 color
    b = ''
    for row, c in enumerate(MODES):
        y0 = 100 + row * 300
        cols = [c['bg'], c['ink'], c['p'], c['s'], c['a']]
        for j, (h, nm) in enumerate(zip(cols, c['names'])):
            x = 48 + j * 222; fg = on(c, h)
            b += tile(x, y0, 210, 150, h, ink, h in (R['bg'],))
            b += t(nm.upper(), x + 14, y0 + 28, 11, fg, 750, 1.4) + t(h, x + 14, y0 + 134, 20, fg, 700)
            b += t('RGB ' + ' '.join(map(str, hx(h))), x, y0 + 176, 14, ink) + t('CMYK ' + ' '.join(map(str, cmyk(h))) + ' aprox.', x, y0 + 196, 14, ink, op=.75)
        prs = [('Tinta / papel', c['ink'], c['bg']), ('Papel / ultramar', on(c, c['p']), c['p']), ('Tinta / rosa', on(c, c['s']), c['s'])]
        b += t(f'{c["name"]}: ' + '   ·   '.join(f'{a} {contrast(f, g):.1f}:1' for a, f, g in prs), 48, y0 + 236, 15, ink, 650)
    x = 48
    for h, f in zip([R['bg'], R['ink'], R['p'], R['s'], R['a']], [55, 20, 15, 7, 3]):
        w = 1104 * f / 100; b += rect(x, 690, w, 18, h, 0, f'stroke="{ink}" stroke-opacity="{.15 if h == R["bg"] else 0}"'); x += w
    b += t('Proporción de uso: papel 55 · tinta 20 · ultramar 15 · rosa 7 · acento 3', 48, 735, 14, ink, 600, op=.8)
    P.append(page(R, 8, 'Color', b, TOT))
    # 9 tipografía
    b = t('Albert Sans', 48, 200, 96, ink, 780, -3) + lines('Una sola familia, libre (OFL). Títulos, lectura e interfaz.|Archivos en 07-Fuentes. Cifras tabulares para datos.', 52, 250, 19, ink)
    for i, (w, nm) in enumerate([(800, 'ExtraBold'), (700, 'Bold'), (600, 'SemiBold'), (500, 'Medium'), (400, 'Regular')]):
        b += t('Aa', 660 + i * 100, 200, 56, ink, w) + t(nm, 660 + i * 100, 232, 12, ink, 600, op=.7)
    rows = [('Título', 'Escuchar el planeta', 64, 790, -2, '780–800 · 48–96 px · −3 %'), ('Subtítulo', 'Herramientas para la vida diaria', 32, 700, -.6, '700 · 24–32 px'),
            ('Lectura', 'Publicamos lo que aprendemos, también lo que no salió.', 20, 480, 0, '450–500 · 16–20 px · interlínea 1.45'),
            ('Etiqueta', 'INFORME ABIERTO 03', 14, 750, 2, '700–750 · 12–14 px · +14 %')]
    for i, (nm, ex, z, w, sp, spec) in enumerate(rows):
        y = 350 + i * 96
        b += hairline(48, y - 40, 1152, y - 40, ink, .12) + t(nm.upper(), 48, y, 12, ink, 750, 2, op=.7)
        b += t(ex, 230, y + (8 if z > 40 else 0), z, ink, w, sp) + t(spec, 1152, y, 14, ink, 500, anchor='end', op=.75)
    P.append(page(R, 9, 'Tipografía', b, TOT))
    # 10 patrones
    b = ''
    for i, (v, c) in enumerate([('campo', R), ('linea', R), ('signo', R), ('campo', N), ('negativo', R), ('grabado', R)]):
        x = 48 + (i % 3) * 372; y = 100 + (i // 3) * 300
        b += pat(c, x, y, 360, 240, v, 10, seed=i)
        if v in ('linea', 'grabado'): b += f'<rect x="{x}" y="{y}" width="360" height="240" rx="10" fill="none" stroke="{ink}" stroke-opacity=".15"/>'
        b += t(f'{v.capitalize()} · {c["name"]}', x, y + 268, 16, ink, 650)
    b += regmark(1130, 722, 14, ink) + t('Marcas de registro y barra de color: guiños de imprenta para cerrar piezas.', 48, 728, 15, ink, 550) + colorbar(R, 980, 710, 24)
    P.append(page(R, 10, 'Patrones', b, TOT))
    # 11 íconos y voz
    b = ''
    for j, n in enumerate(TOPICS):
        x = 48 + j * 184
        b += tile(x, 100, 170, 170, WHITE, ink) + icon_at(j, x + 55, 135, 60, R['p']) + t(n, x + 85, 245, 15, ink, 650, anchor='middle')
    b += t('VOZ', 48, 340, 13, ink, 750, 2) + lines('Empieza por la conclusión. Usa verbos concretos|y deja las cifras cerca de lo que describen.|Di lo que no sabemos todavía.', 48, 376, 22, ink, 600)
    b += t('ASÍ SÍ', 640, 340, 13, ink, 750, 2) + lines('«mori. reconoce 11 377 especies sin conexión.»|«mori. v1 supera a sus modelos base en 5 de 5 sitios nuevos.»', 640, 376, 18, ink)
    b += t('ASÍ NO', 640, 470, 13, ink, 750, 2) + lines('«La IA más revolucionaria para la naturaleza.»|«Soluciones disruptivas de última generación.»', 640, 506, 18, ink, op=.6)
    b += pat(R, 48, 560, 1104, 160, 'linea', 10)
    P.append(page(R, 11, 'Íconos y voz', b, TOT))
    # 12 productos
    b = ''
    for i, (nm, area, desc, url) in enumerate(STUDIO['products']):
        x = 48 + i * 372
        b += tile(x, 100, 360, 330, WHITE, ink) + t(area.upper(), x + 24, 136, 12, ink, 750, 2, op=.7)
        g, _ = product(R, x + 24, 160, 76, nm); b += g
        b += lines('|'.join(_wrap(desc, 40)), x + 24, 330, 15, ink, op=.85)
    hb_ = hibi_logo()
    b += t('Arquitectura de marca', 48, 500, 34, ink, 760, -1)
    b += lines('Cada producto conserva su propia identidad. Dentro de la app,|la firma del estudio aparece en créditos o en «Acerca de» con la|fórmula «una app de» + firma. En investigación, la firma encabeza.', 48, 544, 18, ink)
    if hb_:
        b += tile(640, 470, 512, 250, WHITE, ink)
        im, ih = img_svg(hb_, 680, 520, 200); b += im
        b += t('Una aplicación de', 680, 660, 16, ink, 550) + lockup(R, 830, 642, 24)[0]
    P.append(page(R, 12, 'Productos', b, TOT))
    # 13 papelería
    b = ''
    e, h1 = embed(T['papeleria/Tarjeta-frente-riso'], 48, 100, 300); b += e
    e, h2 = embed(T['papeleria/Tarjeta-reverso'], 48, 100 + h1 + 12, 300); b += e + f'<rect x="48" y="{112 + h1}" width="300" height="{h2}" fill="none" stroke="{ink}" stroke-opacity=".15"/>'
    e, h3 = embed(T['papeleria/Tarjeta-frente-nocturno'], 48, 124 + h1 + h2, 300); b += e
    e, hm = embed(T['papeleria/Membrete-carta'], 372, 100, 290); b += e + f'<rect x="372" y="100" width="290" height="{hm:.0f}" fill="none" stroke="{ink}" stroke-opacity=".15"/>'
    e, hs = embed(T['papeleria/Sobre-DL'], 686, 100, 466); b += e + f'<rect x="686" y="100" width="466" height="{hs:.0f}" fill="none" stroke="{ink}" stroke-opacity=".15"/>'
    e, hg = embed(T['papeleria/Gafete'], 686, 100 + hs + 20, 180); b += e
    e, hf = embed(T['papeleria/Firma-correo'], 890, 100 + hs + 20, 262); b += e + f'<rect x="890" y="{120 + hs}" width="262" height="{hf:.0f}" fill="none" stroke="{ink}" stroke-opacity=".15"/>'
    b += t('Tarjetas · carta', 372, 100 + hm + 30, 15, ink, 650) + t('Sobre DL · gafete · firma de correo', 890, 100 + hs + 20 + hf + 28, 15, ink, 650)
    P.append(page(R, 13, 'Papelería', b, TOT))
    # 14 pantalla y redes
    b = ''
    e, hw = embed(T['pantalla/Inicio-web'], 48, 100, 520); b += e + f'<rect x="48" y="100" width="520" height="{hw:.0f}" fill="none" stroke="{ink}" stroke-opacity=".15"/>'
    e, ho = embed(T['pantalla/Imagen-OG'], 48, 100 + hw + 16, 520); b += e
    e, hp = embed(T['redes/Publicacion-riso'], 592, 100, 270); b += e
    e, _ = embed(T['redes/Publicacion-nocturno'], 882, 100, 270); b += e
    e, hh = embed(T['redes/Historia'], 592, 390, 150); b += e
    for i in range(3):
        e, _ = embed(T[f'redes/Carrusel-{i + 1}'], 760 + i * 132, 390, 124); b += e
    e, _ = embed(avatar(R, round_=True), 760, 540, 80); b += e
    e, _ = embed(avatar(N, round_=True), 856, 540, 80); b += e
    b += t('Web · imagen para compartir · publicaciones · historia · carrusel · avatares', 592, 700, 15, ink, 650)
    P.append(page(R, 14, 'Pantalla y redes', b, TOT))
    # 15 merch
    b = ''
    items = [('merch/Playera-riso', 'Playera Riso'), ('merch/Playera-nocturno', 'Playera Nocturno'), ('merch/Bolsa', 'Bolsa de manta'),
             ('merch/Taza', 'Taza'), ('merch/Gorra', 'Gorra'), ('merch/Hoja-stickers', 'Stickers')]
    for i, (k, nm) in enumerate(items):
        x = 48 + (i % 3) * 372; y = 100 + (i // 3) * 316
        src = T[k]; W_, H_ = map(float, re.search(r'width="([.\d]+)" height="([.\d]+)"', src).groups())
        ww = min(360, 260 * W_ / H_); e, hh = embed(src, x + (360 - ww) / 2, y, ww); b += rect(x, y, 360, 260, '#ECE8E1', 10) + e
        b += t(nm, x, y + 290, 17, ink, 650)
    P.append(page(R, 15, 'Objetos', b, TOT))
    # 16 movimiento + GitHub
    b = t('Movimiento', 48, 140, 40, ink, 760, -1) + lines('Las dos ondas empiezan alineadas, como un ≈ normal.|Después la segunda tinta se sale de registro y aparece|el cruce. 5 s en bucle, curva suave. Úsalo en cargas,|intros de video y el banner de GitHub.', 48, 184, 19, ink)
    for i, (dx, dy) in enumerate([(0, 32), (2.5, 27), (5, 22), (7, 18)]):
        x = 48 + i * 140
        b += tile(x, 300, 128, 110, WHITE, ink)
        cid = uid('c'); tr = f'translate({dx} {dy})'
        b += (f'<svg x="{x + 20}" y="{318}" width="{88}" height="{88 * VB[3] / VB[2]:.1f}" viewBox="{" ".join(map(str, VB))}">'
              f'<defs><clipPath id="{cid}"><path d="{BAND}"/></clipPath></defs><path d="{BAND}" fill="{R["p"]}"/><path d="{BAND}" fill="{R["s"]}" transform="{tr}"/>'
              f'<g clip-path="url(#{cid})"><path d="{BAND}" fill="{R["mix"]}" transform="{tr}"/></g></svg>')
        b += t(f'{i * 0.75:.2f} s' if i < 3 else '2.25 s', x, 432, 13, ink, 650, op=.7)
    b += t('GITHUB', 640, 120, 13, ink, 750, 2)
    e, hb2 = embed(gh_banner(R), 640, 140, 512); b += e
    e, _ = embed(gh_banner(N), 640, 140 + hb2 + 12, 512); b += e
    b += lines('El perfil de la organización usa el banner Riso en tema claro|y Nocturno en tema oscuro. Avatar e imágenes para compartir|repositorios en 06-Digital/github.', 640, 140 + 2 * hb2 + 50, 16, ink)
    b += pat(R, 48, 480, 536, 240, 'campo', 10, seed=3)
    P.append(page(R, 16, 'Movimiento y GitHub', b, TOT))
    return P

def _wrap(s, n):
    out, line = [], ''
    for w in s.split():
        if len(line) + len(w) + 1 > n: out.append(line); line = w
        else: line = (line + ' ' + w).strip()
    return out + [line]

# ------------------------------------------------------------------ GitHub profile
def build_github(dst):
    a = dst / 'assets'; a.mkdir(parents=True, exist_ok=True)
    put(a / 'banner-riso.svg', gh_banner(RISO)); put(a / 'banner-nocturno.svg', gh_banner(NOCT))
    md = '''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/almost-normal-labs/.github/main/profile/assets/banner-nocturno.svg">
  <img alt="almost normal labs" src="https://raw.githubusercontent.com/almost-normal-labs/.github/main/profile/assets/banner-riso.svg" width="100%">
</picture>

**Independent digital tools & open-science research — made in Mexico.**
Small, calm apps for everyday life, and open, reproducible AI, physics and mathematics for the real world.

### Products

| App | Focus | |
| :--- | :--- | :--- |
| **`hibi.`** | Education | *Teaching, day by day.* Students, attendance, grades and payments for independent teachers. [usehibi.pages.dev](https://usehibi.pages.dev/) |
| **`zeni`** | Personal finance | Calm, clear money tracking. |
| **`mori.`** | Nature & bioacoustics | *Listen. Identify. Document.* `11,377` global taxa, offline with `mori. v1 Pocket` (`182 MB`), 100% Apache-2.0. [Repository](https://github.com/almost-normal-labs/mori) |
| **`tomo.`** | Accessibility & on-device AI | 100% offline Android voice GUI agent with Qualcomm Hexagon NPU acceleration (`807 ms` warm click, `43 MB` APK, zero root). [Repository](https://github.com/almost-normal-labs/tomo) |

### Open science

- **mori. v1** — Learned `2 MB` expert-gated head over two open foundation models (`Perch 2.0 + BirdNET+ V3.0`), evaluated on 5 unseen sites across 5 continents with equal 3-view TTA: outperforms `Perch 2.0`, `BirdNET+ V3.0`, `BirdMAE (XCL)` and `ConvNeXT-Base (XCL)` (`0.541` Macro AP, `0.422` Window F1, `Apache-2.0`).
- **mori. v1 Pocket** — The same stack offline as quantized ONNX (`INT8/FP16`, no PyTorch): `11,377` species in `182.4 MB` (`0.519` Macro AP, `0.388` Window F1 across 5 continents), ready for ONNX Runtime Mobile and Python. [Hugging Face](https://huggingface.co/almost-normal-labs/mori-v1-pocket-global) · [Zenodo DOI](https://doi.org/10.5281/zenodo.25435501)
- **DK-PINN (PM₂.₅ optical physics)** — Complementary-kernel Mie-scattering deconvolution breaking the rank-1 submicron aliasing barrier in low-cost air-quality sensors.
- **Formal mathematics (Lean 4)** — Machine-verified supercongruences conjectured by Peter Bala. [bala-supercongruences](https://github.com/erickxsan/bala-supercongruences)

<sub>≈ Everything is regular except one thing. · [almostnormallabs.com](https://almostnormallabs.com)</sub>
'''
    put(dst / 'README.md', md)

# ------------------------------------------------------------------ build
TPL = {}
def main():
    global TPL
    quick = 'quick' in sys.argv
    if OUT.exists(): shutil.rmtree(OUT)
    exports = []
    def W(rel, s, width=None, png=True):
        p = OUT / rel; put(p, s)
        if png and width: exports.append((p, width))
    # 01 marca
    for c in MODES:
        k = c['key']
        lk, lw = lockup(c, 24, 24, 100); W(f'01-Marca/firma-{k}.svg', svg(lk, round(lw + 48), 148), 2400)
        lk, lw = lockup(c, 24, 24, 100); W(f'01-Marca/firma-{k}-con-fondo.svg', svg(rect(0, 0, round(lw + 48), 148, c['bg']) + lk, round(lw + 48), 148), 2400)
        lv, wv, hv = lockup_v(c, 0, 0, 100); lv, wv, hv = lockup_v(c, wv / 2 + 24, 24, 100)
        W(f'01-Marca/firma-vertical-{k}.svg', svg(lv, round(wv + 48), round(hv + 48)), 1600)
        vb2 = (VB[0] - 6, VB[1] - 6, VB[2] + 12, VB[3] + 12)
        W(f'01-Marca/simbolo-{k}.svg', svgvb(symbol(c), vb2, vb2[2] * 4, vb2[3] * 4), 1024)
        W(f'01-Marca/animado/firma-animada-{k}.svg', animated_logo(c), None)
        W(f'01-Marca/animado/carga-{k}.svg', loader(c), None)
    for nm, col in [('negro', '#000000'), ('blanco', WHITE), ('tinta', RISO['ink'])]:
        lk, lw = lockup(RISO, 24, 24, 100, col); W(f'01-Marca/una-tinta/firma-{nm}.svg', svg(lk, round(lw + 48), 148), 2400)
        vb2 = (VB[0] - 6, VB[1] - 6, VB[2] + 12, VB[3] + 12)
        W(f'01-Marca/una-tinta/simbolo-{nm}.svg', svgvb(symbol(RISO, col), vb2, vb2[2] * 4, vb2[3] * 4), 1024)
    # 02 color
    roles = ['papel', 'tinta', 'primario', 'secundario', 'acento', 'cruce']
    tok = {c['key']: dict(zip(roles, [c['bg'], c['ink'], c['p'], c['s'], c['a'], c['mix']])) for c in MODES}
    put(OUT / '02-Color/tokens.json', json.dumps({'modos': tok, 'nombres': {c['key']: dict(zip(roles[:5], c['names'])) for c in MODES},
        'proporcion': {'papel': 55, 'tinta': 20, 'primario': 15, 'secundario': 7, 'acento': 3}}, indent=2, ensure_ascii=False))
    css = ':root {\n' + ''.join(f'  --anl-{r}: {v};\n' for r, v in tok['riso'].items()) + '}\n\n@media (prefers-color-scheme: dark) {\n  :root {\n' + ''.join(f'    --anl-{r}: {v};\n' for r, v in tok['nocturno'].items()) + '  }\n}\n\n[data-modo="nocturno"] {\n' + ''.join(f'  --anl-{r}: {v};\n' for r, v in tok['nocturno'].items()) + '}\n'
    put(OUT / '02-Color/variables.css', css)
    put(OUT / '02-Color/tailwind.colors.js', 'module.exports = ' + json.dumps({'anl': {f'{m}-{r}': v for m in tok for r, v in tok[m].items()}}, indent=2) + ';\n')
    for c in MODES:
        put(OUT / f'02-Color/paleta-{c["key"]}.gpl', f'GIMP Palette\nName: ANL {c["name"]}\nColumns: 6\n#\n' + ''.join(' '.join(map(str, hx(h))) + f' {n}\n' for h, n in zip([c['bg'], c['ink'], c['p'], c['s'], c['a'], c['mix']], c['names'] + ['Cruce'])))
    put(OUT / '02-Color/referencia.txt', ''.join(f'{c["name"]}\n' + ''.join(f'  {n:<20} {h}  RGB {hx(h)}  CMYK aprox. {cmyk(h)}\n' for h, n in zip([c['bg'], c['ink'], c['p'], c['s'], c['a'], c['mix']], c['names'] + ['Cruce'])) + '\n' for c in MODES)
        + 'Impresión en risografía: tinta 1 = Medium Blue o Blue; tinta 2 = Fluorescent Pink. El cruce sale solo al encimar.\n')
    # 03 gráficos
    for c in MODES:
        for v in ['campo', 'linea', 'grabado', 'negativo', 'signo']:
            W(f'03-Graficos/patrones/{v}-{c["key"]}.svg', svg(pattern(c, 1600, 1000, v), 1600, 1000), 2400)
    for j, n in enumerate(TOPICS):
        for c in MODES: put(OUT / f'03-Graficos/iconos/{c["key"]}/{n}.svg', svgvb(icon(j, c['p']), (0, 0, 32, 32), 64, 64))
    W('03-Graficos/registro.svg', svg(regmark(40, 40, 30, RISO['ink']) + colorbar(RISO, 90, 22, 36), 240, 80), 960)
    # 04 / 05 plantillas
    TPL = T_all()
    for k, s in TPL.items():
        top = {'papeleria': '04-Plantillas/papeleria', 'presentacion': '04-Plantillas/presentacion', 'informe': '04-Plantillas/informe',
               'carteles': '04-Plantillas/carteles', 'redes': '04-Plantillas/redes', 'pantalla': '04-Plantillas/pantalla',
               'productos': '04-Plantillas/productos', 'merch': '05-Objetos'}[k.split('/')[0]]
        W(f'{top}/{k.split("/")[1]}.svg', s, 2000)
    # 06 digital
    for c in MODES:
        W(f'06-Digital/avatar-{c["key"]}.svg', avatar(c), None)
        W(f'06-Digital/avatar-redondo-{c["key"]}.svg', avatar(c, round_=True), 1024)
        for size in [16, 32, 64, 180, 192, 512, 1024]: exports.append((OUT / f'06-Digital/avatar-{c["key"]}.svg', size, f'icono-{c["key"]}-{size}.png'))
    put(OUT / '06-Digital/favicon.svg', favicon())
    put(OUT / '06-Digital/site.webmanifest', json.dumps({'name': 'Almost Normal Labs', 'short_name': 'ANL', 'theme_color': RISO['p'], 'background_color': RISO['bg'],
        'icons': [{'src': 'icono-riso-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icono-riso-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, indent=2))
    W('06-Digital/github/banner-riso.svg', gh_banner(RISO), 2560)
    W('06-Digital/github/banner-nocturno.svg', gh_banner(NOCT), 2560)
    W('06-Digital/github/avatar-organizacion.svg', avatar(RISO), 1024)
    W('06-Digital/github/vista-previa-mori.svg', gh_social(NOCT, 'mori.', 'Detector bioacústico global, abierto', 'y sin conexión · 11 377 especies'), 1280)
    W('06-Digital/github/vista-previa-hibi.svg', gh_social(RISO, 'hibi.', 'La gestión de tus clases,', 'sin el ruido.'), 1280)
    W('06-Digital/github/vista-previa-bala.svg', gh_social(RISO, 'Lean 4', 'Supercongruencias de Peter Bala,', 'verificadas por máquina.'), 1280)
    # 07 fuentes
    (OUT / '07-Fuentes').mkdir(parents=True, exist_ok=True)
    for p in [TTF, FONTDIR / 'AlbertSans-OFL.txt', FONTDIR / 'albert-sans-latin.woff2', FONTDIR / 'albert-sans-latin-ext.woff2']: shutil.copy(p, OUT / '07-Fuentes')
    # sitio y GitHub
    build_github(OUT / '08-GitHub-perfil')
    put(OUT / 'LEEME.txt', '''Almost Normal Labs · Kit de identidad «Doble tinta»
Modos: Riso (día) y Nocturno (noche)

01-Marca        firma horizontal y vertical, símbolo, una tinta y versiones animadas
02-Color        tokens (JSON, CSS con modo oscuro, Tailwind), paletas GPL y referencia CMYK
03-Graficos     patrones (campo, línea, grabado, negativo, signo) en ambos modos, íconos, marcas de registro
04-Plantillas   papelería, presentación, informe, carteles, redes, pantalla, submarcas
05-Objetos      playeras, bolsa, taza, gorra, stickers
06-Digital      avatares, favicon, íconos de app, recursos de GitHub
07-Fuentes      Albert Sans (OFL)
08-GitHub-perfil README y banners del perfil de la organización
Ver-kit.html    galería para ver todo el kit en el navegador
Manual.pdf      manual de identidad (16 páginas)

Firmas y símbolos están en curvas. Las plantillas usan texto editable en Albert Sans: instala la fuente.
Para regenerar todo:  py -3.14 identidad/generador/kit3.py
''')
    pages = manual(TPL)
    fcss = ''.join("@font-face{font-family:'Albert Sans';font-weight:100 900;src:url(data:font/woff2;base64," + base64.b64encode((FONTDIR / f).read_bytes()).decode() + ")}" for f in ['albert-sans-latin.woff2', 'albert-sans-latin-ext.woff2'])
    from playwright.sync_api import sync_playwright
    prev = BASE / '_previa'; prev.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={'width': 1200, 'height': 800})
        doc = '<!doctype html><meta charset="utf-8"><style>' + fcss + '@page{size:1200px 800px;margin:0}body{margin:0}body>svg{display:block;width:1200px;height:800px;page-break-after:always}</style>' + ''.join(pages)
        put(prev / 'manual.html', doc); pg.goto((prev / 'manual.html').resolve().as_uri()); pg.evaluate('document.fonts.ready')
        pg.pdf(path=str(OUT / 'Manual.pdf'), width='1200px', height='800px', print_background=True)
        pg.screenshot(path=str(prev / 'manual.png'), full_page=True)
        if not quick:
            for e in exports:
                path, w = e[:2]; dst = path.with_name(e[2]) if len(e) > 2 else path.with_suffix('.png')
                pg.set_content('<!doctype html><meta charset="utf-8"><style>' + fcss + f'body{{margin:0}}body>svg{{display:block;width:{w}px;height:auto}}</style>' + path.read_text(encoding='utf-8'))
                pg.evaluate('document.fonts.ready'); pg.locator('body>svg').screenshot(path=str(dst), omit_background=True)
            shutil.copy(OUT / '06-Digital/github/avatar-organizacion.png', OUT / '08-GitHub-perfil/avatar-organizacion.png')
        br.close()
    from showcase import build_showcase
    build_showcase(OUT, RISO, NOCT)
    print('ok', len(exports), 'exportaciones', len(pages), 'páginas')

if __name__ == '__main__':
    main()
