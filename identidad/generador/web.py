"""Sitio web de Almost Normal Labs → web/  (py -3.14 identidad/generador/web.py)
Todo el color sale de variables CSS, así que Riso/Nocturno cambia la página entera."""
import shutil, json
from pathlib import Path
from kit3 import (RISO, NOCT, VB, lockup, sym_at, label, band, pattern, uid, favicon, svg, rect, t, lines)
from kit2 import esc

BASE = Path(__file__).parent
WEB = BASE.parent.parent / 'web'
FONTS = BASE / 'fuentes'
V = dict(bg='var(--bg)', ink='var(--ink)', p='var(--p)', s='var(--s)', a='var(--a)', mix='var(--mix)')

# ------------------------------------------------------------------ piezas SVG
def logo(h=40, anim=False, cls='logo', tcol=None):
    lk, lw = lockup(V, 0, 6, h, tcol=tcol, anim=anim)
    return f'<svg class="{cls}" viewBox="0 0 {lw + 2:.0f} {h + 12}" role="img" aria-label="Almost Normal Labs">{lk}</svg>'

def mark(h=100, anim=True, cls='mark'):
    w = h * VB[2] / VB[3]
    s, _ = sym_at(V, 0, 0, h, anim=anim)
    return f'<svg class="{cls}" viewBox="0 0 {w:.1f} {h}" aria-hidden="true">{s}</svg>'

def waves(w, h, seed=0, thin=False, accent_row=4, cls='waves'):
    """Patrón en capas: tinta 1, tinta 2 (que entra «fuera de registro») y el cruce."""
    g = max(h / 6.2, 60); th = g * (.16 if thin else .6); amp = g * .55; wl = max(w * .62, 420); ph = seed * .7
    blue, pink, acc = [], [], ''
    k, i = -2, 0
    while k * g < h + g:
        blue.append(band(k * g, amp, wl, th, ph, w))
        pb = band(k * g + g * .42, amp, wl, th, ph + .42, w)
        if i == accent_row: acc = pb
        else: pink.append(pb)
        k += 1; i += 1
    cid = uid('w')
    o = f'<rect width="{w}" height="{h}" fill="var(--bg)"/>'
    o += '<g class="t1">' + ''.join(f'<path d="{d}" fill="var(--p)"/>' for d in blue) + '</g>'
    o += '<g class="t2">' + ''.join(f'<path d="{d}" fill="var(--s)"/>' for d in pink) + '</g>'
    o += f'<defs><clipPath id="{cid}">' + ''.join(f'<path d="{d}"/>' for d in blue) + '</clipPath></defs>'
    o += f'<g clip-path="url(#{cid})"><g class="t2">' + ''.join(f'<path d="{d}" fill="var(--mix)"/>' for d in pink) + '</g></g>'
    if acc: o += f'<g class="t2"><path d="{acc}" fill="var(--a)"/></g>'
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{o}</svg>'

def lines_on(w, h, bg, fg, seed=0):
    """Ondas finas de un color sobre un fondo (para las bandas de producto)."""
    c = dict(bg=fg, ink=fg, p=bg, s=fg, a=fg, mix=fg)
    return f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{pattern(c, w, h, "negativo", seed)}</svg>'

def big_word(text, col='currentColor', wt=800, tr=-.035):
    g, w = label(text, 0, 80, 100, wt, tr, col)
    return f'<svg class="bigword" viewBox="0 -6 {w + 4:.0f} 112" role="img" aria-label="{esc(text)}">{g}</svg>'

def colorbar_html():
    return '<span class="cbar" aria-hidden="true"><i style="background:var(--p)"></i><i style="background:var(--mix)"></i><i style="background:var(--s)"></i><i style="background:var(--a)"></i></span>'

REG = '<svg class="reg" viewBox="-20 -20 40 40" aria-hidden="true"><circle r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M-18 0H18M0 -18V18" stroke="currentColor" stroke-width="2"/></svg>'

# ------------------------------------------------------------------ contenido
PRODUCTS = [
    dict(name='hibi.', area='Educación', lead='La gestión de tus clases, sin el ruido.',
         body='Alumnos, grupos, asistencia, calificaciones y pagos en un solo lugar para quienes dan clases por su cuenta. Funciona en la compu y en el teléfono, con tus datos cifrados.',
         link=('Probar hibi', 'https://usehibi.pages.dev/'), bg='var(--p)', fg='#FFFFFF', line='var(--bg)'),
    dict(name='zeni', area='Finanzas personales', lead='Tu dinero, claro y en calma.',
         body='Seguimiento de gastos sin gráficas que griten ni alertas de pánico. Lo justo para saber cómo vas.',
         link=None, bg='var(--s)', fg='#17123F', line='#17123F'),
    dict(name='mori.', area='Naturaleza y bioacústica', lead='Escucha, identifica, documenta.',
         body='Reconoce 11 377 especies por su canto. Su versión sin conexión, mori. v1 Pocket, cabe en 182 MB y está lista para Android, iOS y Python. Abierto, con licencia Apache-2.0.',
         link=('Ver el código', 'https://github.com/almost-normal-labs/mori'), bg='var(--ink)', fg='var(--bg)', line='var(--s)'),
]
STATS = [('11 377', 'especies que mori reconoce por su canto'), ('5 / 5', 'sitios nuevos, en cinco continentes, donde mori. v1 supera a sus modelos base'),
         ('35–182 MB', 'lo que pesa mori. v1 Pocket sin conexión, según la región'), ('3', 'teoremas demostrados y verificados en Lean 4')]
RESEARCH = [
    ('Bioacústica', 'mori. v1', 'Dos modelos base abiertos (Perch 2.0 y BirdNET+ V3.0) unidos por una red aprendida de 2 MB. Evaluado en cinco sitios nunca vistos, uno por continente. Su paquete sin conexión, mori. v1 Pocket, ocupa 182 MB.', ('Código y artículo', 'https://github.com/almost-normal-labs/mori'), 0),
    ('Atmósfera', 'DK-PINN · PM₂.₅', 'Física óptica para sensores de calidad del aire de bajo costo: una deconvolución de dispersión de Mie con núcleos complementarios que separa partículas submicrónicas que estos sensores suelen confundir.', None, 2),
    ('Matemáticas', 'Supercongruencias de Bala', 'Demostraciones verificadas por máquina en Lean 4 de congruencias conjeturadas por Peter Bala (OEIS A363983, A363984, A372214 y más), incluido un contraejemplo a una afirmación publicada.', ('Repositorio', 'https://github.com/erickxsan/bala-supercongruences'), 4),
]
PRINCIPLES = [('Calma antes que ruido', 'Apps que te ayudan a terminar y salir. Sin notificaciones de más.'),
              ('Abierto por defecto', 'Código, modelos y datos con licencias abiertas siempre que se pueda.'),
              ('Medido, no supuesto', 'Publicamos cifras y métodos. También lo que no funcionó.'),
              ('Hecho en México', 'Pensado para funcionar aquí: sin conexión, en teléfonos modestos y en español.')]
MARQUEE = ['hibi.', 'zeni', 'mori.', 'bioacústica', 'atmósfera', 'matemáticas', 'ciencia abierta', 'hecho en México']

# ------------------------------------------------------------------ página
def build():
    if WEB.exists(): shutil.rmtree(WEB)
    (WEB / 'fonts').mkdir(parents=True); (WEB / 'img').mkdir()
    for f in ['albert-sans-latin.woff2', 'albert-sans-latin-ext.woff2']: shutil.copy(FONTS / f, WEB / 'fonts')
    (WEB / 'favicon.svg').write_text(favicon(), encoding='utf-8')
    og = svg(rect(0, 0, 1200, 630, RISO['bg']) + f'<svg x="640" y="0" width="560" height="630" viewBox="0 0 560 630">{pattern(RISO, 560, 630)}</svg>'
             + lockup(RISO, 64, 70, 52)[0] + lines('Herramientas tranquilas|para la vida diaria.|Ciencia abierta para|el mundo real.', 64, 250, 44, RISO['ink'], 770, 1.15)
             + t('almostnormallabs.com', 66, 560, 22, RISO['ink'], 600, op=.75), 1200, 630)
    (WEB / 'img' / 'og.svg').write_text(og, encoding='utf-8')

    mq = ''.join(f'<span>{esc(m)}</span>{mark(22, False, "mq-mark")}' for m in MARQUEE)
    prods = ''
    for i, p in enumerate(PRODUCTS):
        link = (f'<a class="pill" href="{p["link"][1]}" rel="noopener">{p["link"][0]} <span aria-hidden="true">→</span></a>' if p['link']
                else '<span class="soon">Muy pronto</span>')
        prods += f'''<section class="prod" style="--pbg:{p['bg']};--pfg:{p['fg']}" id="{p['name'][:-1]}">
 <div class="prod-in">
  <div class="prod-text"><p class="eyebrow">{i + 1:02} · {esc(p['area'])}</p>{big_word(p['name'])}
   <p class="prod-lead">{esc(p['lead'])}</p><p class="prod-body">{esc(p['body'])}</p>{link}</div>
  <div class="prod-art">{lines_on(800, 800, p['bg'], p['line'], i + 1)}</div>
 </div></section>'''
    stats = ''.join(f'<div class="stat"><b>{esc(n)}</b><span>{esc(d)}</span></div>' for n, d in STATS)
    res = ''
    for tag, title, body, link, seed in RESEARCH:
        a = f'<a href="{link[1]}" rel="noopener">{link[0]} →</a>' if link else ''
        res += f'<article class="res"><div class="res-art">{waves(600, 420, seed, thin=seed == 2, cls="waves")}</div><div><p class="eyebrow">{tag}</p><h3>{esc(title)}</h3><p>{esc(body)}</p>{a}</div></article>'
    prin = ''.join(f'<li><b>{i + 1:02}</b><div><h3>{esc(a)}</h3><p>{esc(b)}</p></div></li>' for i, (a, b) in enumerate(PRINCIPLES))

    html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Almost Normal Labs · Apps tranquilas y ciencia abierta</title>
<meta name="description" content="Estudio independiente en México. Hacemos apps pequeñas y serenas para el día a día y publicamos investigación abierta en IA, física y matemáticas.">
<meta name="theme-color" content="{RISO['bg']}" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="{NOCT['bg']}" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="Almost Normal Labs">
<meta property="og:description" content="Herramientas tranquilas para la vida diaria. Ciencia abierta para el mundo real.">
<meta property="og:image" content="img/og.png">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<style>
@font-face{{font-family:'Albert Sans';font-weight:100 900;font-display:swap;src:url(fonts/albert-sans-latin.woff2) format('woff2')}}
@font-face{{font-family:'Albert Sans';font-weight:100 900;font-display:swap;src:url(fonts/albert-sans-latin-ext.woff2) format('woff2');unicode-range:U+0100-02AF,U+1E00-1E9F,U+2080-208F}}
:root{{--bg:{RISO['bg']};--ink:{RISO['ink']};--p:{RISO['p']};--s:{RISO['s']};--a:{RISO['a']};--mix:{RISO['mix']};--line:color-mix(in srgb,var(--ink) 16%,transparent);--pad:clamp(16px,4vw,56px);color-scheme:light}}
:root[data-modo=nocturno]{{--bg:{NOCT['bg']};--ink:{NOCT['ink']};--p:{NOCT['p']};--s:{NOCT['s']};--a:{NOCT['a']};--mix:{NOCT['mix']};color-scheme:dark}}
*{{box-sizing:border-box}}
html{{background:var(--bg);scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--ink);font:18px/1.5 'Albert Sans',system-ui,sans-serif;-webkit-font-smoothing:antialiased;transition:background .5s,color .5s;overflow-x:hidden}}
a{{color:inherit;text-underline-offset:4px;text-decoration-thickness:2px}}
svg{{display:block}}
.eyebrow{{font-size:13px;letter-spacing:.18em;text-transform:uppercase;font-weight:800;margin:0 0 18px}}
/* barra */
.bar{{position:fixed;top:14px;left:var(--pad);right:var(--pad);z-index:30;display:flex;justify-content:space-between;align-items:center;pointer-events:none}}
.bar>*{{pointer-events:auto;background:var(--bg);border-radius:999px;box-shadow:0 4px 24px rgba(10,8,40,.14);transition:background .5s}}
.bar .home{{padding:10px 18px 10px 14px;display:flex}}
.logo{{height:26px;width:auto}}
.bar nav{{display:flex;align-items:center;gap:2px;padding:4px}}
.bar nav a{{text-decoration:none;font-weight:700;font-size:15px;padding:8px 14px;border-radius:999px}}
.bar nav a:hover{{background:var(--line)}}
.modo{{display:flex;gap:2px;margin-left:6px;padding:3px;border-radius:999px;background:var(--line)}}
.modo button{{font:inherit;font-size:13px;font-weight:750;border:0;background:none;color:var(--ink);padding:6px 12px;border-radius:999px;cursor:pointer}}
.modo button[aria-pressed=true]{{background:var(--ink);color:var(--bg)}}
/* hero */
.hero{{position:relative;min-height:100svh;display:flex;align-items:flex-end;padding:120px var(--pad) var(--pad);overflow:hidden}}
.hero>.waves{{position:absolute;inset:0;width:100%;height:100%}}
.hero-box{{position:relative;background:var(--bg);padding:clamp(22px,3.4vw,48px);max-width:min(880px,100%);transition:background .5s}}
h1{{margin:0;font-size:clamp(46px,7.6vw,124px);line-height:.92;letter-spacing:-.048em;font-weight:820}}
h1 em{{font-style:normal;color:var(--p)}}
.hero-box p{{margin:22px 0 0;font-size:clamp(18px,1.6vw,22px);max-width:40ch;font-weight:550}}
.hero .reg{{position:absolute;top:96px;right:var(--pad);width:34px;color:var(--bg)}}
.t2{{animation:registro 1.6s cubic-bezier(.4,0,.2,1) .2s both}}
@keyframes registro{{from{{transform:translate(-26px,-42px)}}to{{transform:none}}}}
/* marquesina */
.marquee{{background:var(--ink);color:var(--bg);overflow:hidden;padding:18px 0;transition:background .5s,color .5s}}
.mq{{display:flex;gap:28px;align-items:center;width:max-content;animation:mq 38s linear infinite;font-size:clamp(22px,2.4vw,34px);font-weight:780;letter-spacing:-.02em;white-space:nowrap}}
.mq-mark{{height:22px;width:auto}}
@keyframes mq{{to{{transform:translateX(-50%)}}}}
/* manifiesto */
.manifest{{padding:clamp(80px,13vw,200px) var(--pad);max-width:1400px}}
.manifest p{{margin:0;font-size:clamp(32px,4.6vw,72px);line-height:1.06;letter-spacing:-.035em;font-weight:760}}
.hl{{background:linear-gradient(transparent 12%,var(--s) 12%,var(--s) 88%,transparent 88%);padding:0 .08em;color:#17123F}}
.hl2{{background:linear-gradient(transparent 12%,var(--a) 12%,var(--a) 88%,transparent 88%);padding:0 .08em;color:#17123F}}
/* productos */
.prod{{background:var(--pbg);color:var(--pfg);transition:background .5s,color .5s}}
.prod-in{{display:grid;grid-template-columns:1.1fr 1fr;gap:clamp(24px,5vw,80px);align-items:center;padding:clamp(64px,9vw,140px) var(--pad);max-width:1500px;margin:auto}}
.bigword{{width:min(100%,640px);height:auto;margin:0 0 26px;fill:currentColor}}
.bigword g{{fill:currentColor}}
.prod-lead{{font-size:clamp(26px,2.8vw,40px);line-height:1.1;letter-spacing:-.025em;font-weight:760;margin:0 0 16px;max-width:20ch}}
.prod-body{{margin:0 0 30px;max-width:46ch;font-size:19px;opacity:.92}}
.pill{{display:inline-flex;gap:10px;background:var(--pfg);color:var(--pbg);text-decoration:none;font-weight:780;padding:15px 24px;border-radius:999px;transition:transform .2s}}
.pill:hover{{transform:translateY(-2px)}}
.soon{{display:inline-block;border:2px solid currentColor;border-radius:999px;padding:12px 22px;font-weight:750}}
.prod-art{{border-radius:22px;overflow:hidden;aspect-ratio:1}}.prod-art svg{{width:100%;height:100%}}
/* cifras */
.stats{{display:grid;grid-template-columns:repeat(4,1fr);border-top:2px solid var(--ink)}}
.stat{{padding:32px 24px 40px;border-right:1px solid var(--line)}}
.stat:first-child{{padding-left:0}}.stat:last-child{{border-right:0}}
.stat b{{display:block;font-size:clamp(44px,5.4vw,92px);line-height:.95;letter-spacing:-.05em;font-weight:820;margin-bottom:14px}}
.stat span{{display:block;font-size:16px;max-width:22ch;font-weight:550}}
/* investigación */
.sec{{padding:clamp(80px,10vw,160px) var(--pad) 0}}
.sec-head{{display:flex;justify-content:space-between;align-items:end;gap:24px;margin-bottom:clamp(36px,5vw,64px);flex-wrap:wrap}}
.sec-head h2{{margin:0;font-size:clamp(44px,7vw,112px);line-height:.92;letter-spacing:-.048em;font-weight:820}}
.sec-head p{{margin:0;max-width:34ch;font-weight:550}}
.res{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(24px,4vw,64px);padding:36px 0;border-top:1px solid var(--line);align-items:center}}
.res-art{{border-radius:18px;overflow:hidden;aspect-ratio:10/7}}.res-art svg{{width:100%;height:100%}}
.res h3{{font-size:clamp(30px,3.4vw,52px);letter-spacing:-.035em;line-height:1;margin:0 0 16px;font-weight:800}}
.res p{{margin:0 0 18px;max-width:52ch}}
.res a{{font-weight:750}}
/* regla */
.rule{{position:relative;margin-top:clamp(80px,10vw,160px);min-height:min(92svh,900px);display:grid;place-items:center;padding:var(--pad);overflow:hidden}}
.rule>.waves{{position:absolute;inset:0;width:100%;height:100%}}
.rule-box{{position:relative;background:var(--bg);padding:clamp(28px,5vw,72px);text-align:center;display:grid;justify-items:center;gap:26px;transition:background .5s}}
.rule-box .mark{{width:clamp(120px,16vw,220px);height:auto}}
.rule-box p{{margin:0;font-size:clamp(34px,5vw,80px);line-height:.98;letter-spacing:-.045em;font-weight:820}}
/* nosotros */
.about{{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,6vw,96px)}}
.about .big{{font-size:clamp(26px,2.8vw,42px);line-height:1.15;letter-spacing:-.025em;font-weight:700;margin:0 0 36px}}
.person{{display:flex;align-items:center;gap:16px}}
.person .av{{width:64px;height:64px;border-radius:50%;overflow:hidden;flex:none;background:var(--bg)}}
.person .av svg{{width:100%;height:100%}}
.person span{{display:block;opacity:.7;font-size:16px}}
.prin{{list-style:none;margin:0;padding:0}}
.prin li{{display:grid;grid-template-columns:64px 1fr;gap:12px;padding:22px 0;border-top:1px solid var(--line)}}
.prin li>b{{font-size:15px;font-weight:800;color:var(--p)}}
.prin h3{{margin:0 0 4px;font-size:24px;letter-spacing:-.02em}}
.prin p{{margin:0;opacity:.85}}
/* laboratorio */
.lab{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.lab a{{display:block;text-decoration:none;border:2px solid var(--ink);border-radius:20px;padding:32px;position:relative;transition:transform .2s,box-shadow .2s}}
.lab a:hover{{transform:translate(-4px,-4px);box-shadow:8px 8px 0 var(--s)}}
.lab h3{{font-size:clamp(28px,3vw,44px);letter-spacing:-.035em;margin:0 0 10px;line-height:1}}
.lab p{{margin:0;max-width:40ch}}
.lab .go{{position:absolute;top:28px;right:30px;font-size:26px;font-weight:800}}
/* pie */
footer{{margin-top:clamp(96px,12vw,180px);background:var(--ink);color:var(--bg);padding:clamp(56px,7vw,96px) var(--pad) 36px;transition:background .5s,color .5s}}
.foot-word{{width:100%;height:auto;margin-bottom:clamp(40px,6vw,80px)}}
.foot-row{{display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;font-weight:650;font-size:16px}}
.foot-row nav{{display:flex;gap:22px;flex-wrap:wrap}}
.cbar{{display:inline-flex}}.cbar i{{width:22px;height:22px;display:block}}
footer .reg{{width:26px;color:var(--bg)}}
.foot-meta{{display:flex;align-items:center;gap:16px}}
@media(max-width:900px){{
 .bar nav a.hide{{display:none}}
 .prod-in,.res,.about,.lab{{grid-template-columns:1fr}}
 .stats{{grid-template-columns:1fr 1fr}}.stat:nth-child(2){{border-right:0}}
 .hero .reg{{display:none}}
}}
@media(max-width:520px){{.bar .home{{padding:9px 12px}}.logo{{height:20px}}.modo button{{padding:6px 9px}}.stat b{{font-size:44px}}}}
@media(prefers-reduced-motion:reduce){{.t2,.mq{{animation:none}}html{{scroll-behavior:auto}}}}
</style>
</head>
<body>
<header class="bar">
 <a class="home" href="#" aria-label="Almost Normal Labs, inicio">{logo(40, True)}</a>
 <nav aria-label="Principal"><a class="hide" href="#productos">Productos</a><a class="hide" href="#investigacion">Investigación</a><a class="hide" href="#nosotros">Nosotros</a>
  <div class="modo" role="group" aria-label="Modo de color"><button type="button" data-m="riso" aria-pressed="true">Riso</button><button type="button" data-m="nocturno" aria-pressed="false">Nocturno</button></div></nav>
</header>

<main>
<section class="hero">
 {waves(1600, 1000, 0)}
 {REG}
 <div class="hero-box"><h1>Herramientas tranquilas. <em>Ciencia abierta.</em></h1>
 <p>Somos un estudio independiente en México. Hacemos apps pequeñas para el día a día y publicamos todo lo que investigamos.</p></div>
</section>

<div class="marquee" aria-hidden="true"><div class="mq">{mq}{mq}</div></div>

<section class="manifest"><p>Nos gusta lo <span class="hl">casi normal</span>: lo que parece común hasta que lo miras con cuidado y lo <span class="hl2">mides bien</span>.</p></section>

<div id="productos">{prods}</div>

<section class="sec" id="investigacion">
 <div class="sec-head"><h2>Investigación<br>abierta</h2><p>Código, modelos y datos publicados para que cualquiera pueda revisarlos, repetirlos o mejorarlos.</p></div>
 <div class="stats">{stats}</div>
 <div style="margin-top:clamp(40px,6vw,80px)">{res}</div>
</section>

<section class="rule" aria-label="La regla de la marca">
 {waves(1600, 1000, 3)}
 <div class="rule-box">{mark(140)}<p>Todo es regular<br>salvo una cosa.</p></div>
</section>

<section class="sec" id="nosotros">
 <div class="about">
  <div><p class="eyebrow">Nosotros</p>
   <p class="big">Almost Normal Labs es un estudio pequeño e independiente. Diseñamos, programamos e investigamos con calma y a la vista de todos.</p>
   <div class="person"><div class="av">{waves(200, 200, 1)}</div><div><b>Erick Sandoval Flores</b><span>Diseño, desarrollo e investigación</span></div></div></div>
  <ul class="prin">{prin}</ul>
 </div>
</section>

<section class="sec" id="laboratorio">
 <p class="eyebrow">Del laboratorio</p>
 <div class="lab">
  <a href="https://erickxsan.github.io/impostor-mexa/" rel="noopener"><span class="go">↗</span><p class="eyebrow">Juego</p><h3>El Impostor Mexa</h3><p>Un juego de fiesta para un solo celular, con palabras bien mexicanas.</p></a>
  <a href="https://github.com/lefttosolve2/open-math-agents" rel="noopener"><span class="go">↗</span><p class="eyebrow">Colaboración</p><h3>Problemas abiertos</h3><p>Pruebas formales enviadas a un registro colaborativo de problemas matemáticos abiertos.</p></a>
 </div>
</section>
</main>

<footer>
 {logo(100, False, 'foot-word', 'var(--bg)')}
 <div class="foot-row">
  <nav><a href="https://github.com/almost-normal-labs">GitHub</a><a href="https://usehibi.pages.dev/">hibi.</a><a href="https://github.com/almost-normal-labs/mori">mori.</a></nav>
  <div class="foot-meta">{colorbar_html()}{REG}<span>Estudio independiente · México · 2026</span></div>
 </div>
</footer>

<script>
(()=>{{const r=document.documentElement,bs=document.querySelectorAll('.modo button');
const set=m=>{{r.dataset.modo=m;bs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===m))}};
let m=null;try{{m=localStorage.getItem('anl-modo')}}catch(e){{}}
set(m||(matchMedia('(prefers-color-scheme: dark)').matches?'nocturno':'riso'));
bs.forEach(b=>b.onclick=()=>{{set(b.dataset.m);try{{localStorage.setItem('anl-modo',b.dataset.m)}}catch(e){{}}}});}})();
</script>
</body>
</html>'''
    (WEB / 'index.html').write_text(html, encoding='utf-8')
    (WEB / 'LEEME.md').write_text('# Sitio de Almost Normal Labs\n\nEstático, sin compilación. Sube esta carpeta tal cual a Cloudflare Pages, GitHub Pages o Netlify.\n\n'
        'Se genera con `py -3.14 identidad/generador/web.py`: edita los textos ahí (PRODUCTS, STATS, RESEARCH, PRINCIPLES), no en el HTML.\n', encoding='utf-8')
    # og.png
    from playwright.sync_api import sync_playwright
    import base64
    css = ''.join("@font-face{font-family:'Albert Sans';font-weight:100 900;src:url(data:font/woff2;base64," + base64.b64encode((FONTS / f).read_bytes()).decode() + ")}" for f in ['albert-sans-latin.woff2'])
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page()
        pg.set_content('<style>' + css + 'body{margin:0}svg{display:block;width:1200px;height:auto}</style>' + og)
        pg.evaluate('document.fonts.ready'); pg.locator('svg').first.screenshot(path=str(WEB / 'img' / 'og.png')); b.close()
    print('ok', (WEB / 'index.html').stat().st_size // 1024, 'KB')

if __name__ == '__main__':
    build()
