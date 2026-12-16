"""Ver-kit.html: galería visual del kit (usa los PNG y SVG ya exportados, rutas relativas)."""
from pathlib import Path
from urllib.parse import quote

def build_showcase(OUT: Path, R: dict, N: dict):
    u = lambda p: quote(p)          # rutas con acentos
    def img(p, alt, cls='', lb=True):
        a = f' data-lb' if lb else ''
        return f'<img src="{u(p)}" alt="{alt}" loading="lazy" class="{cls}"{a}>'
    def fig(p, cap, cls=''):
        return f'<figure class="{cls}">{img(p, cap)}<figcaption>{cap}</figcaption></figure>'

    sw = lambda c: ''.join(
        f'<div class="sw" style="background:{h};color:{fg}"><b>{n}</b><span>{h}</span></div>'
        for h, n, fg in [(c['bg'], c['names'][0], c['ink']), (c['ink'], c['names'][1], c['bg']), (c['p'], c['names'][2], '#fff'),
                         (c['s'], c['names'][3], '#17123F'), (c['mix'], 'Cruce', '#fff' if not c['dark'] else '#17123F'), (c['a'], c['names'][4], '#17123F')])

    pats = ''.join(fig(f'03-Graficos/patrones/{v}-{m}.png', f'{v.capitalize()} · {m.capitalize()}')
                   for v in ['campo', 'linea', 'signo', 'negativo', 'grabado'] for m in ['riso', 'nocturno'])
    icons = ''.join(f'<div class="ic"><img src="{u(f"03-Graficos/iconos/{m}/{n}.svg")}" alt="{n}"><span>{n}</span></div>'
                    for m in ['riso'] for n in ['Educación', 'Finanzas', 'Bioacústica', 'Atmósfera', 'IA', 'Matemáticas'])
    gal = [('04-Plantillas/carteles/Cartel-Bioacústica.png', 'Cartel · Bioacústica'),
           ('04-Plantillas/papeleria/Tarjeta-frente-riso.png', 'Tarjeta · frente Riso'),
           ('04-Plantillas/papeleria/Tarjeta-frente-nocturno.png', 'Tarjeta · frente Nocturno'),
           ('04-Plantillas/papeleria/Tarjeta-reverso.png', 'Tarjeta · reverso'),
           ('04-Plantillas/redes/Historia.png', 'Historia'),
           ('05-Objetos/Playera-nocturno.png', 'Playera Nocturno'),
           ('04-Plantillas/redes/Publicacion-riso.png', 'Publicación Riso'),
           ('04-Plantillas/carteles/Cartel-Atmósfera.png', 'Cartel · Atmósfera'),
           ('05-Objetos/Hoja-stickers.png', 'Stickers'),
           ('04-Plantillas/papeleria/Gafete.png', 'Gafete'),
           ('04-Plantillas/redes/Publicacion-nocturno.png', 'Publicación Nocturno'),
           ('05-Objetos/Bolsa.png', 'Bolsa de manta'),
           ('04-Plantillas/informe/Portada.png', 'Informe · portada'),
           ('04-Plantillas/carteles/Cartel-Matemáticas.png', 'Cartel · Matemáticas'),
           ('05-Objetos/Taza.png', 'Taza'),
           ('04-Plantillas/informe/Interior.png', 'Informe · interior'),
           ('05-Objetos/Playera-riso.png', 'Playera Riso'),
           ('04-Plantillas/papeleria/Membrete-carta.png', 'Carta'),
           ('05-Objetos/Gorra.png', 'Gorra'),
           ('04-Plantillas/papeleria/Sobre-DL.png', 'Sobre DL'),
           ('04-Plantillas/pantalla/Fondo-movil-riso.png', 'Fondo de celular · Riso'),
           ('04-Plantillas/pantalla/Fondo-movil-nocturno.png', 'Fondo de celular · Nocturno'),
           ('04-Plantillas/papeleria/Firma-correo.png', 'Firma de correo')]
    masonry = ''.join(fig(p, c) for p, c in gal)
    slides = ''.join(fig(f'04-Plantillas/presentacion/{n}.png', n[3:].replace('-', ' ')) for n in ['01-Portada', '02-Seccion', '03-Contenido', '04-Cifra', '05-Cierre'])
    carr = ''.join(img(f'04-Plantillas/redes/Carrusel-{i}.png', f'Carrusel {i}') for i in (1, 2, 3))
    apps = ''.join(img(f'06-Digital/icono-{m}-512.png', f'Ícono {m}', 'app') for m in ['riso', 'nocturno'])
    av = ''.join(img(f'06-Digital/avatar-redondo-{m}.png', f'Avatar {m}', 'av') for m in ['riso', 'nocturno'])

    html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Almost Normal Labs · Kit</title>
<link rel="icon" href="06-Digital/favicon.svg" type="image/svg+xml">
<style>
@font-face{{font-family:'Albert Sans';font-weight:100 900;src:url(07-Fuentes/albert-sans-latin.woff2) format('woff2')}}
@font-face{{font-family:'Albert Sans';font-weight:100 900;src:url(07-Fuentes/albert-sans-latin-ext.woff2) format('woff2');unicode-range:U+0100-02AF,U+1E00-1E9F}}
:root{{--bg:{R['bg']};--ink:{R['ink']};--p:{R['p']};--s:{R['s']};--a:{R['a']};--card:#fff;--line:color-mix(in srgb,var(--ink) 14%,transparent)}}
:root[data-modo=nocturno]{{--bg:{N['bg']};--ink:{N['ink']};--p:{N['p']};--s:{N['s']};--a:{N['a']};--card:#1D1B4B}}
*{{box-sizing:border-box}}
html{{background:var(--bg);transition:background .4s}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.45 'Albert Sans',system-ui,sans-serif;transition:background .4s,color .4s}}
img{{display:block;max-width:100%;height:auto}}
[data-lb]{{cursor:zoom-in}}
.bar{{position:fixed;top:16px;right:16px;z-index:20;display:flex;gap:4px;background:var(--bg);padding:4px;border-radius:999px;box-shadow:0 2px 18px rgba(0,0,0,.18)}}
.bar button{{font:inherit;font-weight:700;font-size:14px;border:0;border-radius:999px;padding:8px 16px;cursor:pointer;background:none;color:var(--ink)}}
.bar button[aria-pressed=true]{{background:var(--ink);color:var(--bg)}}
.hero{{position:relative;height:100vh;min-height:560px;overflow:hidden}}
.hero>img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.only-n{{display:none}}:root[data-modo=nocturno] .only-n{{display:block}}:root[data-modo=nocturno] .only-r{{display:none}}
.hero .box{{position:absolute;left:clamp(16px,5vw,64px);bottom:clamp(16px,6vw,72px);background:var(--bg);padding:clamp(20px,3vw,40px);max-width:min(720px,calc(100% - 32px))}}
.hero .box img{{width:min(560px,100%)}}
.hero .box p{{margin:18px 0 0;font-weight:600;opacity:.8}}
main{{padding:0 clamp(16px,4vw,56px)}}
section{{padding:clamp(56px,9vw,120px) 0 0}}
.label{{font-size:12px;letter-spacing:.18em;text-transform:uppercase;font-weight:800;margin:0 0 20px;display:flex;justify-content:space-between;gap:12px}}
.label span{{opacity:.6;letter-spacing:.04em;text-transform:none;font-weight:600}}
.big{{font-size:clamp(44px,9vw,140px);line-height:.92;letter-spacing:-.045em;font-weight:800;margin:0}}
.big em{{font-style:normal;color:var(--p)}}
.duo{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}
.tile{{border-radius:18px;overflow:hidden;display:grid;place-items:center;padding:clamp(24px,5vw,72px);min-height:340px;position:relative}}
.tile small{{position:absolute;left:18px;bottom:14px;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase}}
.tile img{{max-height:260px;width:auto}}
.bento{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}}
.bento .tile{{min-height:220px}}
.bento .w2{{grid-column:span 2}}
.bento .tile img{{max-height:150px}}
.sws{{display:grid;grid-template-columns:repeat(6,1fr);border-radius:18px;overflow:hidden}}
.sw{{min-height:220px;padding:18px;display:flex;flex-direction:column;justify-content:space-between}}
.sw b{{font-size:15px}}.sw span{{font-size:clamp(14px,1.6vw,22px);font-weight:750}}
.grid2{{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}}
.grid2 figure img,.masonry figure img,.slides figure img,.carr img,.wide img{{border-radius:14px;box-shadow:0 0 0 1px var(--line),0 6px 24px rgba(20,18,58,.08)}}
.row img{{box-shadow:0 0 0 1px var(--line)}}
figure{{margin:0}}
figcaption{{font-size:13px;font-weight:650;margin:8px 2px 0;opacity:.75}}
.type{{display:grid;grid-template-columns:1.2fr 1fr;gap:28px;align-items:end}}
.type .aa{{font-size:clamp(120px,22vw,320px);line-height:.8;font-weight:800;letter-spacing:-.06em}}
.weights{{display:flex;gap:18px;flex-wrap:wrap;font-size:clamp(28px,4vw,56px)}}
.ics{{display:grid;grid-template-columns:repeat(6,1fr);gap:14px}}
.ic{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px 10px;display:flex;flex-direction:column;align-items:center;gap:10px;font-size:13px;font-weight:650}}
.ic img{{width:56px;height:56px}}
:root[data-modo=nocturno] .ic img{{filter:brightness(1.5)}}
.masonry{{columns:4 260px;column-gap:14px}}
.masonry figure{{break-inside:avoid;margin:0 0 18px}}
.slides{{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}}
.slides figure:first-child{{grid-column:span 2}}
.row{{display:flex;gap:14px;align-items:center;flex-wrap:wrap}}
.row img.app{{width:140px;border-radius:32px}}.row img.av{{width:120px}}
.carr{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}.carr img{{border-radius:10px}}
.wide img{{border-radius:14px}}
.foot{{padding:clamp(72px,10vw,140px) 0 64px;display:grid;gap:24px}}
.lb{{position:fixed;inset:0;background:rgba(10,8,30,.86);display:none;place-items:center;z-index:50;padding:24px;cursor:zoom-out}}
.lb.on{{display:grid}}.lb img{{max-height:92vh;max-width:92vw;border-radius:10px}}
@media(max-width:820px){{.duo,.grid2,.type,.slides{{grid-template-columns:1fr}}.slides figure:first-child{{grid-column:auto}}
.bento{{grid-template-columns:1fr 1fr}}.sws{{grid-template-columns:repeat(3,1fr)}}.ics{{grid-template-columns:repeat(3,1fr)}}}}
</style>
</head>
<body>
<div class="bar" role="group" aria-label="Modo"><button data-m="riso" aria-pressed="true">Riso</button><button data-m="nocturno" aria-pressed="false">Nocturno</button></div>

<header class="hero">
 <img class="only-r" src="03-Graficos/patrones/campo-riso.png" alt="">
 <img class="only-n" src="03-Graficos/patrones/campo-nocturno.png" alt="">
 <div class="box"><img class="only-r" src="01-Marca/animado/firma-animada-riso.svg" alt="almost normal labs"><img class="only-n" src="01-Marca/animado/firma-animada-nocturno.svg" alt="almost normal labs">
 <p>Kit de identidad · Doble tinta · Riso y Nocturno</p></div>
</header>

<main>
<section><p class="big">Dos tintas.<br>Un cruce.<br><em>Casi</em> normal.</p></section>

<section><p class="label">El signo <span>la segunda tinta se sale de registro</span></p>
<div class="duo">
 <div class="tile" style="background:{R['bg']};border:1px solid var(--line)"><img src="01-Marca/animado/carga-riso.svg" alt="Símbolo animado Riso" style="width:min(380px,80%);max-height:none"><small style="color:{R['ink']}">Riso · día</small></div>
 <div class="tile" style="background:{N['bg']}"><img src="01-Marca/animado/carga-nocturno.svg" alt="Símbolo animado Nocturno" style="width:min(380px,80%);max-height:none"><small style="color:{N['ink']}">Nocturno · noche</small></div>
</div></section>

<section><p class="label">Firmas <span>horizontal, vertical y una tinta</span></p>
<div class="bento">
 <div class="tile w2" style="background:{R['bg']};border:1px solid var(--line)">{img('01-Marca/firma-riso.png', 'Firma Riso')}</div>
 <div class="tile w2" style="background:{N['bg']}">{img('01-Marca/firma-nocturno.png', 'Firma Nocturno')}</div>
 <div class="tile" style="background:{R['p']}">{img('01-Marca/una-tinta/simbolo-blanco.png', 'Símbolo blanco')}</div>
 <div class="tile" style="background:{R['s']}">{img('01-Marca/una-tinta/simbolo-tinta.png', 'Símbolo tinta')}</div>
 <div class="tile w2" style="background:{R['a']}">{img('01-Marca/una-tinta/firma-tinta.png', 'Firma tinta')}</div>
 <div class="tile w2" style="background:#fff;border:1px solid var(--line)">{img('01-Marca/firma-vertical-riso.png', 'Firma vertical')}</div>
 <div class="tile w2" style="background:{R['ink']}">{img('01-Marca/una-tinta/firma-blanco.png', 'Firma blanca')}</div>
</div></section>

<section><p class="label">Color <span>Riso</span></p><div class="sws">{sw(R)}</div>
<p class="label" style="margin-top:14px"><span>Nocturno</span></p><div class="sws">{sw(N)}</div></section>

<section><p class="label">Patrones <span>todo regular salvo una cosa</span></p><div class="grid2">{pats}</div></section>

<section><p class="label">Letra <span>Albert Sans</span></p>
<div class="type"><div class="aa">Aa</div><div><div class="weights"><span style="font-weight:800">Aa</span><span style="font-weight:700">Aa</span><span style="font-weight:600">Aa</span><span style="font-weight:500">Aa</span><span style="font-weight:400">Aa</span></div>
<p style="font-size:clamp(22px,3vw,34px);font-weight:700;letter-spacing:-.02em;margin:22px 0 0">Escuchar el planeta, medir el aire, demostrar lo que parecía obvio.</p></div></div></section>

<section><p class="label">Íconos</p><div class="ics">{icons}</div></section>

<section><p class="label">Presentación</p><div class="slides">{slides}</div></section>

<section><p class="label">Piezas <span>toca cualquiera para verla grande</span></p><div class="masonry">{masonry}</div></section>

<section><p class="label">Redes</p>
<div class="grid2">
 <div class="carr">{carr}</div>
 <figure class="wide">{img('04-Plantillas/redes/Cabecera-X.png', 'Cabecera X')}<figcaption>Cabecera</figcaption></figure>
</div>
<div class="grid2" style="margin-top:14px"><figure class="wide">{img('04-Plantillas/redes/Cabecera-LinkedIn.png', 'LinkedIn')}<figcaption>LinkedIn</figcaption></figure>
<figure class="wide">{img('04-Plantillas/pantalla/Imagen-OG.png', 'Imagen para compartir')}<figcaption>Imagen para compartir enlaces</figcaption></figure></div></section>

<section><p class="label">Pantalla</p>
<div class="grid2">{fig('04-Plantillas/pantalla/Fondo-escritorio-riso.png', 'Fondo de escritorio · Riso')}{fig('04-Plantillas/pantalla/Fondo-escritorio-nocturno.png', 'Fondo de escritorio · Nocturno')}
{fig('04-Plantillas/pantalla/Inicio-web.png', 'Pantalla de inicio')}{fig('04-Plantillas/pantalla/Fondo-videollamada.png', 'Fondo para videollamada')}</div>
<div class="row" style="margin-top:22px">{apps}{av}</div></section>

<section><p class="label">Productos</p><div class="grid2">{fig('04-Plantillas/productos/Submarcas-riso.png', 'Submarcas · Riso')}{fig('04-Plantillas/productos/Submarcas-nocturno.png', 'Submarcas · Nocturno')}</div></section>

<section><p class="label">GitHub</p>
<div class="grid2"><figure class="wide"><img src="06-Digital/github/banner-riso.svg" alt="Banner Riso" data-lb><figcaption>Banner animado · tema claro</figcaption></figure>
<figure class="wide"><img src="06-Digital/github/banner-nocturno.svg" alt="Banner Nocturno" data-lb><figcaption>Banner animado · tema oscuro</figcaption></figure>
{fig('06-Digital/github/vista-previa-mori.png', 'Vista previa · mori')}{fig('06-Digital/github/vista-previa-hibi.png', 'Vista previa · hibi')}</div></section>

<div class="foot"><p class="big" style="font-size:clamp(36px,6vw,88px)">Todo es regular<br>salvo una cosa.</p>
<img class="only-r" src="01-Marca/firma-riso.png" alt="almost normal labs" style="width:min(420px,100%)"><img class="only-n" src="01-Marca/firma-nocturno.png" alt="almost normal labs" style="width:min(420px,100%)"></div>
</main>
<div class="lb" id="lb"><img alt=""></div>
<script>
const r=document.documentElement,bs=document.querySelectorAll('.bar button');
function modo(m){{r.dataset.modo=m;bs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===m));try{{localStorage.setItem('anl-modo',m)}}catch(e){{}}}}
bs.forEach(b=>b.onclick=()=>modo(b.dataset.m));
try{{const v=localStorage.getItem('anl-modo');if(v)modo(v)}}catch(e){{}}
const lb=document.getElementById('lb'),li=lb.querySelector('img');
document.addEventListener('click',e=>{{const t=e.target;if(t.matches('[data-lb]')){{li.src=t.src;lb.classList.add('on')}}else if(lb.contains(t))lb.classList.remove('on')}});
addEventListener('keydown',e=>{{if(e.key==='Escape')lb.classList.remove('on')}});
</script>
</body>
</html>'''
    (OUT / 'Ver-kit.html').write_text(html, encoding='utf-8')
