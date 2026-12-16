"""Kits refinados W / L / D — Almost Normal Labs.
Uso:  py -3.14 kit2.py          (todo)
      py -3.14 kit2.py quick    (sin PNG)
"""
import sys, io, json, math, shutil, html, zipfile, random, base64
from pathlib import Path
from functools import lru_cache
BASE = Path(__file__).parent
sys.path.insert(0, str(BASE / '.deps'))
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen

OUT = BASE / '_kits-anteriores'   # solo lo usa el modo de comparación W/L/D; kit3 lo importa como biblioteca
FONTDIR = BASE / 'fuentes'
TTF = FONTDIR / 'AlbertSans.ttf'

# ------------------------------------------------------------------ fuente → curvas
@lru_cache(None)
def font(w):
    f = instantiateVariableFont(TTFont(str(TTF)), {'wght': w})
    b = io.BytesIO(); f.save(b)
    return f, hb.Font(hb.Face(b.getvalue())), f['head'].unitsPerEm

def label(text, x, base, size, weight, track=0.0, color='#000'):
    """Texto convertido a curvas. track en em. Devuelve (svg, ancho)."""
    f, h, upem = font(weight)
    gs = f.getGlyphSet()
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(h, buf, {'kern': True})
    s = ''; a = 0; tr = track * upem
    for i, p in zip(buf.glyph_infos, buf.glyph_positions):
        pen = SVGPathPen(gs); gs[f.getGlyphName(i.codepoint)].draw(pen)
        if pen.getCommands():
            s += f'<path transform="translate({a + p.x_offset:.1f} {p.y_offset})" d="{pen.getCommands()}"/>'
        a += p.x_advance + tr
    k = size / upem
    return (f'<g fill="{color}" transform="translate({x:.2f} {base:.2f}) scale({k:.5f} {-k:.5f})">{s}</g>',
            (a - tr) * k)

# ------------------------------------------------------------------ util
_uid = [0]
def uid(p='i'):
    _uid[0] += 1; return f'{p}{_uid[0]}'
def esc(s): return html.escape(s)
def svg(inner, w, h, title='Almost Normal Labs'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}" '
            f'role="img" aria-label="{esc(title)}">{inner}</svg>')
def svgvb(inner, vb, w, h, title='Almost Normal Labs'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="{" ".join(f"{v:g}" for v in vb)}" '
            f'role="img" aria-label="{esc(title)}">{inner}</svg>')
def embed(s, x, y, w):
    """Coloca un <svg> completo dentro de otro, a ancho w."""
    import re
    W, H = map(float, re.search(r'width="([.\d]+)" height="([.\d]+)"', s).groups())
    h = w * H / W
    s = s.replace(f'width="{W:g}" height="{H:g}"', f'x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"', 1)
    return s.replace(' xmlns="http://www.w3.org/2000/svg"', '', 1), h
def rect(x, y, w, h, c, r=0, extra=''): return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{c}" {extra}/>'
def t(s, x, y, z=20, c='#000', wt=500, sp=0, anchor='start', op=1):
    o = f' opacity="{op}"' if op != 1 else ''
    return (f'<text x="{x:g}" y="{y:g}" font-family="Albert Sans,Arial,sans-serif" font-weight="{wt}" font-size="{z:g}" '
            f'fill="{c}" letter-spacing="{sp:g}" text-anchor="{anchor}"{o}>{esc(s)}</text>')
def lines(s, x, y, z=20, c='#000', wt=500, lh=1.38, op=1):
    return ''.join(t(a, x, y + j * z * lh, z, c, wt, op=op) for j, a in enumerate(s.split('|')))
def hx(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def lum(h):
    return sum(k * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4)
               for k, v in zip((.2126, .7152, .0722), (x / 255 for x in hx(h))))
def contrast(a, b): A, B = lum(a), lum(b); return (max(A, B) + .05) / (min(A, B) + .05)
def on(h, dark='#141414', light='#FFFFFF'): return dark if contrast(h, dark) >= contrast(h, light) else light
def multiply(a, b): return '#%02X%02X%02X' % tuple(round(x * y / 255) for x, y in zip(hx(a), hx(b)))
def cmyk(h):
    r, g, b = (v / 255 for v in hx(h)); k = 1 - max(r, g, b)
    if k == 1: return (0, 0, 0, 100)
    return tuple(round(100 * v) for v in ((1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k))

# ------------------------------------------------------------------ propuestas
KITS = {
 'W': dict(name='Doble tinta', wt=720, tr=-.02, fs=.62, gap=.34,
   roles=dict(papel='#F5F1E8', tinta='#17123F', primario='#2F4BFF', secundario='#FF5AA8', acento='#FFD23F'),
   names=['Papel', 'Tinta', 'Ultramar', 'Rosa riso', 'Amarillo'],
   alts={'Mandarina': ['#F7F2EA', '#0F1B3D', '#1D4DFF', '#FF7A2F', '#B9F35A'],
         'Nocturno': ['#14123A', '#F3F0FF', '#5468FF', '#FF5C93', '#F5E65B']},
   lead='Dos tintas que se enciman,|como en risografía.',
   idea='Las dos ondas del signo ≈ se imprimen en tintas distintas.|Donde se cruzan aparece un tercer color. La segunda|tinta queda unos milímetros fuera de registro.',
   notes=['El ultramar y el rosa fluorescente reemplazan al índigo|y al azul pálido. El amarillo aparece una vez por pieza.',
          'La segunda onda queda desplazada. Ese desfase es|el «casi» del nombre y vuelve propio un signo común.',
          'Las ondas del patrón se enciman. Una sola banda|cambia a acento.'],
   rule='Encima bandas completas, nunca recortes|sueltos. Una banda de acento por composición.',
   voice='Empieza por la conclusión. Usa verbos concretos|y deja las cifras cerca de lo que describen.',
   claim='Lo que cambia|en el aire.'),
 'L': dict(name='Sello', wt=700, tr=-.01, fs=.5, gap=.26,
   roles=dict(papel='#FFF4EA', tinta='#2B0A1E', primario='#E2007A', secundario='#FFC23A', acento='#FF5A2C'),
   names=['Algodón', 'Tinta', 'Rosa mexicano', 'Cempasúchil', 'Mandarina'],
   alts={'Jacaranda': ['#F7F3FC', '#1F0F3A', '#7442E0', '#FFB1D6', '#FF6A3D'],
         'Buganvilia': ['#FFF6EE', '#2A0B19', '#B8135A', '#2FC7B0', '#FFCE3A']},
   lead='Un sello de una tinta.|Una esquina no se redondea.',
   idea='La ligadura «an» se cala dentro de un sello, como una|etiqueta de laboratorio o un timbre. Siempre va a una|sola tinta. Tres esquinas son redondas y una es recta.',
   notes=['El logo deja los dos colores. Una sola tinta lo hace|más fuerte en sellos, stickers, empaques y favicon.',
          'La esquina recta es el «casi»: el sello parece normal|hasta que lo ves dos veces. También marca dirección.',
          'El patrón repite «anan» como textura y una pieza|va de cabeza. La hoja de sellos sirve para empaque.'],
   rule='El sello siempre lleva la esquina recta abajo|a la derecha. En patrones, solo uno puede girar.',
   voice='Habla de tú. Empieza por la tarea de la persona|y explica qué puede hacer a continuación.',
   claim='Una pregunta|a la vez.'),
 'D': dict(name='Cuadernos', wt=880, tr=-.035, fs=.62, gap=.3,
   roles=dict(papel='#F3EBDD', tinta='#18171A', primario='#F0441F', secundario='#2445D6', acento='#FFC83A'),
   names=['Papel', 'Tinta', 'Tomate', 'Cobalto', 'Maíz'],
   alts={'Kraft y botella': ['#EADCC3', '#1A1A17', '#1E6B47', '#FF8FB1', '#FF5A1F'],
         'Lápiz': ['#F6F1E4', '#161616', '#FFB81C', '#161616', '#FF3B2F']},
   lead='Tres cuadernos de pie|y uno se recarga.',
   idea='Las barras horizontales se leían como un ícono de|menú. Ahora son lomos de pie: un librero mínimo.|El inclinado conserva la franja fuera de nivel.',
   notes=['Tomate y cobalto reemplazan al óxido y al beige.|El papel sigue cálido para el tono editorial.',
          'El símbolo pasa a vertical. Deja de parecer un|botón de interfaz y gana silueta propia.',
          'El patrón es un librero con lomos de alturas|distintas. Solo uno se inclina.'],
   rule='Lomos verticales y a nivel. Inclina uno solo|y deja que el texto se apoye en la repisa.',
   voice='Escribe como en una libreta de campo. Pon fecha,|lugar y una observación en cada entrada.',
   claim='Notas de|campo.'),
}
for k, K in KITS.items():
    r = K['roles']; K.update(bg=r['papel'], ink=r['tinta'], p=r['primario'], s=r['secundario'], a=r['acento'])

# ------------------------------------------------------------------ símbolos
BAND = 'M2 28Q30 4 56 20T110 15V37Q83 59 56 42T2 50Z'
LIG = '<circle cx="43" cy="53" r="29"/><path d="M72 22V91M72 53A30 30 0 0 1 132 53V91"/>'
SEAL = 'M24 0H106A24 24 0 0 1 130 24V130H24A24 24 0 0 1 0 106V24A24 24 0 0 1 24 0Z'
VB = {'W': (0, 8, 124, 76), 'L': (0, 0, 130, 130), 'D': (0, 8, 100, 98)}

def seal_mask():
    m = uid('m')
    d = (f'<mask id="{m}" maskUnits="userSpaceOnUse" x="-2" y="-2" width="134" height="134">'
         f'<path d="{SEAL}" fill="#fff"/><g transform="translate(12.4 27.9) scale(.72)" fill="none" '
         f'stroke="#000" stroke-width="20">{LIG}</g></mask>')
    return m, d

def symbol(k, col=None):
    """Contenido del símbolo en su viewBox. col=None → versión principal."""
    K = KITS[k]
    if k == 'W':
        if col:
            return f'<path d="{BAND}" fill="{col}"/><path d="{BAND}" transform="translate(7 32)" fill="{col}"/>'
        c = uid('c')
        return (f'<defs><clipPath id="{c}"><path d="{BAND}"/></clipPath></defs>'
                f'<path d="{BAND}" fill="{K["p"]}"/><path d="{BAND}" transform="translate(7 18)" fill="{K["s"]}"/>'
                f'<g clip-path="url(#{c})"><path d="{BAND}" transform="translate(7 18)" fill="{multiply(K["p"], K["s"])}"/></g>')
    if k == 'L':
        m, d = seal_mask()
        return f'<defs>{d}</defs><rect width="130" height="130" fill="{col or K["p"]}" mask="url(#{m})"/>'
    if k == 'D':
        a, b, c = (col, col, col) if col else (K['ink'], K['p'], K['a'])
        return (f'<rect x="4" y="30" width="20" height="68" fill="{a}"/><rect x="30" y="12" width="20" height="86" fill="{b}"/>'
                f'<rect x="56" y="22" width="20" height="76" fill="{c}" transform="rotate(17 56 98)"/>')

def sym_at(k, x, y, h, col=None):
    vb = VB[k]; w = h * vb[2] / vb[3]
    return (f'<svg x="{x:g}" y="{y:g}" width="{w:.2f}" height="{h:g}" viewBox="{" ".join(map(str, vb))}" overflow="visible">'
            f'{symbol(k, col)}</svg>'), w

def lockup(k, x, y, h, col=None, tcol=None):
    """Firma horizontal. Devuelve (svg, ancho total)."""
    K = KITS[k]; s, w = sym_at(k, x, y, h, col)
    fs = h * K['fs']
    g, tw = label('almost normal labs', x + w + h * K['gap'], y + h / 2 + fs * .3, fs, K['wt'], K['tr'], tcol or col or K['ink'])
    return s + g, w + h * K['gap'] + tw

def lockup_v(k, cx, y, h, col=None, tcol=None):
    K = KITS[k]; vb = VB[k]; w = h * vb[2] / vb[3]
    s, _ = sym_at(k, cx - w / 2, y, h, col)
    fs = h * .36
    _, tw = label('almost normal labs', 0, 0, fs, K['wt'], K['tr'])
    g, _ = label('almost normal labs', cx - tw / 2, y + h + fs * 1.25, fs, K['wt'], K['tr'], tcol or col or K['ink'])
    return s + g, max(w, tw), h + fs * 1.45

# ------------------------------------------------------------------ patrones
def band(y, amp, wl, th, ph, w):
    top, bot = [], []
    x = -30
    while x <= w + 30:
        yy = y + amp * math.sin(x / wl * 2 * math.pi + ph)
        top.append(f'{x:.1f} {yy:.1f}'); bot.insert(0, f'{x:.1f} {yy + th:.1f}'); x += 10
    return 'M' + 'L'.join(top) + 'L' + 'L'.join(bot) + 'Z'

def pattern(k, w, h, v='campo'):
    """v: campo | linea | grabado | negativo"""
    K = KITS[k]; bg, ink, p, s, a = K['bg'], K['ink'], K['p'], K['s'], K['a']
    mono = v in ('grabado', 'negativo')
    if v == 'grabado': bg, p, s, a = bg, ink, ink, ink
    if v == 'negativo': bg, p, s, a = K['p'], K['bg'], K['bg'], K['bg']
    o = rect(0, 0, w, h, bg)
    if k == 'W':
        g = max(h / 6.2, 60); thin = v in ('linea', 'negativo'); th = g * (.16 if thin else .6)
        amp = g * .55; wl = max(w * .62, 420)
        blue, pink, acc = [], [], ''
        kk, i = -2, 0
        while kk * g < h + g:
            blue.append(band(kk * g, amp, wl, th, 0, w))
            pb = band(kk * g + g * .42, amp, wl, th, .42, w)
            if i == 4 and not mono: acc = pb
            else: pink.append(pb)
            kk += 1; i += 1
        c = uid('c')
        o += ''.join(f'<path d="{d}" fill="{p}"/>' for d in blue)
        o += ''.join(f'<path d="{d}" fill="{s}"/>' for d in pink)
        if not mono:
            o += f'<defs><clipPath id="{c}">' + ''.join(f'<path d="{d}"/>' for d in blue) + '</clipPath></defs>'
            o += f'<g clip-path="url(#{c})">' + ''.join(f'<path d="{d}" fill="{multiply(p, s)}"/>' for d in pink) + '</g>'
        if acc: o += f'<path d="{acc}" fill="{a}"/>'
    elif k == 'L':
        if v == 'linea':                       # hoja de sellos
            m, d = seal_mask(); o += f'<defs>{d}</defs>'
            cell = max(h / 3.4, 70); sc = cell * .78 / 130; n = 0
            rows = int(h / cell) + 2; cols = int(w / cell) + 2
            for r in range(rows):
                for q in range(cols):
                    x = q * cell + (cell - 130 * sc) / 2 - cell * .25; y = r * cell + (cell - 130 * sc) / 2 - cell * .2
                    turn = (r == rows // 2 and q == cols // 2)
                    rot = ' rotate(90 65 65)' if turn else ''
                    o += f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.4f}){rot}"><rect width="130" height="130" fill="{a if turn else p}" mask="url(#{m})"/></g>'
        else:                                  # textura «anan»
            fg = bg if v != 'campo' else K['p']
            if v == 'campo': o = rect(0, 0, w, h, p)
            sc = max(h / 330, .42); sw = 16; uw = 150 * sc; rh = 100 * sc
            y = -rh * .2; r = 0
            while y < h + rh:
                off = (r % 2) * uw * .5; x = -uw + off; i = 0
                while x < w + uw:
                    flip = (r == 2 and i == int(w / uw / 2) + 1)
                    if v == 'campo': col = s if flip else (bg if r % 2 == 0 else s)
                    elif v == 'grabado': col = ink
                    else: col = K['bg']
                    if v == 'campo' and flip: col = a
                    tf = f'translate({x:.1f} {y:.1f}) scale({sc:.4f})' + (' rotate(180 72 56)' if flip else '')
                    o += f'<g transform="{tf}" fill="none" stroke="{col}" stroke-width="{sw}">{LIG}</g>'
                    x += uw; i += 1
                y += rh; r += 1
    elif k == 'D':
        R = random.Random(7); rows = 3 if h > 420 else 2; rh = h / rows; u = max(h / 600, .55)
        field = v == 'campo'
        if field: o = rect(0, 0, w, h, p); cols = [s, bg, s, ink, bg]
        elif v == 'linea': cols = [p, s, ink, p, s]
        elif v == 'grabado': cols = [ink]
        else: o = rect(0, 0, w, h, K['p']); cols = [K['bg']]
        shelf = K['bg'] if v == 'negativo' else ink
        for r in range(rows):
            base = (r + 1) * rh - 10 * u; x = -8; leaned = False
            while x < w + 10:
                sw = (16 + R.random() * 36) * u; sh = rh * (.42 + R.random() * .42); col = cols[int(R.random() * len(cols))]
                if r == 1 and not leaned and x > w * .55:
                    leaned = True; x += sw * .3
                    o += rect(x, base - sh, sw, sh, a if not mono else col, extra=f'transform="rotate(16 {x:.1f} {base:.1f})"')
                    x += sw + sh * .3 + 4 * u; continue
                o += rect(x, base - sh, sw, sh, col)
                if R.random() < .55 and not mono:
                    lc = bg if col == s else (s if col == bg else bg)
                    o += rect(x, base - sh + sh * .14, sw, 5 * u, lc)
                x += sw + 3 * u
            o += rect(0, base, w, 10 * u, shelf)
    return o

def pat(k, x, y, w, h, v='campo', r=0):
    c = ''
    if r:
        cid = uid('r'); c = f'<defs><clipPath id="{cid}"><rect width="{w:g}" height="{h:g}" rx="{r}"/></clipPath></defs>'
        return f'<svg x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}" overflow="hidden">{c}<g clip-path="url(#{cid})">{pattern(k, w, h, v)}</g></svg>'
    return f'<svg x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}" overflow="hidden">{pattern(k, w, h, v)}</svg>'

ICONS = ['M4 5Q12 3 16 8Q20 3 28 5V26Q21 24 16 28Q11 24 4 26ZM16 8V28', 'M4 26H28M7 21V15M16 21V6M25 21V11',
         'M3 16H7L10 8L14 25L19 5L23 20L26 16H29', 'M3 21H29M6 16A10 10 0 0 1 26 16M16 2V4M4 5L6 7M28 5L26 7',
         'M5 9L16 3L27 9V23L16 29L5 23ZM5 9L16 16L27 9M16 16V29', 'M5 6H26M5 26H26M7 7L17 16L7 25']
TOPICS = ['Educación', 'Finanzas', 'Bioacústica', 'Atmósfera', 'IA', 'Matemáticas']
def icon(j, c, sw=2.4):
    return f'<path d="{ICONS[j]}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'

# ------------------------------------------------------------------ plantillas
def tpl(k):
    K = KITS[k]; bg, ink, p, s, a = K['bg'], K['ink'], K['p'], K['s'], K['a']; mk = p
    T = {}
    # Tarjeta 3.5 x 2 in a 300 ppp / 2
    W, H = 1050, 600
    sy, sw_ = sym_at(k, 0, 0, 230, bg if on(mk) == '#FFFFFF' else ink)
    T['Tarjeta-frente'] = svg(rect(0, 0, W, H, mk) + sym_at(k, W / 2 - sw_ / 2, H / 2 - 115, 230, bg if on(mk) == '#FFFFFF' else ink)[0], W, H)
    lk, _ = lockup(k, 64, 64, 52)
    T['Tarjeta-reverso'] = svg(rect(0, 0, W, H, bg) + lk + t('[Nombre Apellido]', 66, 380, 42, ink, 720)
        + t('[Cargo]', 66, 432, 28, ink, 500, op=.75) + t('[correo]  ·  [teléfono]', 66, 530, 26, ink, 600)
        + rect(W - 24, 0, 24, H, a), W, H)
    # Membrete
    lk, _ = lockup(k, 62, 62, 44)
    T['Membrete-carta'] = svg(rect(0, 0, 850, 1100, '#FFFFFF') + lk + pat(k, 640, 52, 150, 64)
        + f'<path d="M62 150H788" stroke="{ink}" stroke-opacity=".15"/>' + t('México, [fecha]', 62, 220, 18, ink)
        + t('[Asunto]', 62, 300, 30, ink, 720) + lines('[Destinatario]| |[Texto de la carta]| | |[Nombre y cargo]', 62, 380, 19, ink)
        + f'<path d="M62 1000H788" stroke="{ink}" stroke-opacity=".15"/>' + t('Almost Normal Labs  ·  México  ·  [sitio web]', 62, 1046, 16, ink)
        + sym_at(k, 740, 1018, 44)[0], 850, 1100)
    # Presentación
    lk, _ = lockup(k, 72, 66, 48)
    T['Presentacion-16x9'] = svg(rect(0, 0, 1600, 900, bg) + lk + t('INVESTIGACIÓN ABIERTA  /  01', 76, 340, 18, ink, 750, 2.4)
        + t('Física', 70, 470, 104, ink, 780, -3) + t('atmosférica', 70, 580, 104, ink, 780, -3)
        + t('[Nombre]  /  [Fecha]', 76, 800, 28, ink, 500) + pat(k, 960, 0, 640, 900), 1600, 900)
    # Firma de correo
    lk, _ = lockup(k, 16, 20, 34)
    T['Firma-correo'] = svg(rect(0, 0, 664, 172, '#FFFFFF') + lk + t('[Nombre]  /  [Cargo]', 18, 102, 20, ink, 650)
        + t('[Correo]  ·  [Sitio web]', 18, 136, 18, ink) + pat(k, 500, 20, 144, 132, r=8), 664, 172)
    # Cuaderno
    lk, _ = lockup(k, 48, 760, 30)
    T['Cuaderno'] = svg(rect(0, 0, 600, 850, bg) + pat(k, 0, 0, 600, 540) + t('CUADERNO DE CAMPO', 50, 610, 15, ink, 750, 2)
        + lines(K['claim'], 48, 668, 50, ink, 780, 1.05) + lk, 600, 850)
    # Cartel
    lk, _ = lockup(k, 72, 1520, 60)
    T['Cartel'] = svg(rect(0, 0, 1200, 1640, bg) + pat(k, 0, 0, 1200, 940) + t('INFORME ABIERTO 03 · 2026', 74, 1060, 26, ink, 750, 3)
        + t('Bioacústica', 68, 1190, 116, ink, 790, -3.5) + t('en la ciudad', 68, 1310, 116, ink, 790, -3.5)
        + t('Qué se escucha a las 5 a. m. en doce parques.', 74, 1400, 34, ink, 500, op=.8)
        + f'<path d="M72 1470H1128" stroke="{ink}" stroke-opacity=".18" stroke-width="2"/>' + lk, 1200, 1640)
    # Publicación
    lk, lw = lockup(k, 0, 0, 52)
    tc = on(s, ink, '#FFFFFF')
    T['Publicacion'] = svg(rect(0, 0, 1080, 1080, s) + lines('Casi normal|también se|puede medir.', 64, 190, 112, tc, 800, 1.0)
        + pat(k, 0, 620, 1080, 460) + rect(64, 930, lw + 64, 92, bg) + lockup(k, 96, 950, 52)[0], 1080, 1080)
    # Cabecera
    lk, lw = lockup(k, 0, 0, 64)
    T['Cabecera'] = svg(pat(k, 0, 0, 1500, 500) + rect(80, 300, lw + 80, 130, bg) + lockup(k, 120, 333, 64)[0], 1500, 500)
    # Inicio web
    tb = on(p)
    lk, _ = lockup(k, 64, 44, 36)
    nav = ''.join(t(n, 1040 + i * 130, 70, 18, ink, 620) for i, n in enumerate(['Aplicaciones', 'Investigación', 'Estudio']))
    T['Inicio-web'] = svg(rect(0, 0, 1440, 900, bg) + lk + nav
        + t('Herramientas', 64, 300, 88, ink, 780, -3) + t('para la vida', 64, 392, 88, ink, 780, -3) + t('diaria.', 64, 484, 88, ink, 780, -3)
        + t('Un estudio independiente en México.', 68, 548, 24, ink, 500, op=.8)
        + rect(64, 600, 250, 64, p, 32) + t('Ver aplicaciones', 189, 640, 20, tb, 700, anchor='middle')
        + t('Leer investigación →', 344, 640, 20, ink, 650) + pat(k, 700, 150, 676, 680, r=18), 1440, 900)
    return T

def avatar(k, size=512):
    K = KITS[k]
    if k == 'L':   # el sello es el avatar
        inner = rect(0, 0, 512, 512, K['bg']) + sym_at(k, 76, 76, 360)[0]
    else:
        col = K['bg'] if on(K['p']) == '#FFFFFF' else K['ink']
        vb = VB[k]; h = 230; w = h * vb[2] / vb[3]
        inner = rect(0, 0, 512, 512, K['p']) + sym_at(k, 256 - w / 2, 256 - h / 2, h, col)[0]
    return svg(inner, 512, 512)

# ------------------------------------------------------------------ manual
def page(k, n, title, body, total=10):
    K = KITS[k]; ink = K['ink']
    return svg(rect(0, 0, 1200, 800, K['bg']) + t(f'{k}  /  {title.upper()}', 48, 52, 14, ink, 750, 2)
               + t('Almost Normal Labs · Manual de identidad', 1152, 52, 15, ink, 600, anchor='end')
               + f'<path d="M48 72H1152" stroke="{ink}" stroke-opacity=".15"/>' + body
               + t(f'{K["name"]}  /  {n:02} — {total:02}', 48, 768, 14, ink, 650)
               + t('Estudio independiente · México', 1152, 768, 14, ink, 500, anchor='end'), 1200, 800)

def manual(k, T):
    K = KITS[k]; bg, ink, p, s, a = K['bg'], K['ink'], K['p'], K['s'], K['a']
    P = []
    # 1 portada
    lk, _ = lockup(k, 72, 596, 62)
    P.append(svg(pat(k, 0, 0, 1200, 800) + rect(40, 560, 640, 200, bg) + lk
                 + t('Manual de identidad · Aplicaciones e investigación abierta · México', 74, 718, 16, ink, 550, op=.8)
                 + rect(0, 0, 1200, 0, bg), 1200, 800))
    # 2 concepto
    b = lines(K['lead'], 48, 160, 42, ink, 780, 1.1) + lines(K['idea'], 48, 330, 20, ink, 500)
    for i, n in enumerate(K['notes']):
        y = 150 + i * 132
        b += f'<path d="M660 {y - 34}H1152" stroke="{ink}" stroke-opacity=".15"/>' + t(f'{i + 1:02}', 660, y, 13, ink, 750, op=.6) + lines(n, 700, y, 18, ink)
    b += rect(48, 470, 560, 240, p, 10)
    col = bg if on(p) == '#FFFFFF' else ink
    vb = VB[k]; hh = 150; ww = hh * vb[2] / vb[3]
    b += sym_at(k, 328 - ww / 2, 515, hh, col)[0]
    b += t('LA REGLA', 660, 520, 13, ink, 750, 2) + lines('Todo es regular salvo una cosa.|Ese «casi» es la marca.', 660, 566, 30, ink, 720, 1.2)
    P.append(page(k, 2, 'Concepto', b))
    # 3 firma y proporciones
    b = rect(48, 104, 1104, 300, s if k != 'D' else '#FFFFFF', 10)
    lk, lw = lockup(k, 0, 0, 90)
    x0 = 600 - lw / 2
    b += rect(x0 - 45, 164, lw + 90, 180, bg) + lockup(k, x0, 209, 90)[0]
    b += f'<path d="M{x0 - 45} 154h45M{x0 - 45} 148v12M{x0} 148v12" stroke="{ink}" stroke-width="1.5"/>' + t('½ x', x0 - 34, 142, 13, ink, 650)
    b += f'<path d="M{x0 - 14} 209v90M{x0 - 20} 209h12M{x0 - 20} 299h12" stroke="{ink}" stroke-width="1.5"/>' + t('x', x0 - 30, 260, 14, ink, 700)
    b += t('ÁREA LIBRE', 70, 386, 12, on(s if k != 'D' else '#FFFFFF'), 750, 2)
    b += t('Escala y uso', 48, 470, 40, ink, 760, -1) + lines('x es el alto del símbolo. Deja al menos medio x|libre alrededor de la firma. No muevas el símbolo|ni cambies el espaciado del nombre.', 48, 512, 19, ink)
    b += lines('Para créditos pequeños usa la firma a una tinta.', 48, 610, 19, ink)
    b += t('MÍNIMOS', 640, 456, 13, ink, 750, 2)
    l1, _ = lockup(k, 640, 482, 28); b += l1 + t('160 px  /  34 mm', 1152, 502, 18, ink, 550, anchor='end')
    b += sym_at(k, 640, 544, 24)[0] + t('24 px  /  6 mm', 1152, 563, 18, ink, 550, anchor='end')
    lv, wv, hv = lockup_v(k, 700, 600, 52)
    b += lv + t('Firma vertical', 1152, 636, 18, ink, 650, anchor='end') + t('para formatos cuadrados', 1152, 662, 16, ink, 500, anchor='end', op=.7)
    P.append(page(k, 3, 'Firma y proporciones', b))
    # 4 versiones
    b = ''
    tiles = [('Principal', bg, None, None), ('Una tinta', p, (bg if on(p) == '#FFFFFF' else ink), None),
             ('Inverso', ink, bg, None), ('Sobre secundario', s, (ink if on(s) != '#FFFFFF' else bg), None)]
    for i, (nm, f, col, _) in enumerate(tiles):
        x = 48 + (i % 2) * 558; y = 100 + (i // 2) * 300
        b += rect(x, y, 546, 284, f, 10, f'stroke="{ink}" stroke-opacity="{.15 if f == bg else 0}"')
        lk, lw = lockup(k, 0, 0, 56, col)
        b += lockup(k, x + 273 - lw / 2, y + 112, 56, col)[0] + t(nm.upper(), x + 20, y + 264, 12, on(f, ink, '#FFFFFF') if f != bg else ink, 750, 2)
    P.append(page(k, 4, 'Versiones', b))
    # 5 usos incorrectos
    b = ''; bad = ['No lo estires', 'No cambies los colores', 'No lo gires', 'No agregues sombras', 'No lo pongas sobre el patrón', 'No cambies la letra']
    for i, nm in enumerate(bad):
        x = 48 + (i % 3) * 372; y = 100 + (i // 3) * 316
        b += rect(x, y, 360, 250, '#FFFFFF', 10, f'stroke="{ink}" stroke-opacity=".12"')
        lk, lw = lockup(k, 0, 0, 34)
        cx = x + 180 - lw / 2; cy = y + 108
        if i == 0: b += f'<g transform="translate({x + 180} {cy + 17}) scale(1.25 .7) translate({-lw / 2} -17)">{lockup(k, 0, 0, 34)[0]}</g>'
        elif i == 1: b += lockup(k, cx, cy, 34, '#3BA55C', '#7A5CFF')[0]
        elif i == 2: b += f'<g transform="rotate(-14 {x + 180} {cy + 17})">{lockup(k, cx, cy, 34)[0]}</g>'
        elif i == 3: b += f'<g opacity=".35" transform="translate(5 6)">{lockup(k, cx, cy, 34, "#000")[0]}</g>' + lockup(k, cx, cy, 34)[0]
        elif i == 4: b += pat(k, x, y, 360, 250, r=10) + lockup(k, cx, cy, 34)[0]
        else:
            b += sym_at(k, cx, cy, 34)[0] + f'<text x="{cx + 34 * VB[k][2] / VB[k][3] + 10}" y="{cy + 26}" font-family="Georgia,serif" font-style="italic" font-size="24" fill="{ink}">Almost Normal Labs</text>'
        b += f'<path d="M{x + 324} {y + 20}l18 18m0 -18l-18 18" stroke="#D0021B" stroke-width="3" stroke-linecap="round"/>'
        b += t(nm, x, y + 282, 18, ink, 650)
    P.append(page(k, 5, 'Usos incorrectos', b))
    # 6 color
    b = ''; cols = [bg, ink, p, s, a]; roles = ['Papel', 'Tinta', 'Primario', 'Secundario', 'Acento']; pct = ['55 %', '20 %', '15 %', '7 %', '3 %']
    for j, (h, nm) in enumerate(zip(cols, K['names'])):
        x = 48 + j * 222; fg = on(h, ink, '#FFFFFF')
        b += rect(x, 100, 210, 200, h, 10, f'stroke="{ink}" stroke-opacity="{.15 if h == bg else 0}"')
        b += t(nm.upper(), x + 16, 130, 12, fg, 750, 1.6) + t(h, x + 16, 282, 22, fg, 700)
        b += t(roles[j] + '  ·  ' + pct[j], x, 330, 17, ink, 700) + t('RGB ' + ' '.join(map(str, hx(h))), x, 356, 15, ink)
        b += t('CMYK ' + ' '.join(map(str, cmyk(h))) + ' (aprox.)', x, 378, 15, ink, op=.75)
    x = 48
    for h, f in zip(cols, [55, 20, 15, 7, 3]):
        w = 1104 * f / 100; b += rect(x, 404, w, 20, h, 0, f'stroke="{ink}" stroke-opacity="{.15 if h == bg else 0}"'); x += w
    op_ = on(p, ink, '#FFFFFF')
    pairs = [('Tinta sobre papel', ink, bg), (('Blanco' if op_ == '#FFFFFF' else 'Tinta') + ' sobre primario', op_, p), (('Blanco' if on(s, ink, '#FFFFFF') == '#FFFFFF' else 'Tinta') + ' sobre secundario', on(s, ink, '#FFFFFF'), s)]
    b += t('CONTRASTE', 48, 480, 13, ink, 750, 2)
    for i, (nm, f, g) in enumerate(pairs):
        b += rect(48, 500 + i * 54, 42, 42, g, 6, f'stroke="{ink}" stroke-opacity=".15"') + t('Aa', 69, 528 + i * 54, 18, f, 750, anchor='middle')
        b += t(f'{nm}  ·  {contrast(f, g):.1f} : 1', 104, 527 + i * 54, 18, ink, 550)
    b += t('PALETAS ALTERNATIVAS', 640, 480, 13, ink, 750, 2)
    for i, (nm, cs) in enumerate(K['alts'].items()):
        y = 500 + i * 80
        for j, h in enumerate(cs): b += rect(640 + j * 64, y, 60, 56, h, 6, f'stroke="{ink}" stroke-opacity=".12"')
        b += t(nm, 970, y + 34, 18, ink, 650)
    b += lines('Valores en sRGB. El CMYK es una guía: pide|prueba de color antes de imprimir.', 640, 680, 15, ink, op=.75)
    P.append(page(k, 6, 'Color', b))
    # 7 tipografía
    b = t('Albert Sans', 48, 200, 96, ink, 780, -3) + lines('Una sola familia, libre (OFL). Sirve para títulos,|lectura e interfaz. Archivos en 06-Fuentes.', 52, 250, 19, ink)
    for i, (w, nm) in enumerate([(800, 'ExtraBold 800'), (700, 'Bold 700'), (600, 'SemiBold 600'), (500, 'Medium 500'), (400, 'Regular 400')]):
        b += t('Aa', 660 + i * 100, 200, 56, ink, w) + t(nm.split()[0], 660 + i * 100, 232, 12, ink, 600, op=.7)
    rows = [('Título', 'El día a día', 64, 780, -2, '760–800 · 48–72 px · −3 %'), ('Subtítulo', 'Herramientas para la vida diaria', 32, 700, -.6, '700 · 24–32 px'),
            ('Lectura', 'Publicamos lo que aprendemos, también lo que no salió.', 20, 480, 0, '450–500 · 16–20 px · interlínea 1.45'),
            ('Etiqueta', 'INFORME ABIERTO 03', 14, 750, 2, '700–750 · 12–14 px · +14 %')]
    for i, (nm, ex, z, w, sp, spec) in enumerate(rows):
        y = 350 + i * 96
        b += f'<path d="M48 {y - 40}H1152" stroke="{ink}" stroke-opacity=".12"/>' + t(nm.upper(), 48, y, 12, ink, 750, 2, op=.7)
        b += t(ex, 230, y + (8 if z > 40 else 0), z, ink, w, sp) + t(spec, 1152, y, 14, ink, 500, anchor='end', op=.75)
    P.append(page(k, 7, 'Tipografía', b))
    # 8 patrón y gráficos
    b = pat(k, 48, 100, 540, 330, 'campo', 10) + pat(k, 612, 100, 540, 330, 'linea', 10)
    b += f'<rect x="612" y="100" width="540" height="330" rx="10" fill="none" stroke="{ink}" stroke-opacity=".15"/>'
    b += t('COMPOSICIÓN', 48, 478, 13, ink, 750, 2) + lines(K['rule'], 48, 508, 18, ink)
    b += t('VOZ', 612, 478, 13, ink, 750, 2) + lines(K['voice'], 612, 508, 18, ink)
    for j, n in enumerate(TOPICS):
        x = 48 + j * 184
        b += f'<svg x="{x}" y="604" width="40" height="40" viewBox="0 0 32 32">{icon(j, p if k != "L" else ink)}</svg>' + t(n, x, 674, 16, ink, 620)
    P.append(page(k, 8, 'Patrón, íconos y voz', b))
    # 9 papelería
    b = ''
    e, h1 = embed(T['Tarjeta-frente'], 48, 100, 330); b += e
    e, h2 = embed(T['Tarjeta-reverso'], 48, 100 + h1 + 16, 330); b += e + f'<rect x="48" y="{116 + h1}" width="330" height="{h2}" fill="none" stroke="{ink}" stroke-opacity=".15"/>'
    e, hm = embed(T['Membrete-carta'], 410, 100, 300); b += e + f'<rect x="410" y="100" width="300" height="{hm:.0f}" fill="none" stroke="{ink}" stroke-opacity=".15"/>'
    e, hc = embed(T['Cuaderno'], 742, 100, 290); b += e
    b += t('Tarjeta 9 × 5 cm', 48, 100 + h1 + h2 + 46, 15, ink, 650) + t('Carta', 410, 100 + hm + 26, 15, ink, 650) + t('Cuaderno', 742, 100 + hc + 26, 15, ink, 650)
    e, he = embed(T['Firma-correo'], 48, 100 + h1 + h2 + 70, 330); b += e
    P.append(page(k, 9, 'Papelería', b))
    # 10 pantalla
    b = ''
    e, hw = embed(T['Inicio-web'], 48, 100, 600); b += e + f'<rect x="48" y="100" width="600" height="{hw:.0f}" fill="none" stroke="{ink}" stroke-opacity=".15"/>'
    e, hb_ = embed(T['Cabecera'], 48, 100 + hw + 18, 600); b += e
    b += t('Sitio web · Cabecera de redes', 48, 100 + hw + hb_ + 44, 15, ink, 650)
    e, hp = embed(T['Publicacion'], 680, 100, 300); b += e + t('Publicación 1080 × 1080', 680, 100 + hp + 26, 15, ink, 650)
    for i, sz in enumerate([120, 64, 32]):
        e, _ = embed(avatar(k), 1004 + (0 if i == 0 else (0 if i == 1 else 76)), 100 + (0 if i == 0 else 140), sz); b += e
    b += t('Avatar e ícono', 1004, 100 + 140 + 64 + 30, 15, ink, 650)
    P.append(page(k, 10, 'Pantalla', b))
    return P

# ------------------------------------------------------------------ escribir
def put(path, s):
    path.parent.mkdir(parents=True, exist_ok=True); path.write_text(s, encoding='utf-8')

def build(k, exports):
    K = KITS[k]; f = OUT / k
    if f.exists(): shutil.rmtree(f)
    for d in ['01-Marca', '02-Color', '03-Graficos', '04-Plantillas', '05-Digital', '06-Fuentes']: (f / d).mkdir(parents=True)
    # marca
    modes = [('principal', None, None), ('una-tinta', '#000000', '#000000'), ('inverso', K['bg'], K['bg']), ('cromatico', K['p'], K['p']), ('tinta', K['ink'], K['ink'])]
    for mode, col, tc in modes:
        lk, lw = lockup(k, 20, 20, 100, col, tc)
        put(f / '01-Marca' / f'firma-{mode}.svg', svg(lk, round(lw + 40), 140)); exports.append((f / '01-Marca' / f'firma-{mode}.svg', 2400))
        lv, wv, hv = lockup_v(k, 0, 0, 100, col, tc)
        lv, wv, hv = lockup_v(k, wv / 2 + 20, 20, 100, col, tc)
        put(f / '01-Marca' / f'firma-vertical-{mode}.svg', svg(lv, round(wv + 40), round(hv + 40))); exports.append((f / '01-Marca' / f'firma-vertical-{mode}.svg', 1600))
        vb = VB[k]; vb2 = (vb[0] - 6, vb[1] - 6, vb[2] + 12, vb[3] + 12)
        put(f / '01-Marca' / f'simbolo-{mode}.svg', svgvb(symbol(k, col), vb2, round(vb2[2] * 4), round(vb2[3] * 4))); exports.append((f / '01-Marca' / f'simbolo-{mode}.svg', 1024))
    # color
    roles = ['papel', 'tinta', 'primario', 'secundario', 'acento']; cols = [K['roles'][r] for r in roles]
    put(f / '02-Color' / 'paleta.json', json.dumps({'principal': dict(zip(roles, cols)), 'nombres': dict(zip(roles, K['names'])),
        'alternativas': {n: dict(zip(roles, c)) for n, c in K['alts'].items()}}, indent=2, ensure_ascii=False))
    put(f / '02-Color' / 'variables.css', ':root {\n' + ''.join(f'  --anl-{a}: {b};\n' for a, b in zip(roles, cols)) + '}\n'
        + ''.join(f'\n/* {n} */\n[data-paleta="{n.lower().replace(" ", "-")}"] {{\n' + ''.join(f'  --anl-{a}: {b};\n' for a, b in zip(roles, c)) + '}\n' for n, c in K['alts'].items()))
    put(f / '02-Color' / 'paleta.gpl', f'GIMP Palette\nName: ANL {k} {K["name"]}\nColumns: 5\n#\n' + ''.join(' '.join(map(str, hx(h))) + f' {n}\n' for h, n in zip(cols, K['names'])))
    put(f / '02-Color' / 'paleta.ase.txt', 'Adobe: importa paleta.gpl o copia los HEX de paleta.json.\n' + ''.join(f'{n}: {h}  RGB {hx(h)}  CMYK aprox. {cmyk(h)}\n' for h, n in zip(cols, K['names'])))
    # gráficos
    for v in ['campo', 'linea', 'grabado', 'negativo']:
        put(f / '03-Graficos' / f'patron-{v}.svg', svg(pattern(k, 1200, 800, v), 1200, 800)); exports.append((f / '03-Graficos' / f'patron-{v}.svg', 2400))
    for j, n in enumerate(TOPICS):
        put(f / '03-Graficos' / 'iconos' / f'icono-{n}.svg', svgvb(icon(j, K['ink']), (0, 0, 32, 32), 64, 64))
    # plantillas
    T = tpl(k)
    for n, s in T.items():
        put(f / '04-Plantillas' / f'{n}.svg', s); exports.append((f / '04-Plantillas' / f'{n}.svg', 2000))
    # digital
    av = avatar(k); put(f / '05-Digital' / 'avatar.svg', av); put(f / '05-Digital' / 'favicon.svg', av)
    for size in [16, 32, 64, 180, 192, 512]: exports.append((f / '05-Digital' / 'avatar.svg', size, f'icono-{size}.png'))
    # fuentes
    for p in [TTF, FONTDIR / 'AlbertSans-OFL.txt', FONTDIR / 'albert-sans-latin.woff2', FONTDIR / 'albert-sans-latin-ext.woff2']:
        shutil.copy(p, f / '06-Fuentes')
    pages = manual(k, T)
    for i, pg in enumerate(pages): put(OUT / '_paginas' / f'{k}-{i + 1:02}.svg', pg)
    put(f / 'LEEME.txt', f'Almost Normal Labs · {k} {K["name"]}\n\n01-Marca      firma horizontal, vertical y símbolo en 5 versiones (SVG + PNG)\n'
        '02-Color      paleta principal y alternativas (JSON, CSS, GPL)\n03-Graficos   patrones e íconos\n04-Plantillas papelería y piezas digitales (SVG editable + PNG)\n'
        '05-Digital    avatar, favicon e íconos de app\n06-Fuentes    Albert Sans (OFL)\nManual.pdf    manual de identidad\n\n'
        'Las firmas y símbolos están en curvas. Las plantillas usan texto editable en Albert Sans: instala la fuente antes de abrirlas.\n')
    return pages

def main():
    quick = 'quick' in sys.argv
    exports = []; allpages = {}
    for k in KITS: allpages[k] = build(k, exports)
    fcss = ''.join("@font-face{font-family:'Albert Sans';font-weight:100 900;src:url(data:font/woff2;base64,"
                   + base64.b64encode((FONTDIR / f).read_bytes()).decode() + ")}" for f in ['albert-sans-latin.woff2', 'albert-sans-latin-ext.woff2'])
    from playwright.sync_api import sync_playwright
    import pymupdf
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={'width': 1200, 'height': 800})
        for k, pages in allpages.items():
            doc = ('<!doctype html><meta charset="utf-8"><style>' + fcss + '@page{size:1200px 800px;margin:0}body{margin:0}'
                   'body>svg{display:block;width:1200px;height:800px;page-break-after:always}</style>' + ''.join(pages))
            tmp = OUT / '_paginas' / f'{k}.html'; put(tmp, doc)
            pg.goto(tmp.resolve().as_uri()); pg.evaluate('document.fonts.ready')
            pg.pdf(path=str(OUT / k / 'Manual.pdf'), width='1200px', height='800px', print_background=True)
            pg.screenshot(path=str(OUT / '_paginas' / f'{k}-preview.png'), full_page=True)
        if not quick:
            for e in exports:
                path, w = e[:2]; dst = path.with_name(e[2]) if len(e) > 2 else path.with_suffix('.png')
                pg.set_content('<!doctype html><meta charset="utf-8"><style>' + fcss + f'body{{margin:0}}body>svg{{display:block;width:{w}px;height:auto}}</style>' + path.read_text(encoding='utf-8'))
                pg.evaluate('document.fonts.ready')
                pg.locator('body>svg').screenshot(path=str(dst), omit_background=True)
        br.close()
    # zips
    for k in KITS:
        z = OUT / f'ANL-{k}-{KITS[k]["name"].replace(" ", "-")}.zip'
        with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
            for p in (OUT / k).rglob('*'):
                if p.is_file(): zf.write(p, p.relative_to(OUT))
    print('ok', len(exports), 'exportaciones')

if __name__ == '__main__':
    main()
