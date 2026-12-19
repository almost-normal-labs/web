"""Versiones A y B hechas con la guía de diseño → web/diseno/  (py -3.14 identidad/generador/web_diseno.py)

a-imprenta.html    A con la guía, con su estructura original
b-frecuencia.html  B con la guía, con su estructura original (siempre Nocturno)
a-estructura.html  A con el orden de la propuesta «Frecuencias» de la otra sesión
b-estructura.html  B con ese mismo orden (siempre Nocturno)

Reglas de la guía que se aplican: el color sigue al sistema (o data-theme) en vez de un interruptor, títulos de 32 a 52 px
en un solo color, todo el texto visible al cargar (nada espera al scroll), sin numeraciones ni etiquetas en versalitas,
nada con mezcla se anima, botón para pausar el movimiento, objetivos de 44 px y contenido hasta 1240 px.
"""
from kit3 import label
from kit2 import esc
from web import WEB, V, logo, mark
from web_versiones import symbol_live, DEFS

OUT = WEB / 'diseno'

# ------------------------------------------------------------------ contenido (solo datos públicos y verificados)
APPS = [
    dict(k='hibi', name='hibi.', area='Educación', lead='La gestión de tus clases, sin ruido.',
         body='Alumnos, asistencia, calificaciones y pagos en un solo lugar, para quienes dan clases por su cuenta.',
         link=('Probar hibi', 'https://usehibi.pages.dev/'), bg='#2F4BFF', fg='#FFFFFF', ac='var(--s)'),
    dict(k='zen', name='zen.', area='Finanzas personales', lead='Tus finanzas, en calma.',
         body='Una app para llevar tus finanzas personales con calma. Todavía no sale.',
         link=None, bg='var(--s)', fg='#17123F', ac='#FFFFFF'),
    dict(k='mori', name='mori.', area='Naturaleza y bioacústica', lead='Escucha, identifica, documenta.',
         body='Reconoce 11 377 especies por su canto. Sin conexión con mori. v1 Pocket (182 MB, listo para Android, iOS y Python). Código abierto con licencia Apache-2.0.',
         link=('Ver el código', 'https://github.com/almost-normal-labs/mori'), bg='var(--ink)', fg='var(--bg)', ac='var(--p)'),
    dict(k='tomo', name='tomo.', area='Accesibilidad e IA local', lead='Tu teléfono, sin manos ni nube.',
         body='Agente Android por voz, 100 % sin conexión, con aceleración en NPU Qualcomm Hexagon (~807 ms por toque, 91 ms voz local). Sin root ni Shizuku, en un APK de 43 MB.',
         link=('Ver el código', 'https://github.com/almost-normal-labs/tomo'), bg='var(--p)', fg='#FFFFFF', ac='var(--a)'),
]
RES = [
    ('Bioacústica', 'mori. v1', 'Dos modelos base abiertos, Perch 2.0 y BirdNET+ V3.0, unidos por una red aprendida de 2 MB. Evaluado en cinco continentes: supera a Perch 2.0, BirdNET+ V3.0, BirdMAE y ConvNeXT. Sin conexión: mori. v1 Pocket (182 MB INT8) retiene 96 % del AP y casi duplica el F1 de Perch.', ('Código y artículo', 'https://github.com/almost-normal-labs/mori')),
    ('Calidad del aire', 'DK-PINN · PM₂.₅', 'Física óptica para sensores de bajo costo: una deconvolución de dispersión de Mie que separa partículas submicrónicas que estos sensores suelen confundir.', None),
    ('Matemáticas', 'Supercongruencias de Bala', 'Demostraciones verificadas por máquina en Lean 4 de congruencias conjeturadas por Peter Bala, incluido un contraejemplo a una afirmación publicada.', ('Repositorio', 'https://github.com/erickxsan/bala-supercongruences')),
]
FIGS = [('11 377', 'especies que mori reconoce por su canto'), ('5 de 5', 'sitios nunca vistos, en cinco continentes, donde mori. v1 supera a sus modelos base'),
        ('35–182 MB', 'lo que pesa mori. v1 Pocket sin conexión, según la región'), ('3', 'teoremas del artículo de Bala, verificados en Lean 4')]
PRIN = [('Calma antes que ruido', 'Apps que te ayudan a terminar y salir. Sin notificaciones de más.'),
        ('Abierto por defecto', 'Código, modelos y datos con licencias abiertas siempre que se pueda.'),
        ('Medido, no supuesto', 'Publicamos cifras y métodos, también lo que no funcionó.'),
        ('Hecho en México', 'Pensado para funcionar aquí: sin conexión, en teléfonos modestos y en español.')]
LAB = [('El Impostor Mexa', 'Un juego de fiesta para un solo celular, con palabras bien mexicanas.', 'https://erickxsan.github.io/impostor-mexa/'),
       ('Problemas abiertos', 'Pruebas formales enviadas a un registro colaborativo de problemas matemáticos abiertos.', 'https://github.com/lefttosolve2/open-math-agents')]
ABOUT = 'Almost Normal Labs es un estudio pequeño e independiente en México. Diseñamos, programamos e investigamos con calma y a la vista de todos.'
TAGLINE = 'Apps tranquilas para la vida diaria e investigación abierta en IA, física y matemáticas.'

def wordmark(text, accent=None, cls='wm'):
    """Nombre del producto en curvas; con acento, una segunda tinta fuera de registro detrás."""
    g, w = label(text, 0, 80, 100, 860, -.05, 'currentColor')
    back = f'<g transform="translate(5 7)" style="color:{accent}">{label(text, 0, 80, 100, 860, -.05, "currentColor")[0]}</g>' if accent else ''
    return f'<svg class="{cls}" viewBox="0 -4 {w + 10:.0f} 110" role="img" aria-label="{esc(text)}">{back}{g}</svg>'

def link(l, cls='btn'):
    return f'<a class="{cls}" href="{l[1]}" rel="noopener">{l[0]} <span aria-hidden="true">→</span></a>' if l else '<span class="soon">Todavía no sale</span>'

# ------------------------------------------------------------------ estilos comunes
CSS = '''
@font-face{font-family:'Albert Sans';font-weight:100 900;font-display:swap;src:url(../fonts/albert-sans-latin.woff2) format('woff2')}
@font-face{font-family:'Albert Sans';font-weight:100 900;font-display:swap;src:url(../fonts/albert-sans-latin-ext.woff2) format('woff2');unicode-range:U+0100-02AF,U+1E00-1E9F,U+2080-208F}
:root{color-scheme:light dark;--bg:light-dark(#F5F1E8,#14123A);--ink:light-dark(#17123F,#F3F0FF);--p:light-dark(#2F4BFF,#5468FF);--s:light-dark(#FF5AA8,#FF5C93);--a:light-dark(#FFD23F,#F5E65B);--mix:light-dark(#2F1BA8,#FF9EFF);--soft:light-dark(#ECE6D8,#1E1B4D);--line:color-mix(in srgb,var(--ink) 18%,transparent);--blend:multiply}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--blend:screen}}:root[data-theme=dark]{--blend:screen}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:76px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 'Albert Sans',system-ui,-apple-system,'Segoe UI',sans-serif;overflow-x:clip;-webkit-font-smoothing:antialiased}
h1,h2,h3,p,ul,figure{margin:0}ul{padding:0;list-style:none}
h1,h2{font-weight:820;letter-spacing:-.035em;line-height:1.05}
h1{font-size:clamp(36px,5.2vw,52px)}h2{font-size:clamp(32px,4.4vw,52px)}
h3{font-size:clamp(22px,2vw,26px);letter-spacing:-.02em;line-height:1.15}
a{color:inherit;text-underline-offset:4px;text-decoration-thickness:2px}
a:focus-visible,button:focus-visible{outline:3px solid var(--a);outline-offset:3px}
svg{display:block}
.band{padding-block:clamp(56px,8vw,112px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1240px;margin-inline:auto}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 22px;border-radius:999px;font-weight:760;text-decoration:none;background:var(--ink);color:var(--bg);transition:transform .2s}
.btn:hover{transform:translateY(-2px)}
.btn.alt{background:none;color:inherit;box-shadow:inset 0 0 0 2px currentColor}
.soon{display:inline-flex;align-items:center;min-height:44px;padding:0 20px;border-radius:999px;box-shadow:inset 0 0 0 2px currentColor;font-weight:720}
.acts{display:flex;gap:12px;flex-wrap:wrap}
.note{font-size:14px;opacity:.78}
.pk{transform:translate(calc(var(--ox,7) * 1px),calc(var(--oy,18) * 1px))}
.top{position:sticky;top:0;z-index:40;background:var(--bg);border-bottom:1px solid var(--line);display:flex;align-items:center;gap:12px;flex-wrap:wrap;padding:8px max(5vw,16px)}
.top .home{display:flex;align-items:center;min-height:44px}
.top .logo{height:28px;width:auto}
.top nav{display:flex;gap:2px;margin-left:auto;overflow-x:auto}
.top nav a{flex:none;display:flex;align-items:center;min-height:44px;padding:0 14px;border-radius:999px;font-weight:700;font-size:16px;text-decoration:none}
.top nav a:hover{background:var(--line)}
#pausa{font:inherit;font-weight:700;font-size:15px;min-height:44px;padding:0 16px;border-radius:999px;border:0;background:var(--line);color:inherit;cursor:pointer}
.quieto *{animation-play-state:paused!important}
.figs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:2px solid var(--ink)}
.fig{padding:26px 20px 30px;border-right:1px solid var(--line)}
.fig:first-child{padding-left:0}.fig:last-child{border-right:0}
.fig b{display:block;font-size:clamp(34px,3.9vw,56px);line-height:1;letter-spacing:-.045em;font-weight:840;margin-bottom:10px}
.fig span{display:block;font-size:16px;max-width:24ch}
.foot{background:var(--ink);color:var(--bg)}
.foot .big{width:100%;height:auto;margin-bottom:clamp(36px,5vw,64px)}
.frow{display:flex;justify-content:space-between;align-items:center;gap:16px 24px;flex-wrap:wrap;font-weight:650;font-size:16px}
.frow nav{display:flex;gap:4px 18px;flex-wrap:wrap}.frow nav a{display:inline-flex;align-items:center;min-height:44px}
.cbar{display:inline-flex}.cbar i{width:20px;height:20px;display:block}
@media(max-width:900px){.figs{grid-template-columns:repeat(2,minmax(0,1fr))}.fig:nth-child(2){border-right:0}.fig:nth-child(3){padding-left:0}}
@media(max-width:760px){.top nav{order:3;width:100%;margin:0}#pausa{margin-left:auto}}
@media(max-width:420px){.figs{grid-template-columns:minmax(0,1fr)}.fig{padding-left:0;border-right:0;border-bottom:1px solid var(--line)}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
'''
NIGHT = ':root,:root[data-theme]{color-scheme:dark;--blend:screen}\n'

def head(title, search, css, night=False):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="claude:search" content="{esc(search)}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Estudio independiente en México. {TAGLINE}">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<style>{CSS}{NIGHT if night else ''}{css}</style>
</head>
<body>
{DEFS}
<header class="top"><a class="home" href="#inicio" aria-label="Almost Normal Labs, inicio">{logo(40, True)}</a>
<nav aria-label="Principal"><a href="#aplicaciones">Aplicaciones</a><a href="#investigacion">Investigación</a><a href="#estudio">Estudio</a><a href="https://github.com/almost-normal-labs" rel="noopener">GitHub ↗</a></nav>
<button id="pausa" type="button" aria-pressed="false">Pausar movimiento</button></header>
<main id="inicio">'''

def foot(extra=''):
    return f'''</main>
<footer class="band foot">{extra}<div class="wrap">{logo(100, True, 'big', 'var(--bg)')}
<div class="frow"><nav aria-label="Enlaces"><a href="https://github.com/almost-normal-labs">GitHub</a><a href="https://usehibi.pages.dev/">hibi.</a><a href="https://github.com/almost-normal-labs/mori">mori.</a><a href="https://github.com/almost-normal-labs/tomo">tomo.</a><a href="#inicio">Volver arriba ↑</a><a href="index.html">Otras versiones</a></nav>
<span style="display:flex;align-items:center;gap:14px"><span class="cbar" aria-hidden="true"><i style="background:var(--p)"></i><i style="background:var(--mix)"></i><i style="background:var(--s)"></i><i style="background:var(--a)"></i></span>Estudio independiente · México · 2026</span></div></div></footer>'''

def figs():
    return '<div class="figs">' + ''.join(f'<div class="fig"><b>{esc(n).replace(" ", "\u00a0")}</b><span>{esc(d)}</span></div>' for n, d in FIGS) + '</div>'

def prin_li(icon):
    return ''.join(f'<li>{icon(i)}<div><h3>{esc(a)}</h3><p>{esc(b)}</p></div></li>' for i, (a, b) in enumerate(PRIN))

# ------------------------------------------------------------------ JS común: va al final, en un bloque
CORE = r'''
const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches,TAU=Math.PI*2;
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),lerp=(a,b,t)=>a+(b-a)*t,ease=t=>t<.5?2*t*t:1-((-2*t+2)**2)/2;
const probe=document.createElement('i');probe.hidden=true;document.body.append(probe);
const C={};
const pal=()=>{for(const h of ['bg','ink','p','s','a','mix']){probe.style.color=`var(--${h})`;C[h]=getComputedStyle(probe).color}
 const m=C.bg.match(/[\d.]+/g).map(Number);C.dark=m[0]+m[1]+m[2]<300;C.op=C.dark?'screen':'multiply'};
pal();
const redraw=[];
const onTheme=()=>{pal();redraw.forEach(f=>f())};
matchMedia('(prefers-color-scheme: dark)').addEventListener('change',onTheme);
const themeWatch=new MutationObserver(onTheme);themeWatch.observe(R,{attributes:true,attributeFilter:['data-theme']});
let paused=RM;
const LOOP=new Set();let last=performance.now();
const tickAll=n=>{const dt=Math.min(.05,(n-last)/1000);last=n;if(!paused)LOOP.forEach(a=>a.vis&&a.tick(dt));requestAnimationFrame(tickAll)};
requestAnimationFrame(tickAll);
const seen=new IntersectionObserver(es=>es.forEach(e=>{if(e.target._a)e.target._a.vis=e.isIntersecting}),{rootMargin:'100px'});
const animate=(el,tick)=>{const a={vis:false,tick};el._a=a;seen.observe(el);LOOP.add(a);return a};
const pb=document.getElementById('pausa');
const syncPause=()=>{pb.setAttribute('aria-pressed',String(paused));pb.textContent=paused?'Reanudar movimiento':'Pausar movimiento';R.classList.toggle('quieto',paused)};
syncPause();pb.addEventListener('click',()=>{paused=!paused;syncPause()});
const cv=c=>{const x=c.getContext('2d');const fit=()=>{const d=Math.min(2,devicePixelRatio||1),b=c.getBoundingClientRect();
 c.width=Math.max(1,Math.round(b.width*d));c.height=Math.max(1,Math.round(b.height*d));x.setTransform(d,0,0,d,0,0);c.W=b.width;c.H=b.height;if(c.draw)c.draw()};
 const sizer=new ResizeObserver(fit);sizer.observe(c);fit();return x};
'''

# Motor de ondas en SVG (geometría del kit). intro: la segunda tinta entra fuera de registro y se acomoda.
WAVES = r'''
function W(svg,o){
 o=Object.assign({w:1600,h:1000,th:.6,amp:.55,seed:0,speed:.22,acc:4,step:16,bump:0,r:240,cols:{},intro:0},o);
 const c=Object.assign({bg:'var(--bg)',p:'var(--p)',s:'var(--s)',mix:'var(--mix)',a:'var(--a)'},o.cols);
 const g=o.gap||Math.max(o.h/6.2,60),th=g*o.th,amp=g*o.amp,wl=o.wl||Math.max(o.w*.62,420);
 svg.setAttribute('viewBox',`0 0 ${o.w} ${o.h}`);svg.setAttribute('preserveAspectRatio','xMidYMid slice');
 const id='k'+Math.random().toString(36).slice(2,8);
 svg.innerHTML=`<rect width="${o.w}" height="${o.h}" fill="${c.bg}"/><g fill="${c.p}"></g><g class="tw" fill="${c.s}"></g><defs><clipPath id="${id}"></clipPath></defs><g clip-path="url(#${id})"><g class="tw" fill="${c.mix}"></g></g><g class="tw ta" fill="${c.a}"></g>`;
 const gs=svg.querySelectorAll('g'),L1=gs[0],L2=gs[1],L3=gs[3],L4=gs[4],CL=svg.querySelector('clipPath');
 const mk=p=>{const e=document.createElementNS('http://www.w3.org/2000/svg','path');p.append(e);return e};
 const rows=[];for(let k=-2,i=0;k*g<o.h+g;k++,i++)rows.push({b:k*g,blue:[mk(L1),mk(CL)],pink:i===o.acc?[mk(L4)]:[mk(L2),mk(L3)]});
 const st={t:o.seed*.7,mx:-9e3,my:-9e3,tx:-9e3,ty:-9e3,bk:0,tb:0,ip:(o.intro&&!RM)?0:1};
 const tw=[...svg.querySelectorAll('.tw')],ta=svg.querySelector('.ta');
 const fy=(x,b,ph)=>{let y=b+amp*Math.sin(x/wl*TAU+ph+st.t);if(st.bk>.001){const dx=x-st.mx,dy=b-st.my,q=Math.exp(-(dx*dx)/(2*o.r*o.r)-(dy*dy)/(1.6*o.r*o.r));y+=dy/(Math.abs(dy)+50)*o.bump*st.bk*q}return y};
 const band=(b,ph)=>{let top='';const bot=[];for(let x=-40;x<=o.w+40;x+=o.step){const y=fy(x,b,ph);top+=(top?'L':'M')+x+' '+y.toFixed(1);bot.push(x+' '+(y+th).toFixed(1))}return top+'L'+bot.reverse().join('L')+'Z'};
 const draw=()=>{const q=ease(clamp(st.ip*1.5)),qa=ease(clamp(st.ip*3-2));const tr=`translate(${lerp(-150,0,q).toFixed(1)} ${lerp(-220,0,q).toFixed(1)})`;
  tw.forEach(e=>{e.setAttribute('transform',tr);e.style.opacity=e===ta?qa:q});
  for(const r of rows){const d1=band(r.b,0),d2=band(r.b+g*.42,.42);r.blue.forEach(e=>e.setAttribute('d',d1));r.pink.forEach(e=>e.setAttribute('d',d2))}};
 if(o.bump){const hit=o.hit||svg;hit.addEventListener('pointermove',e=>{const b=svg.getBoundingClientRect(),s=Math.max(b.width/o.w,b.height/o.h);
   st.tx=(e.clientX-b.left-(b.width-o.w*s)/2)/s;st.ty=(e.clientY-b.top-(b.height-o.h*s)/2)/s;if(st.mx<-8e3){st.mx=st.tx;st.my=st.ty}st.tb=1});
  hit.addEventListener('pointerleave',()=>{st.tb=0})}
 draw();
 const a=animate(svg,dt=>{st.t+=dt*o.speed;st.ip=Math.min(1,st.ip+dt/2.6);st.mx=lerp(st.mx,st.tx,.12);st.my=lerp(st.my,st.ty,.12);st.bk=lerp(st.bk,st.tb,.06);draw()});
 return {stop(){LOOP.delete(a);seen.unobserve(svg)}};
}
const follow=(area,sym)=>{area.addEventListener('pointermove',e=>{const b=sym.getBoundingClientRect(),dx=(e.clientX-b.left-b.width/2)/b.width,dy=(e.clientY-b.top-b.height/2)/b.height;
 sym.style.setProperty('--ox',clamp(7+dx*22,-30,44));sym.style.setProperty('--oy',clamp(18+dy*22,-20,56))});
 area.addEventListener('pointerleave',()=>{sym.style.setProperty('--ox',7);sym.style.setProperty('--oy',18)})};
'''

# Señales en canvas: las tintas se mezclan con screen/multiply del propio canvas (no con CSS).
SIGNALS = r'''
const SCR='#0B0A26';
const VIZ={
 ondas(c,x,o={}){let t=0,mx=-1e4,my=-1e4,tx=-1e4,ty=-1e4,bk=0;const rip=[];
  if(o.hit){o.hit.addEventListener('pointermove',e=>{const b=c.getBoundingClientRect();tx=e.clientX-b.left;ty=e.clientY-b.top;if(mx<-9e3){mx=tx;my=ty}});
   o.hit.addEventListener('pointerleave',()=>{tx=-1e4});
   o.hit.addEventListener('pointerdown',e=>{if(e.target.closest('a,button'))return;const b=c.getBoundingClientRect();rip.push({x:e.clientX-b.left,y:e.clientY-b.top,t});if(rip.length>6)rip.shift()})}
  return{step(dt){t+=dt;if(tx>-9e3){mx=lerp(mx,tx,.1);my=lerp(my,ty,.1)}bk=lerp(bk,tx>-9e3?1:0,.06);while(rip.length&&t-rip[0].t>4)rip.shift()},
  draw(){const W=c.W,H=c.H,n=Math.round(clamp(H/(o.dense?26:34),10,30)),gap=H/n,A=gap*1.05;
   x.globalCompositeOperation='source-over';x.fillStyle=o.bg||C.bg;x.fillRect(0,0,W,H);x.globalCompositeOperation=C.op;x.lineWidth=gap*.48;x.lineCap='round';
   for(let i=-1;i<n+1;i++){const b=(i+.5)*gap;x.strokeStyle=i===Math.floor(n*.62)?C.a:(i%2?C.s:C.p);x.beginPath();
    for(let X=-20;X<=W+20;X+=10){let y=b+A*Math.sin(X/Math.max(W*.55,300)*TAU+t*.6+i*.5)*(.6+.4*Math.sin(t*.3+i*.21));
     if(bk>.01){const dx=X-mx,dy=b-my;y+=dy/(Math.abs(dy)+30)*80*bk*Math.exp(-(dx*dx+dy*dy)/(2*160*160))}
     for(const r of rip){const age=t-r.t,Rr=age*520,dd=Math.hypot(X-r.x,b-r.y);y+=Math.sin((dd-Rr)/16)*46*Math.exp(-((dd-Rr)**2)/(2*40*40))*Math.exp(-age*1.1)}
     if(X<=-20)x.moveTo(X,y);else x.lineTo(X,y)}x.stroke()}x.globalCompositeOperation='source-over'}}},
 canto(c,x){let t=0,next=0;const calls=[];const clear=()=>{x.fillStyle=SCR;x.fillRect(0,0,c.W,c.H)};clear();
  return{step(dt){t+=dt;if(t>next){const f0=.18+Math.random()*.3,n=1+Math.floor(Math.random()*4);
    for(let j=0;j<n;j++)calls.push({t0:t+j*.22,d:.12+Math.random()*.25,f0:f0+Math.random()*.05,f1:f0+(Math.random()-.4)*.25,w:Math.random()*14,v:Math.random()*.05,th:6+Math.random()*9,k:Math.random()<.12?2:Math.random()<.5?0:1});
    next=t+.2+Math.random()*.6}while(calls.length&&t-calls[0].t0>2)calls.shift()},
  draw(){const W=c.W,H=c.H,sx=3,d=c.width/W;if(c.width<4)return;x.globalCompositeOperation='copy';x.drawImage(c,sx*d,0,c.width-sx*d,c.height,0,0,W-sx,H);
   x.globalCompositeOperation='source-over';x.fillStyle=SCR;x.fillRect(W-sx,0,sx,H);x.globalCompositeOperation='screen';
   for(const k of calls){const u=(t-k.t0)/k.d;if(u<0||u>1)continue;const f=k.f0+(k.f1-k.f0)*u+Math.sin(u*k.w)*k.v;x.fillStyle=[C.p,C.s,C.a][k.k];x.globalAlpha=Math.sin(u*Math.PI);
    x.fillRect(W-sx,H*(1-f)-k.th/2,sx,k.th);x.fillRect(W-sx,H*(1-f*1.9)-k.th/3,sx,k.th*.6)}
   x.globalAlpha=.22;x.fillStyle=C.p;for(let j=0;j<10;j++)x.fillRect(W-sx,H*(.55+Math.random()*.45),sx,2);x.globalAlpha=1;x.globalCompositeOperation='source-over'},reset:clear}},
 osc(c,x){let t=0;return{step(dt){t+=dt},draw(){const W=c.W,H=c.H;x.globalCompositeOperation='source-over';x.fillStyle=SCR;x.fillRect(0,0,W,H);x.globalCompositeOperation='screen';
  for(const [cc,off] of [[C.p,0],[C.s,.9]]){x.strokeStyle=cc;x.lineWidth=2.4;x.beginPath();for(let X=0;X<=W;X+=2){const u=X/W,env=Math.exp(-((u-.5-.35*Math.sin(t*.4+off))**2)/.012),y=H/2+Math.sin(X*.22+t*9+off)*Math.sin(X*.031+t)*H*.32*env;if(X)x.lineTo(X,y);else x.moveTo(X,y)}x.stroke()}x.globalCompositeOperation='source-over'}}},
 pm(c,x){let t=0;const P=[...Array(80)].map(()=>({x:Math.random(),y:Math.random(),r:Math.random()<.18,v:.02+Math.random()*.05,ph:Math.random()*6}));
  return{step(dt){t+=dt;for(const p of P){p.y-=p.v*dt*(p.r?.5:1);p.x+=Math.sin(t+p.ph)*.0008;if(p.y<-.05)p.y=1.05}},
  draw(){const W=c.W,H=c.H,s=Math.min(W,H);x.globalCompositeOperation='source-over';x.fillStyle=SCR;x.fillRect(0,0,W,H);x.globalCompositeOperation='screen';
   for(const p of P){x.fillStyle=p.r?C.s:C.p;x.beginPath();x.arc(p.x*W,p.y*H,p.r?s*.022:s*.008,0,7);x.fill()}
   x.fillStyle=C.a;x.beginPath();x.arc(W*(.5+.3*Math.sin(t*.3)),H*(.5+.25*Math.cos(t*.23)),s*.03,0,7);x.fill();x.globalCompositeOperation='source-over'}}},
 pascal(c,x){let t=RM?99:0;return{step(dt){t+=dt},draw(){const W=c.W,H=c.H,N=49,m=7,s=Math.min(W/N,H*.84/N),ox=W/2,oy=H*.08,rows=RM?N:Math.min(N,Math.floor((t*14)%(N+22)));
  x.globalCompositeOperation='source-over';x.fillStyle=SCR;x.fillRect(0,0,W,H);let row=[1];
  for(let n=0;n<rows;n++){for(let j=0;j<=n;j++){const v=row[j]%m;if(v){x.fillStyle=v===1?C.p:v===m-1?C.s:(v===3?C.a:C.mix);x.fillRect(ox+(j-n/2)*s-s*.45,oy+n*s,s*.9,s*.9)}}
   const nr=[1];for(let j=1;j<=n;j++)nr.push((row[j-1]+row[j])%m);nr.push(1);row=nr}}}},
 zen(c,x){let t=0;return{step(dt){t+=dt*.5},draw(){const W=c.W,H=c.H,ink='#17123F',pts=[];x.clearRect(0,0,W,H);
  for(let i=0;i<=60;i++){const u=i/60;pts.push([W*.08+u*W*.84,H*.58-Math.sin(u*9+t*.7)*H*.08*(1-u*.7)-u*H*.12])}
  x.setLineDash([8,10]);x.strokeStyle='rgba(23,18,63,.45)';x.lineWidth=2;x.beginPath();x.moveTo(W*.08,H*.32);x.lineTo(W*.92,H*.32);x.stroke();x.setLineDash([]);
  x.fillStyle='rgba(255,255,255,.35)';x.beginPath();x.moveTo(pts[0][0],H*.84);pts.forEach(p=>x.lineTo(p[0],p[1]));x.lineTo(pts[60][0],H*.84);x.fill();
  x.strokeStyle=ink;x.lineWidth=Math.max(3,W*.008);x.lineJoin='round';x.beginPath();pts.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.stroke();
  const e=pts[60];x.fillStyle='#FFD23F';x.beginPath();x.arc(e[0],e[1],Math.max(7,W*.022),0,7);x.fill();x.strokeStyle=ink;x.lineWidth=3;x.stroke()}}},
 mini(c,x,o){let t=o.i||0;return{step(dt){t+=dt},draw(){const W=c.W,H=c.H,i=o.i||0;x.clearRect(0,0,W,H);x.lineWidth=4;x.lineCap='round';
  [[C.p,0],[C.s,2.2]].forEach(([cc,of])=>{x.strokeStyle=cc;x.beginPath();for(let X=3;X<=W-3;X+=2){const y=H/2+of+Math.sin(X*.16*(1+i*.25)+t*3)*H*.22*(i===3?1.6:1);if(X>3)x.lineTo(X,y);else x.moveTo(X,y)}x.stroke()})}}},
 lineas(c,x){let t=0;return{step(dt){t+=dt},draw(){const W=c.W,H=c.H;x.clearRect(0,0,W,H);x.globalCompositeOperation=C.op;x.lineWidth=2;
  for(let i=0;i<14;i++){x.strokeStyle=i===9?C.a:(i%2?C.s:C.p);x.globalAlpha=.6;x.beginPath();for(let X=0;X<=W;X+=10){const y=H*.08+i*H/15+Math.sin(X/W*7+t*.5+i*.4)*14;if(X)x.lineTo(X,y);else x.moveTo(X,y)}x.stroke()}
  x.globalAlpha=1;x.globalCompositeOperation='source-over'}}},
};
const mount=(c,kind,o={})=>{const x=cv(c);let r=VIZ[kind](c,x,o);c.draw=()=>{if(r.reset&&c._fresh!==c.width){c._fresh=c.width;r.reset()}r.draw()};c.draw();
 animate(c,dt=>{r.step(dt);r.draw()});redraw.push(()=>{if(r.reset)r.reset();r.draw()});
 return{set(k){kind=k;r=VIZ[k](c,x,o);c._fresh=0;c.draw()}}};
const attendance=cal=>{const ds=[...cal.children];let i=0,acc=0;const fill=()=>ds.forEach((d,j)=>{d.className=j===23?'u':(j%9===4?'x':'on')});
 if(RM){fill();return}animate(cal,dt=>{acc+=dt;if(acc<.16)return;acc=0;if(i>=ds.length+10){ds.forEach(d=>{d.className=''});i=0;return}
  if(i<ds.length)ds[i].className=i===23?'u':(Math.random()<.12?'x':'on');i++})};
'''

CAL_CSS = '''.cal{position:absolute;inset:12% 10% 18%;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:clamp(5px,1vw,12px);align-content:center}
.cal span{border-radius:50%;aspect-ratio:1;background:rgba(255,255,255,.22);transform:scale(.55);transition:transform .45s cubic-bezier(.3,1.6,.5,1),background .3s}
.cal span.on{transform:scale(1);background:#fff}.cal span.x{background:#FF5C93;transform:scale(1)}.cal span.u{background:#F5E65B;transform:scale(1)}'''
CAL = '<div class="cal" aria-hidden="true">' + '<span></span>' * 35 + '</div>'

def page(body, script):
    return body + f'\n<script>{{\n{CORE}{script}\n}}</script>\n</body></html>'

# ================================================================== A · Imprenta, con la guía
def a_imprenta():
    css = '''
.hero{position:relative;min-height:calc(100svh - 61px);display:flex;align-items:flex-end;overflow:hidden;padding:clamp(28px,5vw,64px) max(5vw,16px)}
.hero>svg{position:absolute;inset:0;width:100%;height:100%}
.crop{position:absolute;width:38px;height:38px;border:0 solid var(--ink);pointer-events:none}
.crop.tl{top:18px;left:18px;border-width:2px 0 0 2px}.crop.tr{top:18px;right:18px;border-width:2px 2px 0 0}
.crop.bl{bottom:18px;left:18px;border-width:0 0 2px 2px}.crop.br{bottom:18px;right:18px;border-width:0 2px 2px 0}
.hero-box{position:relative;background:var(--bg);padding:clamp(24px,3.4vw,44px);max-width:640px}
.hero-box p{margin:18px 0 26px;max-width:46ch}
.statement p{font-size:clamp(28px,3.6vw,48px);line-height:1.12;letter-spacing:-.03em;font-weight:760;max-width:26ch}
.statement mark{background:var(--a);color:#17123F;padding:0 .12em}
.app{background:var(--pbg);color:var(--pfg)}
.app .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:center}
.app .wm{width:min(100%,520px);height:auto;margin-bottom:22px;color:var(--pfg)}
.app .area{font-weight:700;margin-bottom:6px;opacity:.85}
.app h3{font-size:clamp(26px,2.6vw,34px);margin-bottom:12px;max-width:20ch}
.app p.body{max-width:46ch;margin-bottom:26px}
.app .btn{background:var(--pfg);color:var(--pbg)}
.art{border-radius:24px;overflow:hidden;aspect-ratio:1;max-height:560px;width:100%}.art svg{width:100%;height:100%}
.head{display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:40px}.head p{max-width:40ch}
.res{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(24px,4vw,56px);align-items:center;padding:36px 0;border-top:1px solid var(--line)}
.res:first-of-type{margin-top:56px}
.res .art{aspect-ratio:10/7}
.res .tag{font-weight:700;color:var(--p);margin-bottom:6px}
.res h3{font-size:clamp(26px,2.8vw,36px);margin-bottom:12px}.res p{max-width:52ch;margin-bottom:14px}.res a{font-weight:760;display:inline-flex;min-height:44px;align-items:center}
.rule{position:relative;min-height:min(92svh,860px);display:grid;place-items:center;overflow:hidden;padding:max(5vw,16px)}
.rule>svg{position:absolute;inset:0;width:100%;height:100%}
.rule-box{position:relative;background:var(--bg);padding:clamp(28px,5vw,64px);text-align:center;display:grid;justify-items:center;gap:22px}
.rule-box .sym{width:clamp(140px,18vw,240px);height:auto;overflow:visible}.rule-box .pk{transition:transform .25s ease-out}
.about{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,6vw,96px)}
.about .lead{font-size:clamp(22px,2.2vw,30px);line-height:1.25;letter-spacing:-.02em;font-weight:680;margin:20px 0 28px}
.prin li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px;padding:20px 0;border-top:1px solid var(--line)}
.prin li svg{width:36px;height:auto;margin-top:5px}.prin h3{margin-bottom:4px}
.lab{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:28px}
.lab a{display:block;text-decoration:none;border:2px solid var(--ink);border-radius:20px;padding:30px;transition:transform .2s,box-shadow .2s}
.lab a:hover{transform:translate(-5px,-5px);box-shadow:5px 5px 0 var(--p),10px 10px 0 var(--s)}
.lab h3{margin-bottom:8px}
@media(max-width:860px){.app .wrap,.res,.about,.lab{grid-template-columns:minmax(0,1fr)}.art{max-height:none}.app .art{aspect-ratio:4/3}}
'''
    apps = ''.join(f'''<section class="band app" id="{a['k']}" style="--pbg:{a['bg']};--pfg:{a['fg']}"><div class="wrap">
 <div>{wordmark(a['name'], a['ac'])}<p class="area">{esc(a['area'])}</p><h3>{esc(a['lead'])}</h3><p class="body">{esc(a['body'])}</p>{link(a['link'])}</div>
 <div class="art"><svg class="pw" data-i="{i}" aria-hidden="true"></svg></div></div></section>''' for i, a in enumerate(APPS))
    res = ''.join(f'''<article class="res"><div class="art"><svg class="rw" data-i="{i}" aria-hidden="true"></svg></div>
 <div><p class="tag">{tag}</p><h3>{esc(t)}</h3><p>{esc(d)}</p>{link(l, "") if l else ""}</div></article>''' for i, (tag, t, d, l) in enumerate(RES))
    lab = ''.join(f'<a href="{u}" rel="noopener"><h3>{esc(t)} ↗</h3><p>{esc(d)}</p></a>' for t, d, u in LAB)
    body = head('ANL A Imprenta', 'Sitio del estudio Almost Normal Labs en versión Imprenta: portada con ondas risográficas que se imprimen en dos tintas, bandas de color para las apps hibi., zen. y mori., investigación abierta con cifras grandes y un símbolo cuya segunda tinta sigue al cursor. Página de estudio, portafolio, landing.', css) + f'''
<section class="hero" aria-label="Portada"><svg id="heroW" aria-hidden="true"></svg>
 <span class="crop tl"></span><span class="crop tr"></span><span class="crop bl"></span><span class="crop br"></span>
 <div class="hero-box"><h1>Herramientas tranquilas. Ciencia abierta.</h1><p>Somos un estudio independiente en México. {TAGLINE}</p>
  <div class="acts"><a class="btn" href="#aplicaciones">Ver aplicaciones</a><a class="btn alt" href="#investigacion">Ver investigación</a></div></div></section>
<section class="band statement"><div class="wrap"><p>Nos gusta lo <mark>casi normal</mark>: lo que parece común hasta que lo miras con cuidado y lo mides bien.</p></div></section>
<div id="aplicaciones">{apps}</div>
<section class="band" id="investigacion"><div class="wrap"><div class="head"><h2>Investigación abierta</h2><p>Código, modelos y datos publicados para que cualquiera pueda revisarlos, repetirlos o mejorarlos.</p></div>{figs()}{res}</div></section>
<section class="rule" id="regla" aria-label="La regla de la marca"><svg id="ruleW" aria-hidden="true"></svg>
 <div class="rule-box">{symbol_live()}<h2>Todo es regular salvo una cosa.</h2><p class="note">Mueve el cursor: la segunda tinta lo sigue.</p></div></section>
<section class="band" id="estudio"><div class="wrap about"><div><h2>El estudio</h2><p class="lead">{ABOUT}</p><p><b>Erick Sandoval Flores</b><br>Diseño, desarrollo e investigación</p></div>
 <ul class="prin">{prin_li(lambda i: mark(18, False))}</ul></div>
 <div class="wrap" style="margin-top:72px"><h2>Del laboratorio</h2><div class="lab">{lab}</div></div></section>
{foot()}'''
    PC = '[{p:"#FFFFFF",s:"var(--s)",mix:"#FFD23F",a:"#FFD23F",bg:"#2F4BFF"},{bg:"var(--s)",p:"#17123F",s:"#FFFFFF",mix:"#17123F",a:"var(--a)"},{bg:"var(--ink)",p:"var(--p)",s:"var(--s)",mix:"var(--mix)",a:"var(--a)"}]'
    script = WAVES + f'''
const hero=document.querySelector('.hero');W(document.getElementById('heroW'),{{intro:1,bump:110,r:260,hit:hero}});
const PC={PC};
document.querySelectorAll('.pw').forEach(s=>W(s,{{w:800,h:800,th:.16,cols:PC[s.dataset.i],seed:+s.dataset.i+1,speed:.35,bump:70,r:140,hit:s.parentNode}}));
document.querySelectorAll('.rw').forEach(s=>W(s,{{w:600,h:420,seed:[0,2,4][s.dataset.i],th:s.dataset.i==1?.16:.6,bump:80,r:110,hit:s.parentNode,speed:.3}}));
const rule=document.getElementById('regla');W(document.getElementById('ruleW'),{{seed:3,bump:120,r:260,hit:rule}});follow(rule,rule.querySelector('.sym'));
'''
    return page(body, script)

# ================================================================== B · Frecuencia, con la guía (siempre de noche)
def b_frecuencia():
    css = '''
.field{position:relative;min-height:calc(100svh - 61px);overflow:hidden;cursor:crosshair;display:flex;align-items:flex-end;padding:clamp(28px,5vw,64px) max(5vw,16px)}
.field canvas{position:absolute;inset:0;width:100%;height:100%}
.field .txt{position:relative;pointer-events:none;max-width:760px}
.field h1 span,.field .sub span{background:var(--bg);box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:.02em .16em}
.field h1{font-size:clamp(40px,5.6vw,52px);line-height:1.18}
.field .sub{margin:16px 0 22px;line-height:1.9;max-width:46ch}
.field .acts{pointer-events:auto}
.field .tip{position:absolute;top:20px;right:max(5vw,16px);background:var(--bg);padding:8px 14px;border-radius:99px;font-size:14px;font-weight:700}
.signal .wrap{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(28px,5vw,80px);align-items:center}
.signal .sym{width:100%;max-width:520px;height:auto;overflow:visible}
.says li{padding:20px 0 20px 18px;border-left:3px solid var(--line);transition:border-color .4s,opacity .4s;opacity:.62}
.says li.on{border-color:var(--a);opacity:1}
.says h3{font-size:clamp(28px,3vw,40px);letter-spacing:-.035em;margin-bottom:6px}.says p{max-width:42ch}
.prod .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(28px,5vw,80px);align-items:center}
.prod:nth-child(even) .viz{order:-1}.prod:nth-child(even) .wrap{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr)}
.prod+.prod{border-top:1px solid var(--line)}
.prod .wm{width:min(100%,440px);height:auto;margin-bottom:20px;color:var(--ink)}
.prod .area{font-weight:700;color:var(--a);margin-bottom:6px}
.prod h3{font-size:clamp(26px,2.6vw,34px);margin-bottom:12px}.prod p.body{max-width:46ch;margin-bottom:26px}
.viz{position:relative;border-radius:24px;overflow:hidden;aspect-ratio:5/4;background:var(--vb)}
.viz canvas{position:absolute;inset:0;width:100%;height:100%}
.viz .cap{position:absolute;left:18px;bottom:14px;font-size:14px;font-weight:700;color:var(--vf)}
''' + CAL_CSS + '''
.head{display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:40px}.head p{max-width:40ch}
.scopes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-bottom:56px}
.scope{border:1px solid var(--line);border-radius:22px;overflow:hidden;display:flex;flex-direction:column;background:var(--soft)}
.scope .screen{position:relative;aspect-ratio:4/3;background:#0B0A26}.scope canvas{position:absolute;inset:0;width:100%;height:100%}
.scope .lbl{position:absolute;top:12px;left:14px;color:#F3F0FF;font-size:14px;font-weight:700}
.scope .b{padding:22px 22px 26px;display:flex;flex-direction:column;gap:10px;flex:1}
.scope .tag{font-weight:700;color:var(--a)}.scope a{font-weight:760;margin-top:auto;display:inline-flex;min-height:44px;align-items:center}
.about{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,6vw,96px)}
.about .lead{font-size:clamp(22px,2.2vw,30px);line-height:1.25;letter-spacing:-.02em;font-weight:680;margin:20px 0 28px}
.prin li{display:grid;grid-template-columns:72px minmax(0,1fr);gap:14px;padding:20px 0;border-top:1px solid var(--line)}
.prin canvas{width:64px;height:28px;margin-top:4px}.prin h3{margin-bottom:4px}
.lab{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:28px}
.lab a{display:block;text-decoration:none;background:var(--soft);border-radius:22px;padding:30px;transition:transform .25s}
.lab a:hover{transform:translateY(-4px)}.lab h3{margin-bottom:8px}
.foot{position:relative;overflow:hidden}.foot>canvas{position:absolute;inset:0;width:100%;height:100%}.foot .wrap{position:relative}
@media(max-width:860px){.signal .wrap,.prod .wrap,.prod:nth-child(even) .wrap,.about,.lab{grid-template-columns:minmax(0,1fr)}.prod:nth-child(even) .viz{order:0}.scopes{grid-template-columns:minmax(0,1fr)}.field .tip{display:none}}
'''
    VZ = [('#2F4BFF', '#FFFFFF', 'Asistencia del mes'), ('#FF5C93', '#17123F', 'Gasto del mes, sin alarmas'), ('#0B0A26', '#F3F0FF', 'Espectrograma de cantos')]
    prods = ''.join(f'''<section class="band prod" id="{a['k']}"><div class="wrap">
 <div>{wordmark(a['name'])}<p class="area">{esc(a['area'])}</p><h3>{esc(a['lead'])}</h3><p class="body">{esc(a['body'])}</p>{link(a['link'])}</div>
 <div class="viz" style="--vb:{vb};--vf:{vf}">{CAL if a['k'] == 'hibi' else f'<canvas data-k="{"zen" if a["k"] == "zen" else "canto"}" aria-hidden="true"></canvas>'}<span class="cap">{cap}</span></div></div></section>'''
                    for a, (vb, vf, cap) in zip(APPS, VZ))
    SC = [('osc', 'Oscilograma de un canto'), ('pm', 'Partículas, PM₂.₅'), ('pascal', 'Triángulo de Pascal módulo 7')]
    scopes = ''.join(f'''<article class="scope"><div class="screen"><canvas data-k="{k}" aria-hidden="true"></canvas><span class="lbl">{lb}</span></div>
 <div class="b"><p class="tag">{tag}</p><h3>{esc(t)}</h3><p>{esc(d)}</p>{link(l, "") if l else ""}</div></article>''' for (tag, t, d, l), (k, lb) in zip(RES, SC))
    SAYS = [('Dos tintas.', 'Cobalto y rosa: una para las herramientas, otra para la ciencia.'),
            ('Un cruce.', 'Donde se encuentran sale un tercer color que ninguna de las dos tiene. Ahí trabajamos.'),
            ('Casi normal.', 'Fuera de registro a propósito, lo justo para que se note que hubo una mano detrás.')]
    says = ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in SAYS)
    lab = ''.join(f'<a href="{u}" rel="noopener"><h3>{esc(t)} ↗</h3><p>{esc(d)}</p></a>' for t, d, u in LAB)
    body = head('ANL B Frecuencia', 'Sitio del estudio Almost Normal Labs en versión Frecuencia, de noche: un campo de ondas en dos tintas que responde al cursor y emite ondas al hacer clic, el símbolo que se separa y se cruza, y visualizaciones vivas para cada app e investigación (asistencia, gasto, espectrograma, partículas, triángulo de Pascal). Página de estudio, portafolio, landing científica.', css, night=True) + f'''
<section class="field" id="campo" aria-label="Portada"><canvas id="fieldC" aria-hidden="true"></canvas><span class="tip">Haz clic: emite una onda</span>
 <div class="txt"><h1><span>Herramientas tranquilas.</span><br><span>Ciencia abierta.</span></h1><p class="sub"><span>Somos un estudio independiente en México. {TAGLINE}</span></p>
  <div class="acts"><a class="btn" href="#aplicaciones">Ver aplicaciones</a><a class="btn alt" href="#investigacion" style="background:var(--bg)">Ver investigación</a></div></div></section>
<section class="band signal" aria-label="La marca"><div class="wrap">{symbol_live()}<ul class="says">{says}</ul></div></section>
<div id="aplicaciones">{prods}</div>
<section class="band" id="investigacion"><div class="wrap"><div class="head"><h2>Investigación abierta</h2><p>Código, modelos y datos publicados para que cualquiera pueda revisarlos, repetirlos o mejorarlos.</p></div>
 <div class="scopes">{scopes}</div>{figs()}</div></section>
<section class="band" id="estudio"><div class="wrap about"><div><h2>El estudio</h2><p class="lead">{ABOUT}</p><p><b>Erick Sandoval Flores</b><br>Diseño, desarrollo e investigación</p></div>
 <ul class="prin">{prin_li(lambda i: f'<canvas data-i="{i}" aria-hidden="true"></canvas>')}</ul></div>
 <div class="wrap" style="margin-top:72px"><h2>Del laboratorio</h2><div class="lab">{lab}</div></div></section>
{foot('<canvas id="footC" aria-hidden="true"></canvas>')}'''
    script = SIGNALS + r'''
const field=document.getElementById('campo');mount(document.getElementById('fieldC'),'ondas',{hit:field});
const sig=document.querySelector('.signal'),sym=sig.querySelector('.sym'),says=[...sig.querySelectorAll('.says li')];
const KEY=[[7,18,7,18],[0,64,0,64],[3,8,3,8],[7,18,7,18]];let st=0;
const setSig=()=>{const T=9,u=(st%T)/T*3,k=Math.min(2,Math.floor(u)),q=ease(clamp((u-k)*1.6));const a=[[7,18],[0,64],[3,8],[7,18]];
 sym.style.setProperty('--ox',lerp(a[k][0],a[k+1][0],q).toFixed(2));sym.style.setProperty('--oy',lerp(a[k][1],a[k+1][1],q).toFixed(2));says.forEach((l,i)=>l.classList.toggle('on',i===k))};
setSig();animate(sym,dt=>{st+=dt;setSig()});
document.querySelectorAll('.viz canvas,.scope canvas').forEach(c=>mount(c,c.dataset.k));
document.querySelectorAll('.cal').forEach(attendance);
document.querySelectorAll('.prin canvas').forEach(c=>mount(c,'mini',{i:+c.dataset.i}));
mount(document.getElementById('footC'),'lineas');
'''
    return page(body, script)

# ================================================================== estructura de «Frecuencias» (otra sesión)
# Orden: cabecera · portada partida (texto | instrumento con canales) · Aplicaciones (3 tarjetas) ·
#        Investigación (filas: gráfico | tema | texto | enlace) · El estudio · franja de patrón · pie con «Volver arriba».
SPLIT_CSS = '''
.hero2 .wrap{display:grid;grid-template-columns:minmax(0,.95fr) minmax(0,1.05fr);gap:clamp(28px,5vw,72px);align-items:center;min-height:calc(100svh - 61px - 2*clamp(56px,8vw,112px))}
.hero2 .kick{font-weight:700;margin-bottom:16px;display:flex;align-items:center;gap:10px}
.hero2 .kick i{width:12px;height:12px;border-radius:50%;background:var(--a);display:block}
.hero2 p.lead{margin:18px 0 28px;max-width:44ch;font-size:clamp(17px,1.4vw,19px)}
.inst figure{display:grid;gap:14px}
.frame{position:relative;aspect-ratio:5/4;border-radius:20px;overflow:hidden;background:var(--soft)}
.frame>svg,.frame>canvas{position:absolute;inset:0;width:100%;height:100%}
.frame .x{position:absolute;width:22px;height:22px;pointer-events:none;color:var(--ink)}
.frame .x::before,.frame .x::after{content:"";position:absolute;background:currentColor}
.frame .x::before{left:10px;top:0;width:2px;height:22px}.frame .x::after{top:10px;left:0;height:2px;width:22px}
.frame .x1{top:12px;left:12px}.frame .x2{top:12px;right:12px}.frame .x3{bottom:12px;left:12px}.frame .x4{bottom:12px;right:12px}
.chan{display:flex;gap:8px;flex-wrap:wrap}
.chan button{font:inherit;font-weight:720;font-size:16px;min-height:44px;padding:0 18px;border-radius:999px;border:0;box-shadow:inset 0 0 0 2px var(--line);background:none;color:inherit;cursor:pointer}
.chan button[aria-pressed=true]{background:var(--ink);color:var(--bg);box-shadow:none}
.caps p{font-size:15px;max-width:52ch}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:36px}
.card{display:flex;flex-direction:column;border-radius:22px;overflow:hidden;background:var(--soft)}
.card .art{position:relative;aspect-ratio:4/3;background:var(--cb)}.card .art svg,.card .art canvas{position:absolute;inset:0;width:100%;height:100%}
.card .b{padding:24px 24px 28px;display:flex;flex-direction:column;gap:10px;flex:1}
.card .wm{height:52px;width:auto;align-self:flex-start;color:var(--ink)}
.card .area{font-weight:700;opacity:.75}.card .btn,.card .soon{margin-top:auto;align-self:flex-start}
.rows{margin-top:36px;border-bottom:1px solid var(--line)}
.row{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr) minmax(0,1.6fr) auto;gap:clamp(16px,3vw,40px);align-items:center;padding:24px 0;border-top:1px solid var(--line)}
.row .mini{position:relative;height:120px;border-radius:14px;overflow:hidden}.row .mini svg,.row .mini canvas{position:absolute;inset:0;width:100%;height:100%}
.row .tag{font-weight:700;opacity:.75;font-size:15px}.row a{font-weight:760;display:inline-flex;min-height:44px;align-items:center;white-space:nowrap}
.figs{margin-top:56px}
.two{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(28px,5vw,80px)}
.two .lead{font-size:clamp(22px,2.2vw,30px);line-height:1.25;letter-spacing:-.02em;font-weight:680;margin-bottom:28px}
.prin{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 28px;margin-bottom:28px}
.prin li{padding:18px 0;border-top:1px solid var(--line)}.prin h3{font-size:20px;margin:8px 0 4px}.prin p{font-size:16px}
.prin li svg{width:30px;height:auto}.prin li canvas{width:56px;height:24px}
.lab{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:20px}
.lab a{display:block;text-decoration:none;border-radius:18px;padding:22px;background:var(--soft)}.lab h3{font-size:20px;margin-bottom:4px}.lab p{font-size:16px}
.strip{position:relative;height:clamp(280px,40vw,460px);overflow:hidden;display:grid;place-items:center;padding:0 16px}
.strip>svg,.strip>canvas{position:absolute;inset:0;width:100%;height:100%}
.strip .box{position:relative;background:var(--bg);padding:22px 30px;display:flex;align-items:center;gap:18px}
.strip .box .sym{width:84px;height:auto;overflow:visible;flex:none}
.strip .box h2{font-size:clamp(24px,3vw,38px)}
'''+CAL_CSS+'''
@media(max-width:960px){.hero2 .wrap,.two{grid-template-columns:minmax(0,1fr)}.cards{grid-template-columns:minmax(0,1fr)}
 .row{grid-template-columns:minmax(0,1fr) minmax(0,1.4fr)}.row .mini{grid-row:span 2;height:100%;min-height:110px}.row>p,.row>a{grid-column:2}}
@media(max-width:560px){.row{grid-template-columns:minmax(0,1fr)}.row .mini{grid-row:auto;height:120px}.row>p,.row>a{grid-column:auto}.prin,.lab{grid-template-columns:minmax(0,1fr)}}
'''

def estructura(kind):
    night = kind == 'b'
    if not night:
        chans = [('campo', 'Campo', 'Campo: las dos tintas completas y su cruce. Se imprime al cargar y se abre alrededor del cursor.'),
                 ('linea', 'Línea', 'Línea: la misma onda en trazo fino, para fondos que necesitan respirar.'),
                 ('signo', 'Signo', 'Signo: el símbolo ≈; mueve el cursor sobre él y la segunda tinta lo sigue.')]
    else:
        chans = [('ondas', 'Ondas', 'Ondas: las dos tintas se mezclan donde se cruzan. Haz clic dentro para emitir una onda.'),
                 ('canto', 'Canto', 'Canto: un espectrograma ilustrativo, como los que mori analiza para reconocer especies.'),
                 ('pm', 'Partículas', 'Partículas: partículas finas (PM₂.₅) en suspensión, el tema de nuestra investigación del aire.'),
                 ('pascal', 'Pascal', 'Pascal: el triángulo de Pascal módulo 7, la aritmética detrás de las congruencias de Bala.')]
    btns = ''.join(f'<button type="button" data-k="{k}" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>' for i, (k, n, _) in enumerate(chans))
    caps = ''.join(f'<p data-k="{k}"{"" if i == 0 else " hidden"}>{esc(d)}</p>' for i, (k, _, d) in enumerate(chans))
    inner = ('<svg id="plateW" aria-hidden="true"></svg>' + symbol_live('sym plateS').replace('<svg class="sym plateS"', '<svg class="sym plateS" style="display:none;position:absolute;inset:12%;width:76%;height:76%;overflow:visible"')
             if not night else '<canvas id="instC" aria-hidden="true"></canvas>')
    hero = f'''<section class="band hero2" aria-label="Portada"><div class="wrap">
 <div><p class="kick"><i></i>Estudio independiente en México</p><h1>Herramientas tranquilas. Ciencia abierta.</h1>
  <p class="lead">Aplicaciones para la vida diaria. Investigación en IA, física y matemáticas para el mundo real.</p>
  <div class="acts"><a class="btn" href="#aplicaciones">Explorar proyectos ↓</a><a class="btn alt" href="https://github.com/almost-normal-labs" rel="noopener">GitHub ↗</a></div></div>
 <div class="inst"><figure><div class="frame" id="frame">{inner}<span class="x x1"></span><span class="x x2"></span><span class="x x3"></span><span class="x x4"></span></div>
  <div class="chan" role="group" aria-label="Cambiar visualización">{btns}</div><figcaption class="caps">{caps}</figcaption></figure></div></div></section>'''
    if not night:
        arts = [f'<svg class="cw" data-i="{i}" aria-hidden="true"></svg>' for i in range(3)]
        cbs = ['#2F4BFF', 'var(--s)', 'var(--ink)']
    else:
        arts = [CAL, '<canvas data-k="zen" aria-hidden="true"></canvas>', '<canvas data-k="canto" aria-hidden="true"></canvas>']
        cbs = ['#2F4BFF', '#FF5C93', '#0B0A26']
    cards = ''.join(f'''<article class="card"><div class="art" style="--cb:{cb}">{art}</div><div class="b">{wordmark(a['name'], None if night else 'var(--s)')}
 <p class="area">{esc(a['area'])}</p><p>{esc(a['body'])}</p>{link(a['link'])}</div></article>''' for a, art, cb in zip(APPS, arts, cbs))
    minis = ([f'<svg class="mw" data-i="{i}" aria-hidden="true"></svg>' for i in range(3)] if not night
             else [f'<canvas data-k="{k}" aria-hidden="true"></canvas>' for k in ('osc', 'pm', 'pascal')])
    rows = ''.join(f'''<article class="row"><div class="mini">{m}</div><div><p class="tag">{tag}</p><h3>{esc(t)}</h3></div><p>{esc(d)}</p>{link(l, "") if l else '<span class="note">En preparación</span>'}</article>'''
                   for (tag, t, d, l), m in zip(RES, minis))
    icon = (lambda i: mark(18, False)) if not night else (lambda i: f'<canvas data-i="{i}" aria-hidden="true"></canvas>')
    lab = ''.join(f'<a href="{u}" rel="noopener"><h3>{esc(t)} ↗</h3><p>{esc(d)}</p></a>' for t, d, u in LAB)
    strip_bg = '<svg id="stripW" aria-hidden="true"></svg>' if not night else '<canvas id="stripC" aria-hidden="true"></canvas>'
    name = 'A Estructura' if not night else 'B Estructura'
    search = ('Sitio del estudio Almost Normal Labs ordenado como una landing clásica: portada partida con texto y un instrumento visual con canales, '
              'tres tarjetas de apps (hibi., zen., mori.), filas de investigación con gráfico, tema, texto y enlace, el estudio y una franja de patrón. '
              + ('Estilo Imprenta: ondas risográficas en dos tintas.' if not night else 'Estilo Frecuencia, de noche: ondas, espectrograma, partículas y triángulo de Pascal animados.'))
    body = head(f'ANL {name}', search, SPLIT_CSS, night=night) + hero + f'''
<section class="band" id="aplicaciones"><div class="wrap"><h2>Aplicaciones</h2><div class="cards">{cards}</div></div></section>
<section class="band" id="investigacion"><div class="wrap"><h2>Investigación abierta</h2><div class="rows">{rows}</div>{figs()}</div></section>
<section class="band" id="estudio"><div class="wrap two"><h2>El estudio</h2><div><p class="lead">{ABOUT}</p><ul class="prin">{prin_li(icon)}</ul>
 <p style="margin-bottom:8px"><b>Erick Sandoval Flores</b> · Diseño, desarrollo e investigación</p><h3 style="margin-top:28px">Del laboratorio</h3><div class="lab">{lab}</div></div></div></section>
<section class="strip" aria-label="La regla de la marca">{strip_bg}<div class="box">{symbol_live('sym stripS')}<h2>Todo es regular salvo una cosa.</h2></div></section>
{foot()}'''
    chan_js = r'''
const bs=[...document.querySelectorAll('.chan button')],cp=[...document.querySelectorAll('.caps p')];
const pick=k=>{bs.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.k===k)));cp.forEach(p=>{p.hidden=p.dataset.k!==k});choose(k)};
bs.forEach(b=>b.addEventListener('click',()=>pick(b.dataset.k)));
'''
    if not night:
        script = WAVES + r'''
const frame=document.getElementById('frame'),plate=document.getElementById('plateW'),ps=frame.querySelector('.plateS');let cur=null;
const choose=k=>{if(cur)cur.stop();ps.style.display=k==='signo'?'block':'none';plate.style.visibility=k==='signo'?'hidden':'visible';
 if(k!=='signo')cur=W(plate,{w:1000,h:800,th:k==='linea'?.16:.6,intro:1,bump:90,r:170,hit:frame,speed:.3});else cur=null};
follow(frame,ps);
''' + chan_js + r'''
choose('campo');
const PC=[{p:"#FFFFFF",s:"var(--s)",mix:"#FFD23F",a:"#FFD23F",bg:"#2F4BFF"},{bg:"var(--s)",p:"#17123F",s:"#FFFFFF",mix:"#17123F",a:"var(--a)"},{bg:"var(--ink)",p:"var(--p)",s:"var(--s)",mix:"var(--mix)",a:"var(--a)"}];
document.querySelectorAll('.cw').forEach(s=>W(s,{w:800,h:600,th:.16,cols:PC[s.dataset.i],seed:+s.dataset.i+1,speed:.35,bump:70,r:130,hit:s.parentNode}));
document.querySelectorAll('.mw').forEach(s=>W(s,{w:600,h:240,seed:[0,2,4][s.dataset.i],th:s.dataset.i==1?.16:.6,gap:60,speed:.3,bump:50,r:90,hit:s.parentNode}));
const strip=document.querySelector('.strip');W(document.getElementById('stripW'),{w:1600,h:460,seed:3,gap:80,bump:90,r:200,hit:strip});follow(strip,strip.querySelector('.sym'));
'''
    else:
        script = SIGNALS + r'''
const frame=document.getElementById('frame'),inst=mount(document.getElementById('instC'),'ondas',{hit:frame,dense:1});
const choose=k=>inst.set(k);
''' + chan_js + r'''
document.querySelectorAll('.card canvas,.row canvas').forEach(c=>mount(c,c.dataset.k));
document.querySelectorAll('.cal').forEach(attendance);
document.querySelectorAll('.prin canvas').forEach(c=>mount(c,'mini',{i:+c.dataset.i}));
mount(document.getElementById('stripC'),'ondas',{hit:document.querySelector('.strip')});
'''
    return page(body, script)

# ================================================================== índice
def index():
    css = '''
.vs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:36px}
.vs a{display:block;text-decoration:none;border-radius:22px;padding:26px 26px 30px;background:var(--soft);transition:transform .2s}
.vs a:hover{transform:translateY(-4px)}.vs h3{margin-bottom:8px}.vs p{font-size:16px}
.intro{max-width:62ch;margin-top:16px}
@media(max-width:760px){.vs{grid-template-columns:minmax(0,1fr)}}
'''
    VS = [('a-imprenta.html', 'A · Imprenta, con la guía', 'La misma idea de A con la guía de diseño: el color sigue a tu sistema, la tinta rosa se imprime al cargar y todo el texto está visible desde el inicio.'),
          ('b-frecuencia.html', 'B · Frecuencia, con la guía', 'B con la guía: siempre de noche, títulos más contenidos y las tres frases de la marca visibles a la vez mientras el símbolo se separa y se cruza.'),
          ('a-estructura.html', 'A · con el orden de «Frecuencias»', 'El orden de la propuesta de la otra sesión (portada partida con instrumento, tres tarjetas, filas de investigación) vestido con el estilo Imprenta.'),
          ('b-estructura.html', 'B · con el orden de «Frecuencias»', 'Ese mismo orden con el estilo Frecuencia: el instrumento cambia entre ondas, canto, partículas y Pascal.')]
    cards = ''.join(f'<a href="{f}"><h3>{t}</h3><p>{d}</p></a>' for f, t, d in VS)
    body = head('ANL versiones con guía', 'Índice de cuatro versiones del sitio de Almost Normal Labs hechas con la guía de diseño: A Imprenta y B Frecuencia con su estructura original, y ambas con el orden de la propuesta Frecuencias. Selector, comparador.', css) + f'''
<section class="band"><div class="wrap"><h1>Cuatro versiones con la guía de diseño</h1>
<p class="intro">Las anteriores siguen en <a href="../versiones/index.html">web/versiones</a>. Estas cambian dos cosas: siguen la guía de diseño y, las dos últimas, el orden de la página «Frecuencias» de la otra sesión.</p>
<div class="vs">{cards}</div></div></section>
{foot()}'''
    return page(body, '')

def build():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in [('a-imprenta.html', a_imprenta), ('b-frecuencia.html', b_frecuencia), ('a-estructura.html', lambda: estructura('a')),
                     ('b-estructura.html', lambda: estructura('b')), ('index.html', index)]:
        (OUT / name).write_text(fn(), encoding='utf-8')
        print(name, (OUT / name).stat().st_size // 1024, 'KB')

if __name__ == '__main__':
    build()
