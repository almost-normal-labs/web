"""Tres versiones del sitio, más animadas → web/versiones/  (py -3.14 identidad/generador/web_versiones.py)
A · Imprenta   la página se imprime en pasadas mientras bajas.
B · Frecuencia ondas vivas, señales y datos que se mueven.
C · Cartel     carteles risográficos, calcomanías y cosas que se arrastran.
"""
from pathlib import Path
from kit3 import BAND, VB, pattern
from kit2 import esc
from web import WEB, V, logo, mark, PRODUCTS, STATS, RESEARCH, PRINCIPLES, MARQUEE, REG, colorbar_html

OUT = WEB / 'versiones'
VBS = ' '.join(map(str, VB))

# ------------------------------------------------------------------ comunes
def ink2(tag, text, cls='', attrs=''):
    return f'<{tag} class="ink2 {cls}"{attrs}><span class="l1">{text}</span><span class="l2" aria-hidden="true">{text}</span></{tag}>'

def symbol_live(cls='sym'):
    """Símbolo cuya segunda tinta se mueve con variables CSS (--ox, --oy)."""
    return (f'<svg class="{cls}" viewBox="{VBS}" aria-hidden="true"><path d="{BAND}" fill="var(--p)"/>'
            f'<g class="pk"><path d="{BAND}" fill="var(--s)"/></g><g clip-path="url(#anlc)"><g class="pk"><path d="{BAND}" fill="var(--mix)"/></g></g></svg>')

DEFS = f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><clipPath id="anlc"><path d="{BAND}"/></clipPath></defs></svg>'

def pat_v(v, seed=0, w=800, h=800, c=None):
    return f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{pattern(c or V, w, h, v, seed)}</svg>'

def head(title, key, extra_css, default='riso'):
    return f'''<!doctype html>
<html lang="es" data-modo="{default}" data-key="{key}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="Estudio independiente en México. Apps tranquilas para el día a día e investigación abierta en IA, física y matemáticas.">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<style>{CSS}{extra_css}</style>
</head>
<body>
{DEFS}'''

CSS = '''
@font-face{font-family:'Albert Sans';font-weight:100 900;font-display:swap;src:url(../fonts/albert-sans-latin.woff2) format('woff2')}
@font-face{font-family:'Albert Sans';font-weight:100 900;font-display:swap;src:url(../fonts/albert-sans-latin-ext.woff2) format('woff2');unicode-range:U+0100-02AF,U+1E00-1E9F,U+2080-208F}
:root{--bg:#F5F1E8;--ink:#17123F;--p:#2F4BFF;--s:#FF5AA8;--a:#FFD23F;--mix:#2F1BA8;--blend:multiply;--line:color-mix(in srgb,var(--ink) 16%,transparent);--pad:clamp(16px,4vw,56px);color-scheme:light}
:root[data-modo=nocturno]{--bg:#14123A;--ink:#F3F0FF;--p:#5468FF;--s:#FF5C93;--a:#F5E65B;--mix:#FF9EFF;--blend:screen;color-scheme:dark}
*{box-sizing:border-box}
html{background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.5 'Albert Sans',system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip;transition:background .5s,color .5s}
a{color:inherit;text-underline-offset:4px;text-decoration-thickness:2px}
svg{display:block}
h1,h2,h3,p{margin:0}
.eyebrow{font-size:13px;letter-spacing:.18em;text-transform:uppercase;font-weight:800;margin-bottom:18px}
.ink2{display:grid}.ink2>span{grid-area:1/1}
.ink2 .l1{color:var(--p)}
.ink2 .l2{color:var(--s);mix-blend-mode:var(--blend);transform:translate(var(--dx,.03em),var(--dy,.05em));will-change:transform}
.pk{transform:translate(calc(var(--ox,7) * 1px),calc(var(--oy,18) * 1px))}
.bar{position:fixed;top:14px;left:var(--pad);right:var(--pad);z-index:50;display:flex;justify-content:space-between;align-items:center;gap:10px;pointer-events:none}
.bar>*{pointer-events:auto;background:var(--bg);border-radius:999px;box-shadow:0 4px 24px rgba(10,8,40,.16);transition:background .5s}
.bar .home{padding:10px 18px 10px 14px;display:flex}
.logo{height:26px;width:auto}
.bar nav{display:flex;align-items:center;gap:2px;padding:4px}
.bar nav a{text-decoration:none;font-weight:750;font-size:14px;padding:7px 11px;border-radius:999px}
.bar nav a[aria-current]{background:var(--ink);color:var(--bg)}
.bar nav .lbl{font-size:12px;font-weight:700;opacity:.6;padding:0 6px 0 10px}
.modo{display:flex;gap:2px;margin-left:6px;padding:3px;border-radius:999px;background:var(--line)}
.modo button{font:inherit;font-size:13px;font-weight:750;border:0;background:none;color:var(--ink);padding:6px 12px;border-radius:999px;cursor:pointer}
.modo button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.reg{width:28px;color:currentColor}
.cbar{display:inline-flex}.cbar i{width:22px;height:22px;display:block}
@media(max-width:620px){.bar .home{padding:9px 12px}.logo{height:19px}.bar nav .lbl{display:none}.bar nav a{padding:6px 9px}.modo button{padding:6px 8px;font-size:12px}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
'''

def bar(cur):
    vs = ''.join(f'<a href="{f}"{" aria-current=page" if k == cur else ""}>{k}</a>' for k, f in [('A', 'a-imprenta.html'), ('B', 'b-frecuencia.html'), ('C', 'c-cartel.html')])
    return (f'<header class="bar"><a class="home" href="index.html" aria-label="Versiones">{logo(40, True)}</a>'
            f'<nav aria-label="Versiones"><span class="lbl">Versión</span>{vs}'
            '<div class="modo" role="group" aria-label="Modo de color"><button type="button" data-m="riso" aria-pressed="true">Riso</button>'
            '<button type="button" data-m="nocturno" aria-pressed="false">Nocturno</button></div></nav></header>')

JS = r'''
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const R=document.documentElement;
const cssv=n=>getComputedStyle(R).getPropertyValue(n).trim();
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)), lerp=(a,b,t)=>a+(b-a)*t, ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
(()=>{const k='anl-modo-'+R.dataset.key,bs=document.querySelectorAll('.modo button');
const set=m=>{R.dataset.modo=m;bs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===m));dispatchEvent(new Event('modo'))};
let m=null;try{m=localStorage.getItem(k)}catch(e){}set(m||R.dataset.modo);
bs.forEach(b=>b.onclick=()=>{set(b.dataset.m);try{localStorage.setItem(k,b.dataset.m)}catch(e){}})})();
// bucle único; cada animación sólo corre mientras se ve
const LOOP=new Set();let last=performance.now();
function frame(now){const dt=Math.min(.05,(now-last)/1000);last=now;LOOP.forEach(f=>f.vis&&f.tick(dt,now/1000));requestAnimationFrame(frame)}
requestAnimationFrame(frame);
const IO=new IntersectionObserver(es=>es.forEach(e=>{e.target._a&&(e.target._a.vis=e.isIntersecting)}),{rootMargin:'120px'});
function animate(el,tick){const a={vis:false,tick};el._a=a;IO.observe(el);if(!RM)LOOP.add(a);return a}
// ---- ondas en SVG (misma geometría que el kit)
function W(svg,o){
 o=Object.assign({w:1600,h:1000,th:.6,amp:.55,seed:0,speed:.22,acc:4,step:16,bump:0,r:240,cols:{}},o);
 const c=Object.assign({bg:'var(--bg)',p:'var(--p)',s:'var(--s)',mix:'var(--mix)',a:'var(--a)'},o.cols);
 const g=o.gap||Math.max(o.h/6.2,60),th=g*o.th,amp=g*o.amp,wl=o.wl||Math.max(o.w*.62,420),TAU=Math.PI*2;
 svg.setAttribute('viewBox',`0 0 ${o.w} ${o.h}`);svg.setAttribute('preserveAspectRatio','xMidYMid slice');
 const id='k'+Math.random().toString(36).slice(2,8);
 svg.innerHTML=`<rect width="${o.w}" height="${o.h}" fill="${c.bg}"/><g fill="${c.p}"></g><g class="tw" fill="${c.s}"></g><defs><clipPath id="${id}"></clipPath></defs><g clip-path="url(#${id})"><g class="tw" fill="${c.mix}"></g></g><g class="tw ta" fill="${c.a}"></g>`;
 const gs=svg.querySelectorAll('g'),L1=gs[0],L2=gs[1],L3=gs[3],L4=gs[4],CL=svg.querySelector('clipPath');
 const mk=p=>{const e=document.createElementNS('http://www.w3.org/2000/svg','path');p.appendChild(e);return e};
 const rows=[];let k=-2,i=0;
 while(k*g<o.h+g){rows.push({b:k*g,blue:[mk(L1),mk(CL)],pink:i===o.acc?[mk(L4)]:[mk(L2),mk(L3)]});k++;i++}
 const st={t:o.seed*.7,dx:0,dy:0,ak:1,mx:-9e3,my:-9e3,tx:-9e3,ty:-9e3,bk:0,tb:0};
 const fy=(x,b,ph)=>{let y=b+amp*st.ak*Math.sin(x/wl*TAU+ph+st.t);
  if(st.bk>.001){const dx=x-st.mx,dy=b-st.my,gg=Math.exp(-(dx*dx)/(2*o.r*o.r)-(dy*dy)/(2*o.r*o.r*.8));y+=(dy/(Math.abs(dy)+50))*o.bump*st.bk*gg}return y};
 const band=(b,ph)=>{let top='',bot=[];for(let x=-40;x<=o.w+40;x+=o.step){const y=fy(x,b,ph);top+=(top?'L':'M')+x+' '+y.toFixed(1);bot.push(x+' '+(y+th).toFixed(1))}return top+'L'+bot.reverse().join('L')+'Z'};
 const tw=svg.querySelectorAll('.tw');
 function draw(){const tr=`translate(${st.dx.toFixed(1)} ${st.dy.toFixed(1)})`;tw.forEach(e=>e.setAttribute('transform',tr));
  for(const r of rows){const d1=band(r.b,0),d2=band(r.b+g*.42,.42);r.blue.forEach(e=>e.setAttribute('d',d1));r.pink.forEach(e=>e.setAttribute('d',d2))}}
 if(o.bump){const hit=o.hit||svg;hit.addEventListener('pointermove',e=>{const b=svg.getBoundingClientRect(),s=Math.max(b.width/o.w,b.height/o.h);
   st.tx=(e.clientX-b.left-(b.width-o.w*s)/2)/s;st.ty=(e.clientY-b.top-(b.height-o.h*s)/2)/s;if(st.mx<-8e3){st.mx=st.tx;st.my=st.ty}st.tb=1});
  hit.addEventListener('pointerleave',()=>st.tb=0)}
 draw();
 const a=animate(svg,dt=>{st.t+=dt*o.speed;st.mx=lerp(st.mx,st.tx,.12);st.my=lerp(st.my,st.ty,.12);st.bk=lerp(st.bk,st.tb,.06);o.each&&o.each(st,dt);draw()});
 return {st,draw,svg};
}
function countUp(el){const to=el.dataset.n;if(!to)return;const num=parseFloat(to.replace(/\s/g,''));if(RM||isNaN(num))return;
 const fmt=v=>to.includes(' ')?Math.round(v).toLocaleString('es-MX').replace(/,/g,' '):Math.round(v);let done=false;
 new IntersectionObserver((es,ob)=>es.forEach(e=>{if(e.isIntersecting&&!done){done=true;ob.disconnect();const t0=performance.now();
  const f=n=>{const p=clamp((n-t0)/1400);el.querySelectorAll('.v').forEach(s=>s.textContent=fmt(num*ease(p)));if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)}}),{threshold:.6}).observe(el)}
'''

def stat_html(n, d, cls='stat'):
    """El número cuenta hacia arriba; '34–98 MB' y '6 / 6' se quedan fijos."""
    num = n.split(' ')[0]
    if num.replace(' ', '').isdigit():
        inner = f'<span class="v">{esc(num)}</span>'
        return f'<div class="{cls}" data-n="{esc(num)}">{ink2("b", inner)}<span class="d">{esc(d)}</span></div>'
    return f'<div class="{cls}">{ink2("b", esc(n))}<span class="d">{esc(d)}</span></div>'

def prod_link(p, cls='pill'):
    return (f'<a class="{cls}" href="{p["link"][1]}" rel="noopener">{p["link"][0]} <span aria-hidden="true">→</span></a>' if p['link']
            else f'<span class="{cls} soon">Muy pronto</span>')

ABOUT = 'Almost Normal Labs es un estudio pequeño e independiente. Diseñamos, programamos e investigamos con calma y a la vista de todos.'
LAB = [('Juego', 'El Impostor Mexa', 'Un juego de fiesta para un solo celular, con palabras bien mexicanas.', 'https://erickxsan.github.io/impostor-mexa/'),
       ('Colaboración', 'Problemas abiertos', 'Pruebas formales enviadas a un registro colaborativo de problemas matemáticos abiertos.', 'https://github.com/lefttosolve2/open-math-agents')]
FOOT_LINKS = '<a href="https://github.com/almost-normal-labs">GitHub</a><a href="https://usehibi.pages.dev/">hibi.</a><a href="https://github.com/almost-normal-labs/mori">mori.</a>'

# ================================================================== A · IMPRENTA
def version_a():
    css = r'''
.cur{position:fixed;left:0;top:0;width:34px;height:34px;margin:-17px 0 0 -17px;pointer-events:none;z-index:60;color:var(--ink);mix-blend-mode:difference;display:none}
:root[data-modo=riso] .cur{color:#fff}
@media(pointer:fine){.cur{display:block}}
/* portada impresa en pasadas */
.press{height:300vh;position:relative}
.press-in{position:sticky;top:0;height:100svh;overflow:hidden;display:flex;align-items:flex-end;padding:110px var(--pad) var(--pad)}
.press-in>.waves{position:absolute;inset:0;width:100%;height:100%}
.crop{position:absolute;width:40px;height:40px;border-color:var(--ink);border-style:solid;border-width:0;opacity:.8}
.crop.tl{top:84px;left:calc(var(--pad) - 14px);border-top-width:2px;border-left-width:2px}
.crop.tr{top:84px;right:calc(var(--pad) - 14px);border-top-width:2px;border-right-width:2px}
.crop.bl{bottom:14px;left:calc(var(--pad) - 14px);border-bottom-width:2px;border-left-width:2px}
.crop.br{bottom:14px;right:calc(var(--pad) - 14px);border-bottom-width:2px;border-right-width:2px}
.press-box{position:relative;background:var(--bg);padding:clamp(22px,3vw,44px);max-width:min(1000px,100%);transition:background .5s}
.press h1{font-size:clamp(44px,7.4vw,128px);line-height:.9;letter-spacing:-.05em;font-weight:840}
.press h1 .l1{animation:wipe 1.1s cubic-bezier(.6,0,.2,1) .15s both}
@keyframes wipe{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
.press h1 .l2{opacity:var(--p2,0)}
.press-box p{margin-top:22px;font-size:clamp(17px,1.5vw,21px);max-width:44ch;font-weight:560}
.hud{position:absolute;top:96px;right:var(--pad);background:var(--bg);padding:14px 16px;border-radius:14px;font-size:13px;font-weight:750;display:grid;gap:8px;min-width:210px;transition:background .5s}
.hud div{display:flex;align-items:center;gap:10px;opacity:.35;transition:opacity .3s}
.hud div.on{opacity:1}
.hud i{width:16px;height:16px;border-radius:4px;display:block}
.hud .tit{opacity:.6;letter-spacing:.14em;text-transform:uppercase;font-size:11px}
.hint{position:absolute;left:50%;bottom:22px;transform:translateX(-50%);font-size:13px;font-weight:750;letter-spacing:.14em;text-transform:uppercase;background:var(--bg);padding:8px 14px;border-radius:99px;animation:bob 1.8s ease-in-out infinite;transition:opacity .3s}
@keyframes bob{50%{transform:translate(-50%,6px)}}
/* marquesina */
.tape{background:var(--ink);color:var(--bg);overflow:hidden;padding:18px 0;transition:background .5s,color .5s}
.tape .mq{display:flex;gap:28px;align-items:center;width:max-content;animation:mq 36s linear infinite;font-size:clamp(22px,2.4vw,34px);font-weight:780;white-space:nowrap}
.tape .mark{height:22px;width:auto}
@keyframes mq{to{transform:translateX(-50%)}}
/* manifiesto: las palabras se imprimen al llegar */
.manifest{padding:clamp(90px,14vw,220px) var(--pad);max-width:1500px}
.manifest p{font-size:clamp(34px,5vw,80px);line-height:1.04;letter-spacing:-.04em;font-weight:780}
.manifest .w{display:inline-block;opacity:.12;transition:opacity .5s,color .5s}
.manifest .w.on{opacity:1}
.manifest .w.hl{background:linear-gradient(var(--s),var(--s)) no-repeat 0 55%/0% 78%;transition:opacity .5s,background-size .8s .2s;color:inherit}
.manifest .w.hl.on{background-size:100% 78%}
.manifest .w.hl2{background-image:linear-gradient(var(--a),var(--a))}
/* productos en horizontal */
.hs{height:340vh;position:relative}
.hs-in{position:sticky;top:0;height:100svh;overflow:hidden}
.track{display:flex;height:100%;width:300vw;will-change:transform}
.panel{width:100vw;height:100%;background:var(--pbg);color:var(--pfg);display:grid;grid-template-columns:1.05fr 1fr;gap:clamp(24px,4vw,64px);align-items:center;padding:90px var(--pad) 40px;transition:background .5s,color .5s}
.pname{font-size:clamp(110px,19vw,330px);line-height:.8;letter-spacing:-.065em;font-weight:860;display:grid;margin:0 0 28px}
.pname>span{grid-area:1/1}
.pname .o{color:transparent;-webkit-text-stroke:2px currentColor;transform:translate(var(--sx,0),var(--sy,0))}
.plead{font-size:clamp(24px,2.6vw,38px);line-height:1.1;letter-spacing:-.025em;font-weight:780;margin-bottom:14px;max-width:20ch}
.pbody{max-width:44ch;opacity:.92;margin-bottom:28px}
.pill{display:inline-flex;gap:10px;background:var(--pfg);color:var(--pbg);text-decoration:none;font-weight:780;padding:15px 24px;border-radius:999px;transition:transform .2s}
.pill:hover{transform:translateY(-2px)}
.pill.soon{background:none;color:inherit;border:2px solid currentColor;padding:12px 22px}
.part{border-radius:26px;overflow:hidden;height:min(72vh,620px)}
.part svg{width:100%;height:100%}
.pnum{position:absolute;top:96px;right:var(--pad);font-weight:800;font-size:14px;letter-spacing:.14em}
.hs .prog{position:absolute;left:var(--pad);right:var(--pad);bottom:18px;height:4px;background:color-mix(in srgb,var(--bg) 30%,transparent);border-radius:9px;overflow:hidden;z-index:2}
.hs .prog i{display:block;height:100%;width:100%;background:var(--a);transform-origin:left;transform:scaleX(var(--hp,0))}
/* cifras */
.sec{padding:clamp(90px,11vw,170px) var(--pad) 0}
.sec h2{font-size:clamp(46px,7.4vw,124px);line-height:.9;letter-spacing:-.05em;font-weight:840}
.head{display:flex;justify-content:space-between;align-items:end;gap:24px;flex-wrap:wrap;margin-bottom:clamp(40px,5vw,70px)}
.head p{max-width:34ch;font-weight:560}
.stats{display:grid;grid-template-columns:repeat(4,1fr);border-top:2px solid var(--ink)}
.stat{padding:30px 22px 36px;border-right:1px solid var(--line)}
.stat:first-child{padding-left:0}.stat:last-child{border-right:0}
.stat b{font-size:clamp(46px,5.6vw,96px);line-height:.95;letter-spacing:-.05em;font-weight:840;margin-bottom:14px;white-space:nowrap}
.stat .d{display:block;font-size:16px;max-width:22ch;font-weight:560}
.res{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(24px,4vw,64px);padding:40px 0;border-top:1px solid var(--line);align-items:center}
.res:first-of-type{margin-top:clamp(50px,6vw,90px)}
.rart{border-radius:20px;overflow:hidden;aspect-ratio:10/7;cursor:none}
.rart svg{width:100%;height:100%}
.res h3{font-size:clamp(30px,3.6vw,56px);letter-spacing:-.04em;line-height:1;margin-bottom:16px;font-weight:820}
.res p{max-width:52ch;margin-bottom:18px}
.res a{font-weight:760}
/* la regla, con la segunda tinta en tus manos */
.rule{position:relative;margin-top:clamp(90px,11vw,170px);height:min(100svh,980px);display:grid;place-items:center;overflow:hidden;cursor:none}
.rule>.waves{position:absolute;inset:0;width:100%;height:100%}
.rule-box{position:relative;background:var(--bg);padding:clamp(28px,5vw,70px);text-align:center;display:grid;justify-items:center;gap:24px;transition:background .5s;pointer-events:none}
.rule-box .sym{width:clamp(150px,20vw,260px);height:auto;overflow:visible}
.rule-box .pk{transition:transform .25s ease-out}
.rule-box p{font-size:clamp(34px,5vw,82px);line-height:.96;letter-spacing:-.045em;font-weight:840}
.rule-box small{font-size:14px;font-weight:700;opacity:.6;letter-spacing:.06em}
/* nosotros */
.about{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,6vw,96px)}
.big{font-size:clamp(26px,2.8vw,42px);line-height:1.15;letter-spacing:-.025em;font-weight:720;margin-bottom:36px}
.person{display:flex;align-items:center;gap:16px}.person span{display:block;opacity:.7;font-size:16px}
.av{width:68px;height:68px;border-radius:50%;overflow:hidden;flex:none}.av svg{width:100%;height:100%}
.prin{list-style:none;margin:0;padding:0}
.prin li{display:grid;grid-template-columns:64px 1fr;gap:12px;padding:22px 0;border-top:1px solid var(--line)}
.prin li>b{font-size:15px;font-weight:800;color:var(--p)}
.prin h3{margin-bottom:4px;font-size:24px;letter-spacing:-.02em}
.prin p{opacity:.85}
.lab{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.lab a{display:block;text-decoration:none;border:2px solid var(--ink);border-radius:20px;padding:32px;position:relative;transition:transform .2s,box-shadow .2s}
.lab a:hover{transform:translate(-5px,-5px);box-shadow:5px 5px 0 var(--p),10px 10px 0 var(--s)}
.lab h3{font-size:clamp(28px,3vw,44px);letter-spacing:-.035em;margin-bottom:10px;line-height:1}
.lab .go{position:absolute;top:28px;right:30px;font-size:26px;font-weight:800}
footer{margin-top:clamp(100px,12vw,180px);background:var(--ink);color:var(--bg);padding:clamp(56px,7vw,96px) var(--pad) 36px;transition:background .5s,color .5s}
.foot-word{width:100%;height:auto;margin-bottom:clamp(40px,6vw,80px)}
.frow{display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;font-weight:650;font-size:16px}
.frow nav{display:flex;gap:22px}.fmeta{display:flex;align-items:center;gap:16px}
@media(max-width:900px){
 .hud,.hint{display:none}
 .hs{height:auto}.hs-in{position:static;height:auto}.track{width:auto;flex-direction:column;transform:none!important}
 .panel{width:auto;grid-template-columns:1fr;padding:80px var(--pad)}.part{height:auto;aspect-ratio:1}.pnum,.hs .prog{display:none}
 .res,.about,.lab{grid-template-columns:1fr}.stats{grid-template-columns:1fr 1fr}.stat:nth-child(2){border-right:0}.stat:nth-child(3){padding-left:0}
 .rart,.rule{cursor:auto}
}
'''
    words = 'Nos gusta lo |casi normal|: lo que parece común hasta que lo miras con cuidado y lo |mides bien|.'
    man, hl = '', 0
    for k, chunk in enumerate(words.split('|')):
        if k % 2:
            hl += 1
            man += f'<span class="w hl{"2" if hl == 2 else ""}">{esc(chunk)}</span>'
        else:
            man += ''.join(f'<span class="w">{esc(w)}</span> ' for w in chunk.split(' ') if w)
    mq = ''.join(f'<span>{esc(m)}</span>{mark(22, False)}' for m in MARQUEE)
    PC = [dict(bg='var(--p)', p='#FFFFFF', s='var(--a)', mix='#FFFFFF', a='var(--s)'),
          dict(bg='var(--s)', p='#17123F', s='#FFFFFF', mix='#17123F', a='var(--a)'),
          dict(bg='var(--ink)', p='var(--p)', s='var(--s)', mix='var(--mix)', a='var(--a)')]
    panels = ''
    for i, p in enumerate(PRODUCTS):
        panels += f'''<div class="panel" style="--pbg:{p['bg']};--pfg:{p['fg']}"><span class="pnum">{i + 1:02} / 03</span>
 <div><p class="eyebrow">{esc(p['area'])}</p><h3 class="pname"><span>{esc(p['name'])}</span><span class="o" aria-hidden="true">{esc(p['name'])}</span></h3>
 <p class="plead">{esc(p['lead'])}</p><p class="pbody">{esc(p['body'])}</p>{prod_link(p)}</div>
 <div class="part"><svg class="pw" data-i="{i}" aria-hidden="true"></svg></div></div>'''
    stats = ''.join(stat_html(n, d) for n, d in STATS)
    res = ''.join(f'''<article class="res"><div class="rart"><svg class="rw" data-seed="{seed}" data-thin="{1 if seed == 2 else 0}" aria-hidden="true"></svg></div>
 <div><p class="eyebrow">{tag}</p><h3>{esc(title)}</h3><p>{esc(body)}</p>{f'<a href="{l[1]}" rel="noopener">{l[0]} →</a>' if l else ''}</div></article>'''
                  for tag, title, body, l, seed in RESEARCH)
    prin = ''.join(f'<li><b>{i + 1:02}</b><div><h3>{esc(a)}</h3><p>{esc(b)}</p></div></li>' for i, (a, b) in enumerate(PRINCIPLES))
    lab = ''.join(f'<a href="{u}" rel="noopener"><span class="go">↗</span><p class="eyebrow">{e}</p><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' for e, t, d, u in LAB)

    body = f'''{bar('A')}
<svg class="cur" viewBox="-20 -20 40 40" aria-hidden="true"><circle r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M-19 0H19M0 -19V19" stroke="currentColor" stroke-width="2"/></svg>
<main>
<section class="press" aria-label="Portada">
 <div class="press-in">
  <svg class="waves" id="heroW" aria-hidden="true"></svg>
  <span class="crop tl"></span><span class="crop tr"></span><span class="crop bl"></span><span class="crop br"></span>
  <div class="hud" aria-hidden="true"><span class="tit">En prensa</span>
   <div id="hp1" class="on"><i style="background:var(--p)"></i>Pasada 1 · Cobalto</div>
   <div id="hp2"><i style="background:var(--s)"></i>Pasada 2 · Rosa</div>
   <div id="hp3"><i style="background:var(--mix)"></i>Cruce</div>
   <div id="hp4"><i style="background:var(--a)"></i>Pasada 3 · Amarillo</div></div>
  <div class="press-box">{ink2('h1', 'Herramientas tranquilas. Ciencia abierta.')}
   <p>Somos un estudio independiente en México. Hacemos apps pequeñas para el día a día y publicamos todo lo que investigamos.</p></div>
  <span class="hint" id="hint">Baja para imprimir ↓</span>
 </div>
</section>
<div class="tape" aria-hidden="true"><div class="mq">{mq}{mq}</div></div>
<section class="manifest"><p id="man">{man}</p></section>
<section class="hs" id="productos" aria-label="Productos"><div class="hs-in"><div class="track">{panels}</div><span class="prog"><i></i></span></div></section>
<section class="sec" id="investigacion">
 <div class="head"><h2>Investigación<br>abierta</h2><p>Código, modelos y datos publicados para que cualquiera pueda revisarlos, repetirlos o mejorarlos.</p></div>
 <div class="stats">{stats}</div>{res}
</section>
<section class="rule" id="regla" aria-label="La regla de la marca">
 <svg class="waves" id="ruleW" aria-hidden="true"></svg>
 <div class="rule-box">{symbol_live()}<p>Todo es regular<br>salvo una cosa.</p><small>Mueve el cursor: tú controlas la segunda tinta.</small></div>
</section>
<section class="sec" id="nosotros"><div class="about">
 <div><p class="eyebrow">Nosotros</p><p class="big">{ABOUT}</p>
  <div class="person"><div class="av"><svg class="avw" aria-hidden="true"></svg></div><div><b>Erick Sandoval Flores</b><span>Diseño, desarrollo e investigación</span></div></div></div>
 <ul class="prin">{prin}</ul></div></section>
<section class="sec"><p class="eyebrow">Del laboratorio</p><div class="lab">{lab}</div></section>
</main>
<footer>{logo(100, True, 'foot-word', 'var(--bg)')}
 <div class="frow"><nav>{FOOT_LINKS}</nav><div class="fmeta">{colorbar_html()}{REG}<span>Estudio independiente · México · 2026</span></div></div></footer>
<script>{JS}
// cursor de registro
const cur=document.querySelector('.cur');addEventListener('pointermove',e=>{{cur.style.transform=`translate(${{e.clientX}}px,${{e.clientY}}px)`}});
// portada: cada pasada entra con el scroll
const press=document.querySelector('.press'),h1=press.querySelector('h1'),hint=document.getElementById('hint');
const hero=W(document.getElementById('heroW'),{{bump:110,r:260,hit:press}});
const ta=hero.svg.querySelectorAll('.tw:not(.ta)'),tA=hero.svg.querySelector('.ta');
function pressScroll(){{const b=press.getBoundingClientRect(),p=clamp(-b.top/(b.height-innerHeight));
 const p2=ease(clamp((p-.18)/.42)),p3=ease(clamp((p-.62)/.25));
 hero.st.dx=lerp(-150,0,p2);hero.st.dy=lerp(-220,0,p2);ta.forEach(e=>e.style.opacity=p2);tA.style.opacity=p3;
 h1.style.setProperty('--p2',p2);h1.style.setProperty('--dx',lerp(.6,.03,p2)+'em');h1.style.setProperty('--dy',lerp(-.4,.05,p2)+'em');
 ['hp1','hp2','hp3','hp4'].forEach((id,i)=>document.getElementById(id).classList.toggle('on',[1,p2>.05,p2>.95,p3>.05][i]));
 hint.style.opacity=p>.9?0:1;hero.draw()}}
// manifiesto
const ws=[...document.querySelectorAll('#man .w')];
function manScroll(){{const b=document.getElementById('man').getBoundingClientRect(),p=clamp((innerHeight*.85-b.top)/(b.height+innerHeight*.35));
 const n=Math.round(p*ws.length);ws.forEach((w,i)=>w.classList.toggle('on',i<n))}}
// productos en horizontal; el contorno entra en registro al centrarse
const hs=document.querySelector('.hs'),track=hs.querySelector('.track'),wide=matchMedia('(min-width:901px)');
const PC={json_dumps(PC)};
document.querySelectorAll('.pw').forEach(s=>W(s,{{w:800,h:800,th:.16,cols:PC[s.dataset.i],seed:+s.dataset.i+1,speed:.35,bump:70,r:140,hit:s.parentNode}}));
function hsScroll(){{const ps=hs.querySelectorAll('.panel');if(!wide.matches){{ps.forEach(e=>{{e.style.setProperty('--sx','.03em');e.style.setProperty('--sy','.04em')}});return}}
 const b=hs.getBoundingClientRect(),p=clamp(-b.top/(b.height-innerHeight));track.style.transform=`translateX(${{-p*200}}vw)`;hs.style.setProperty('--hp',p);
 ps.forEach((e,i)=>{{const d=(p*2-i);e.style.setProperty('--sx',(d*.25+.03)+'em');e.style.setProperty('--sy',(Math.abs(d)*.18+.04)+'em')}})}}
// cifras: los números se imprimen en registro
const stEls=[...document.querySelectorAll('.stat')];stEls.forEach(countUp);
function statScroll(){{stEls.forEach(e=>{{const b=e.getBoundingClientRect(),p=clamp((innerHeight-b.top)/(innerHeight*.55));const x=e.querySelector('.ink2');x.style.setProperty('--dx',lerp(.3,.03,ease(p))+'em');x.style.setProperty('--dy',lerp(-.25,.05,ease(p))+'em')}})}}
document.querySelectorAll('.rw').forEach(s=>W(s,{{w:600,h:420,seed:+s.dataset.seed,th:s.dataset.thin==1?.16:.6,bump:80,r:110,hit:s.parentNode,speed:.3}}));
W(document.querySelector('.avw'),{{w:200,h:200,seed:1,speed:.4}});
// la regla: la segunda tinta sigue al cursor
const rule=document.getElementById('regla'),rsym=rule.querySelector('.sym');
W(document.getElementById('ruleW'),{{seed:3,bump:120,r:260,hit:rule}});
rule.addEventListener('pointermove',e=>{{const b=rsym.getBoundingClientRect(),dx=(e.clientX-b.left-b.width/2)/b.width,dy=(e.clientY-b.top-b.height/2)/b.height;
 rsym.style.setProperty('--ox',clamp(7+dx*22,-30,44));rsym.style.setProperty('--oy',clamp(18+dy*22,-20,56))}});
rule.addEventListener('pointerleave',()=>{{rsym.style.setProperty('--ox',7);rsym.style.setProperty('--oy',18)}});
const onS=()=>{{pressScroll();manScroll();hsScroll();statScroll()}};addEventListener('scroll',onS,{{passive:true}});addEventListener('resize',onS);onS();
</script>
</body></html>'''
    return head('Almost Normal Labs · A · Imprenta', 'a', css) + body

# ================================================================== B · FRECUENCIA
def version_b():
    css = r'''
:root{--scr:#17123F}:root[data-modo=nocturno]{--scr:#0B0A26}
.field{position:relative;height:100svh;min-height:600px;overflow:hidden;cursor:crosshair}
.field canvas{position:absolute;inset:0;width:100%;height:100%}
.field .txt{position:absolute;left:var(--pad);bottom:var(--pad);right:var(--pad);pointer-events:none}
.strip{font-size:clamp(48px,8.4vw,144px);line-height:1.02;letter-spacing:-.05em;font-weight:840}
.strip span{background:var(--bg);box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:0 .14em;transition:background .5s}
.strip em{font-style:normal;color:var(--p)}
.field .sub{display:inline-block;margin-top:18px;background:var(--bg);padding:12px 16px;font-weight:600;max-width:46ch;transition:background .5s}
.tip{position:absolute;top:96px;right:var(--pad);background:var(--bg);font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:800;padding:9px 14px;border-radius:99px;transition:background .5s}
.tip i{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--s);margin-right:8px;animation:pulse 1.2s infinite}
@keyframes pulse{50%{opacity:.2}}
/* señal: el símbolo se separa y vuelve a cruzar */
.signal{height:360vh;position:relative}
.signal-in{position:sticky;top:0;height:100svh;display:grid;grid-template-columns:1.1fr 1fr;align-items:center;gap:clamp(20px,4vw,60px);padding:90px var(--pad) 40px;overflow:hidden}
.signal .sym{width:100%;max-height:70vh;overflow:visible}
.says{position:relative;height:min(60vh,520px)}
.say{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;opacity:0;transform:translateY(30px);transition:opacity .5s,transform .5s}
.say.on{opacity:1;transform:none}
.say b{font-size:clamp(56px,8vw,140px);line-height:.9;letter-spacing:-.055em;font-weight:860}
.say p{font-size:clamp(18px,1.6vw,22px);max-width:34ch;margin-top:20px;font-weight:560}
.say .n{font-size:13px;letter-spacing:.18em;font-weight:800;margin-bottom:16px;color:var(--p)}
.meter{position:absolute;left:var(--pad);right:var(--pad);bottom:22px;display:flex;gap:6px}
.meter i{flex:1;height:4px;background:var(--line);border-radius:4px;overflow:hidden}
.meter i b{display:block;height:100%;background:var(--ink);transform-origin:left;transform:scaleX(var(--f,0))}
/* productos con su propia señal */
.prod{display:grid;grid-template-columns:1fr 1.15fr;gap:clamp(24px,5vw,80px);align-items:center;padding:clamp(70px,9vw,140px) var(--pad);border-top:1px solid var(--line)}
.prod:nth-child(even){grid-template-columns:1.15fr 1fr}.prod:nth-child(even)>.viz{order:-1}
.pname{font-size:clamp(96px,14vw,240px);line-height:.82;letter-spacing:-.065em;font-weight:860;margin:0 0 22px}
.plead{font-size:clamp(24px,2.6vw,38px);line-height:1.1;letter-spacing:-.025em;font-weight:780;margin-bottom:14px;max-width:20ch}
.pbody{max-width:44ch;opacity:.9;margin-bottom:28px}
.pill{display:inline-flex;gap:10px;background:var(--ink);color:var(--bg);text-decoration:none;font-weight:780;padding:15px 24px;border-radius:999px;transition:transform .2s}
.pill:hover{transform:translateY(-2px)}.pill.soon{background:none;color:inherit;border:2px solid currentColor;padding:12px 22px}
.viz{position:relative;border-radius:26px;overflow:hidden;aspect-ratio:5/4;background:var(--vb);transition:background .5s}
.viz canvas{position:absolute;inset:0;width:100%;height:100%}
.viz .cap{position:absolute;left:18px;bottom:16px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:800;color:var(--vf);display:flex;gap:10px;align-items:center}
.viz .cap i{width:8px;height:8px;border-radius:50%;background:currentColor;animation:pulse 1.2s infinite}
.cal{position:absolute;inset:12% 10% 18%;display:grid;grid-template-columns:repeat(7,1fr);gap:clamp(6px,1.2vw,14px)}
.cal span{border-radius:50%;aspect-ratio:1;background:color-mix(in srgb,#fff 22%,transparent);transform:scale(.55);transition:transform .45s cubic-bezier(.3,1.6,.5,1),background .3s}
.cal span.on{transform:scale(1);background:#fff}.cal span.x{background:var(--s);transform:scale(1)}.cal span.u{background:var(--a);transform:scale(1)}
/* investigación: tres osciloscopios */
.sec{padding:clamp(90px,11vw,170px) var(--pad) 0}
.sec h2{font-size:clamp(46px,7.4vw,124px);line-height:.9;letter-spacing:-.05em;font-weight:840}
.head{display:flex;justify-content:space-between;align-items:end;gap:24px;flex-wrap:wrap;margin-bottom:clamp(40px,5vw,70px)}
.head p{max-width:34ch;font-weight:560}
.scopes{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.scope{border:2px solid var(--ink);border-radius:22px;overflow:hidden;display:flex;flex-direction:column}
.scope .screen{position:relative;aspect-ratio:1;background:var(--scr);transition:background .5s}
.scope canvas{position:absolute;inset:0;width:100%;height:100%}
.scope .lbl{position:absolute;top:14px;left:16px;color:#F3F0FF;font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:800}
.scope .body{padding:24px 24px 28px;display:flex;flex-direction:column;gap:12px;flex:1}
.scope h3{font-size:clamp(26px,2.4vw,36px);letter-spacing:-.035em;line-height:1}
.scope p{font-size:16px}.scope a{font-weight:760;margin-top:auto}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:16px}
.stat{background:var(--p);color:#fff;border-radius:22px;padding:28px 24px 30px;transition:background .5s}
.stat:nth-child(2){background:var(--s);color:#17123F}.stat:nth-child(3){background:var(--a);color:#17123F}.stat:nth-child(4){background:var(--mix);color:var(--bg)}
.stat .ink2 .l1,.stat .ink2 .l2{color:inherit;mix-blend-mode:normal}.stat .ink2 .l2{display:none}
.stat b{font-size:clamp(44px,5vw,84px);line-height:.95;letter-spacing:-.05em;font-weight:840;margin-bottom:12px;white-space:nowrap}
.stat .d{font-size:16px;font-weight:600;display:block;max-width:22ch}
.about{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,6vw,96px)}
.big{font-size:clamp(26px,2.8vw,42px);line-height:1.15;letter-spacing:-.025em;font-weight:720;margin-bottom:36px}
.person{display:flex;align-items:center;gap:16px}.person span{display:block;opacity:.7;font-size:16px}
.prin{list-style:none;margin:0;padding:0;counter-reset:p}
.prin li{padding:20px 0;border-top:1px solid var(--line);display:grid;grid-template-columns:auto 1fr;gap:18px;align-items:start}
.prin canvas{width:64px;height:28px;margin-top:4px}
.prin h3{margin-bottom:4px;font-size:24px;letter-spacing:-.02em}.prin p{opacity:.85}
.lab{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.lab a{display:block;text-decoration:none;background:var(--ink);color:var(--bg);border-radius:22px;padding:32px;position:relative;overflow:hidden;transition:transform .25s}
.lab a:hover{transform:translateY(-4px)}
.lab h3{font-size:clamp(28px,3vw,44px);letter-spacing:-.035em;margin-bottom:10px;line-height:1}
.lab .go{position:absolute;top:28px;right:30px;font-size:26px;font-weight:800}
footer{margin-top:clamp(100px,12vw,180px);position:relative;overflow:hidden;color:var(--bg);background:var(--ink);transition:background .5s,color .5s}
footer canvas{position:absolute;inset:0;width:100%;height:100%;opacity:.9}
.fin{position:relative;padding:clamp(56px,7vw,96px) var(--pad) 36px}
.foot-word{width:100%;height:auto;margin-bottom:clamp(40px,6vw,80px)}
.frow{display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;font-weight:650;font-size:16px}
.frow nav{display:flex;gap:22px}.fmeta{display:flex;align-items:center;gap:16px}
@media(max-width:900px){
 .signal{height:auto}.signal-in{position:static;height:auto;grid-template-columns:1fr}.says{height:auto}.say{position:static;opacity:1;transform:none;margin-bottom:48px}.meter{display:none}
 .prod,.prod:nth-child(even){grid-template-columns:1fr}.prod:nth-child(even)>.viz{order:0}
 .scopes{grid-template-columns:1fr}.stats{grid-template-columns:1fr}.about,.lab{grid-template-columns:1fr}.tip{display:none}
}
'''
    VIZ = [('hibi', 'var(--p)', '#fff', 'Asistencia · en vivo'), ('zen', 'var(--s)', '#17123F', 'Gasto del mes · en calma'), ('mori', 'var(--scr)', '#F3F0FF', 'Escuchando · espectrograma')]
    prods = ''
    for p, (k, vb, vf, cap) in zip(PRODUCTS, VIZ):
        inner = '<div class="cal" aria-hidden="true">' + '<span></span>' * 35 + '</div>' if k == 'hibi' else f'<canvas data-k="{k}"></canvas>'
        prods += f'''<article class="prod" id="{k}"><div><p class="eyebrow">{esc(p['area'])}</p>{ink2('h3', esc(p['name']), 'pname')}
 <p class="plead">{esc(p['lead'])}</p><p class="pbody">{esc(p['body'])}</p>{prod_link(p)}</div>
 <div class="viz" style="--vb:{vb};--vf:{vf}">{inner}<span class="cap"><i></i>{cap}</span></div></article>'''
    SC = ['canto', 'pm', 'pascal']
    SL = ['Oscilograma · canto', 'Partículas · PM₂.₅', 'Triángulo de Pascal mód 7']
    scopes = ''.join(f'''<article class="scope"><div class="screen"><canvas data-k="{k}"></canvas><span class="lbl">{lb}</span></div>
 <div class="body"><p class="eyebrow" style="margin:0">{tag}</p><h3>{esc(title)}</h3><p>{esc(body)}</p>{f'<a href="{l[1]}" rel="noopener">{l[0]} →</a>' if l else ''}</div></article>'''
                     for (tag, title, body, l, _), k, lb in zip(RESEARCH, SC, SL))
    stats = ''.join(stat_html(n, d) for n, d in STATS)
    prin = ''.join(f'<li><canvas data-i="{i}"></canvas><div><h3>{esc(a)}</h3><p>{esc(b)}</p></div></li>' for i, (a, b) in enumerate(PRINCIPLES))
    lab = ''.join(f'<a href="{u}" rel="noopener"><span class="go">↗</span><p class="eyebrow">{e}</p><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' for e, t, d, u in LAB)
    SAYS = [('01', 'Dos tintas.', 'Cobalto y rosa. Una para las herramientas, otra para la ciencia. Casi nunca van solas.'),
            ('02', 'Un cruce.', 'Donde se encuentran sale un tercer color que ninguna de las dos tiene. Ahí trabajamos.'),
            ('03', 'Casi normal.', 'Fuera de registro a propósito: lo justo para que se note que hubo una mano detrás.')]
    says = ''.join(f'<div class="say"><span class="n">{n}</span><b>{t}</b><p>{d}</p></div>' for n, t, d in SAYS)

    body = f'''{bar('B')}
<main>
<section class="field" id="field" aria-label="Portada">
 <canvas id="fieldC" aria-hidden="true"></canvas>
 <span class="tip"><i></i>Haz clic: emite una onda</span>
 <div class="txt"><h1 class="strip"><span>Escuchamos lo</span><br><span><em>casi normal.</em></span></h1>
  <p class="sub">Estudio independiente en México. Apps tranquilas para el día a día e investigación abierta en IA, física y matemáticas.</p></div>
</section>
<section class="signal" id="signal" aria-label="La marca">
 <div class="signal-in">{symbol_live()}<div class="says">{says}</div>
  <div class="meter" aria-hidden="true"><i><b></b></i><i><b></b></i><i><b></b></i></div></div>
</section>
<div id="productos">{prods}</div>
<section class="sec" id="investigacion">
 <div class="head"><h2>Señales<br>abiertas</h2><p>Código, modelos y datos publicados para que cualquiera pueda revisarlos, repetirlos o mejorarlos.</p></div>
 <div class="scopes">{scopes}</div><div class="stats">{stats}</div>
</section>
<section class="sec" id="nosotros"><div class="about">
 <div><p class="eyebrow">Nosotros</p><p class="big">{ABOUT}</p>
  <div class="person"><div><b>Erick Sandoval Flores</b><span>Diseño, desarrollo e investigación</span></div></div></div>
 <ul class="prin">{prin}</ul></div></section>
<section class="sec"><p class="eyebrow">Del laboratorio</p><div class="lab">{lab}</div></section>
</main>
<footer><canvas id="footC" aria-hidden="true"></canvas><div class="fin">{logo(100, True, 'foot-word', 'var(--bg)')}
 <div class="frow"><nav>{FOOT_LINKS}</nav><div class="fmeta">{colorbar_html()}{REG}<span>Estudio independiente · México · 2026</span></div></div></div></footer>
<script>{JS}
let C={{}};const pal=()=>{{C={{bg:cssv('--bg'),ink:cssv('--ink'),p:cssv('--p'),s:cssv('--s'),a:cssv('--a'),mix:cssv('--mix'),scr:cssv('--scr'),dark:R.dataset.modo==='nocturno'}}}};pal();addEventListener('modo',()=>{{pal();redraw.forEach(f=>f())}});
const redraw=[];
function cv(c){{const x=c.getContext('2d');const fit=()=>{{const d=Math.min(2,devicePixelRatio||1),b=c.getBoundingClientRect();c.width=Math.max(1,b.width*d);c.height=Math.max(1,b.height*d);x.setTransform(d,0,0,d,0,0);c.W=b.width;c.H=b.height}};fit();new ResizeObserver(fit).observe(c);return x}}
// ---- campo de ondas: tintas que se mezclan de verdad (multiply / screen)
(()=>{{const c=document.getElementById('fieldC'),x=cv(c),f=document.getElementById('field');const rip=[];let mx=-1e4,my=-1e4,tx=-1e4,ty=-1e4,t=0;
 f.addEventListener('pointermove',e=>{{const b=c.getBoundingClientRect();tx=e.clientX-b.left;ty=e.clientY-b.top;if(mx<-9e3){{mx=tx;my=ty}}}});
 f.addEventListener('pointerleave',()=>{{tx=ty=-1e4}});
 f.addEventListener('pointerdown',e=>{{const b=c.getBoundingClientRect();rip.push({{x:e.clientX-b.left,y:e.clientY-b.top,t:t}});if(rip.length>6)rip.shift()}});
 const draw=()=>{{const W=c.W,H=c.H,n=Math.round(clamp(H/34,14,30)),gap=H/n,lw=gap*.48,A=gap*1.05;
  x.globalCompositeOperation='source-over';x.fillStyle=C.bg;x.fillRect(0,0,W,H);x.globalCompositeOperation=C.dark?'screen':'multiply';x.lineWidth=lw;x.lineCap='round';
  for(let i=-1;i<n+1;i++){{const b=(i+.5)*gap;x.strokeStyle=i===Math.floor(n*.62)?C.a:(i%2?C.s:C.p);x.beginPath();
   for(let X=-20;X<=W+20;X+=12){{let y=b+A*Math.sin(X/Math.max(W*.55,380)*6.283+t*.6+i*.5)*(.6+.4*Math.sin(t*.3+i*.21));
    const dx=X-mx,dy=b-my;if(mx>-9e3){{const g=Math.exp(-(dx*dx+dy*dy)/(2*170*170));y+=dy/(Math.abs(dy)+30)*90*g}}
    for(const r of rip){{const age=t-r.t,R=age*520,dd=Math.hypot(X-r.x,b-r.y),k=Math.exp(-((dd-R)**2)/(2*40*40))*Math.exp(-age*1.1);y+=Math.sin((dd-R)/16)*46*k}}
    X<=-20?x.moveTo(X,y):x.lineTo(X,y)}}x.stroke()}}}};
 redraw.push(draw);draw();
 animate(c,dt=>{{t+=dt;mx=lerp(mx,tx<-9e3?mx:tx,.1);my=lerp(my,ty<-9e3?my:ty,.1);if(tx<-9e3&&mx>-9e3){{my-=dt*0}}draw();while(rip.length&&t-rip[0].t>4)rip.shift()}})}})();
// ---- señal: las dos tintas se separan y se vuelven a cruzar
const sig=document.getElementById('signal'),sym=sig.querySelector('.sym'),says=[...sig.querySelectorAll('.say')],bars=[...sig.querySelectorAll('.meter b')];
function sigScroll(){{if(!matchMedia('(min-width:901px)').matches){{sym.style.setProperty('--ox',7);sym.style.setProperty('--oy',18);return}}
 const b=sig.getBoundingClientRect(),p=clamp(-b.top/(b.height-innerHeight)),k=Math.min(2,Math.floor(p*3));
 says.forEach((s,i)=>s.classList.toggle('on',i===k));bars.forEach((e,i)=>e.style.setProperty('--f',clamp(p*3-i)));
 let ox,oy;if(p<1/3){{const q=ease(p*3);ox=lerp(7,0,q);oy=lerp(18,60,q)}}else if(p<2/3){{const q=ease(p*3-1);ox=lerp(0,3,q);oy=lerp(60,8,q)}}else{{const q=ease(p*3-2);ox=lerp(3,7,q);oy=lerp(8,18,q)}}
 sym.style.setProperty('--ox',ox.toFixed(2));sym.style.setProperty('--oy',oy.toFixed(2))}}
// ---- hibi: la lista de asistencia se va llenando
(()=>{{const cal=document.querySelector('.cal'),ds=[...cal.children];let i=0,acc=0;
 animate(cal,dt=>{{acc+=dt;if(acc<.16)return;acc=0;if(i>=ds.length+10){{ds.forEach(d=>d.className='');i=0;return}}
  if(i<ds.length){{const d=ds[i];d.className=i===23?'u':(Math.random()<.12?'x':'on')}}i++}});if(RM)ds.forEach((d,j)=>d.className=j===23?'u':'on')}})();
// ---- zen: una gráfica que no grita
(()=>{{const c=document.querySelector('canvas[data-k=zen]'),x=cv(c);let t=0;
 const draw=()=>{{const W=c.W,H=c.H;x.clearRect(0,0,W,H);const pts=[];for(let i=0;i<=60;i++){{const u=i/60;pts.push([W*.08+u*W*.84,H*.55-Math.sin(u*9+t*.7)*H*.08*(1-u*.7)-u*H*.12])}}
  x.setLineDash([8,10]);x.strokeStyle='rgba(23,18,63,.45)';x.lineWidth=2;x.beginPath();x.moveTo(W*.08,H*.3);x.lineTo(W*.92,H*.3);x.stroke();x.setLineDash([]);
  x.fillStyle='rgba(255,255,255,.35)';x.beginPath();x.moveTo(pts[0][0],H*.82);pts.forEach(p=>x.lineTo(p[0],p[1]));x.lineTo(pts[60][0],H*.82);x.fill();
  x.strokeStyle='#17123F';x.lineWidth=Math.max(3,W*.008);x.lineJoin='round';x.beginPath();pts.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.stroke();
  const e=pts[60];x.fillStyle=C.a;x.beginPath();x.arc(e[0],e[1],W*.022,0,7);x.fill();x.strokeStyle='#17123F';x.lineWidth=3;x.stroke();
  x.fillStyle='#17123F';x.font=`800 ${{Math.round(W*.05)}}px Albert Sans`;x.fillText('Vas bien.',W*.08,H*.22)}};
 redraw.push(draw);draw();animate(c,dt=>{{t+=dt*.5;draw()}})}})();
// ---- mori: espectrograma de cantos que corre
(()=>{{const c=document.querySelector('canvas[data-k=mori]'),x=cv(c);let t=0,next=0;const calls=[];
 const col=()=>{{const W=c.W,H=c.H,sx=3;const d=c.width/W;x.globalCompositeOperation='copy';x.drawImage(c,sx*d,0,c.width-sx*d,c.height,0,0,W-sx,H);x.globalCompositeOperation='source-over';
  x.fillStyle=C.scr;x.fillRect(W-sx,0,sx,H);x.globalCompositeOperation='screen';
  for(const k of calls){{const u=(t-k.t0)/k.d;if(u<0||u>1)continue;const f=k.f0+(k.f1-k.f0)*u+Math.sin(u*k.w)*k.v;x.fillStyle=k.c;x.globalAlpha=Math.sin(u*Math.PI);x.fillRect(W-sx,H*(1-f)-k.th/2,sx,k.th);
   x.fillRect(W-sx,H*(1-f*1.9)-k.th/3,sx,k.th*.6)}}x.globalAlpha=.22;x.fillStyle=C.p;for(let j=0;j<10;j++)x.fillRect(W-sx,H*(.55+Math.random()*.45),sx,2);x.globalAlpha=1;x.globalCompositeOperation='source-over'}};
 animate(c,dt=>{{t+=dt;if(t>next){{const f0=.18+Math.random()*.3,n=1+Math.floor(Math.random()*4);for(let j=0;j<n;j++)calls.push({{t0:t+j*.22,d:.12+Math.random()*.25,f0:f0+Math.random()*.05,f1:f0+(Math.random()-.4)*.25,w:Math.random()*14,v:Math.random()*.05,th:6+Math.random()*9,c:[C.p,C.s,C.a][Math.random()<.12?2:Math.random()<.5?0:1]}});next=t+.2+Math.random()*.6}}
  while(calls.length&&t-calls[0].t0>2)calls.shift();col()}});
 redraw.push(()=>{{x.fillStyle=C.scr;x.fillRect(0,0,c.W,c.H)}});x.fillStyle=C.scr;x.fillRect(0,0,c.W,c.H)}})();
// ---- osciloscopios de investigación
(()=>{{document.querySelectorAll('.scope canvas').forEach(c=>{{const x=cv(c),k=c.dataset.k;let t=0;
 const P=[...Array(70)].map(()=>({{x:Math.random(),y:Math.random(),r:Math.random()<.18?1:0,v:.02+Math.random()*.05,ph:Math.random()*6}}));
 const draw=()=>{{const W=c.W,H=c.H;x.globalCompositeOperation='source-over';x.fillStyle=C.scr;x.fillRect(0,0,W,H);x.globalCompositeOperation='screen';
  if(k==='canto'){{for(const [cc,off] of [[C.p,0],[C.s,.9]]){{x.strokeStyle=cc;x.lineWidth=2.4;x.beginPath();for(let X=0;X<=W;X+=2){{const u=X/W,env=Math.exp(-((u-.5-.35*Math.sin(t*.4+off))**2)/.012),y=H/2+Math.sin(X*.22+t*9+off)*Math.sin(X*.031+t)*H*.32*env;X?x.lineTo(X,y):x.moveTo(X,y)}}x.stroke()}}}}
  if(k==='pm'){{for(const p of P){{p.y-=p.v*.016*(p.r?.5:1);p.x+=Math.sin(t+p.ph)*.0008;if(p.y<-.05)p.y=1.05;x.fillStyle=p.r?C.s:C.p;x.beginPath();x.arc(p.x*W,p.y*H,p.r?W*.022:W*.008,0,7);x.fill()}}
   x.fillStyle=C.a;x.beginPath();x.arc(W*(.5+.3*Math.sin(t*.3)),H*(.5+.25*Math.cos(t*.23)),W*.03,0,7);x.fill()}}
  if(k==='pascal'){{const N=49,m=7,s=Math.min(W,H)*.84/N,ox=W/2,oy=H*.1,rows=Math.min(N,Math.floor((t*14)%(N+22)));let row=[1];
   for(let n=0;n<rows;n++){{for(let j=0;j<=n;j++){{const v=row[j]%m;if(v){{x.fillStyle=v===1?C.p:v===m-1?C.s:(v===3?C.a:C.mix);x.fillRect(ox+(j-n/2)*s-s*.45,oy+n*s,s*.9,s*.9)}}}}
    const nr=[1];for(let j=1;j<=n;j++)nr.push((row[j-1]+row[j])%m);nr.push(1);row=nr}}}}}};
 redraw.push(draw);draw();animate(c,dt=>{{t+=dt;draw()}})}})}})();
document.querySelectorAll('.stat').forEach(countUp);
// ---- principios: cada uno con su ondita
document.querySelectorAll('.prin canvas').forEach(c=>{{const x=cv(c),i=+c.dataset.i;let t=i;const draw=()=>{{const W=c.W,H=c.H;x.clearRect(0,0,W,H);x.lineWidth=4;x.lineCap='round';
 [[C.p,0],[C.s,2.2]].forEach(([cc,o])=>{{x.strokeStyle=cc;x.beginPath();for(let X=3;X<=W-3;X+=2){{const y=H/2+o+Math.sin(X*.16*(1+i*.25)+t*3)*H*.22*(i===3?1.6:1);X>3?x.lineTo(X,y):x.moveTo(X,y)}}x.stroke()}})}};redraw.push(draw);draw();animate(c,dt=>{{t+=dt;draw()}})}});
// ---- pie: líneas muy calmadas
(()=>{{const c=document.getElementById('footC'),x=cv(c);let t=0;const draw=()=>{{const W=c.W,H=c.H;x.clearRect(0,0,W,H);x.globalCompositeOperation=C.dark?'multiply':'screen';x.lineWidth=2;
 for(let i=0;i<14;i++){{x.strokeStyle=i===9?C.a:(i%2?C.s:C.p);x.globalAlpha=.55;x.beginPath();for(let X=0;X<=W;X+=10){{const y=H*.1+i*H/16+Math.sin(X/W*7+t*.5+i*.4)*14;X?x.lineTo(X,y):x.moveTo(X,y)}}x.stroke()}}x.globalAlpha=1;x.globalCompositeOperation='source-over'}};
 redraw.push(draw);draw();animate(c,dt=>{{t+=dt;draw()}})}})();
addEventListener('scroll',sigScroll,{{passive:true}});addEventListener('resize',sigScroll);sigScroll();
</script>
</body></html>'''
    return head('Almost Normal Labs · B · Frecuencia', 'b', css, 'nocturno') + body

# ================================================================== C · CARTEL
def version_c():
    css = r'''
body::after{content:"";position:fixed;inset:-50%;pointer-events:none;z-index:70;opacity:.16;mix-blend-mode:var(--blend);
 background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1.1 -.2'/%3E%3C/filter%3E%3Crect width='180' height='180' filter='url(%23n)'/%3E%3C/svg%3E");animation:grain 1s steps(4) infinite}
:root[data-modo=nocturno] body::after{opacity:.1}
@keyframes grain{25%{transform:translate(-3%,2%)}50%{transform:translate(2%,-3%)}75%{transform:translate(-2%,-1%)}}
.poster{position:relative;min-height:100svh;padding:110px var(--pad) var(--pad);overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end;user-select:none}
.mega{font-size:clamp(90px,25vw,440px);line-height:.78;letter-spacing:-.07em;font-weight:880;text-transform:uppercase;position:relative;z-index:2}
.mega .l2{animation:breathe 3.2s ease-in-out infinite}
@keyframes breathe{0%,100%{transform:translate(.03em,.05em)}50%{transform:translate(.012em,.02em)}}
.dots{position:absolute;width:clamp(240px,40vw,620px);aspect-ratio:1;border-radius:50%;right:-6vw;top:8vh;background:radial-gradient(circle,var(--a) 42%,transparent 46%) 0 0/16px 16px;mix-blend-mode:var(--blend);animation:spin 60s linear infinite;z-index:1}
@keyframes spin{to{transform:rotate(1turn)}}
.bigsym{position:absolute;width:clamp(260px,46vw,760px);left:28%;top:9vh;transform:rotate(-12deg);z-index:1;opacity:.95}
.bigsym .pk{animation:off 5s cubic-bezier(.4,0,.2,1) infinite}
@keyframes off{0%,15%{transform:translate(0px,32px)}45%,90%{transform:translate(7px,18px)}100%{transform:translate(0px,32px)}}
.pfoot{display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-top:28px;position:relative;z-index:2}
.pfoot p{max-width:40ch;font-weight:650;font-size:clamp(17px,1.5vw,21px)}
.pfoot .meta{font-size:13px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;text-align:right;line-height:1.7}
.stk{position:absolute;z-index:5;cursor:grab;touch-action:none;display:grid;place-items:center;text-align:center;font-weight:850;letter-spacing:-.01em;line-height:1;transition:box-shadow .2s;filter:drop-shadow(0 6px 10px rgba(10,8,40,.18))}
.stk:active{cursor:grabbing}
.stk.c1{width:150px;height:150px;border-radius:50%;background:var(--s);color:#17123F;font-size:21px;top:22%;left:7%;transform:rotate(-14deg)}
.stk.c2{padding:14px 20px;border-radius:14px;background:var(--p);color:#fff;font-size:22px;top:16%;right:30%;transform:rotate(8deg)}
.stk.c3{width:132px;height:132px;background:var(--a);color:#17123F;font-size:17px;top:46%;right:9%;clip-path:polygon(50% 0,61% 12%,77% 6%,80% 22%,96% 27%,89% 42%,100% 55%,86% 64%,89% 81%,72% 81%,63% 96%,50% 87%,37% 96%,28% 81%,11% 81%,14% 64%,0 55%,11% 42%,4% 27%,20% 22%,23% 6%,39% 12%);filter:none;transform:rotate(10deg)}
.stk.c4{padding:12px 18px;border-radius:999px;background:var(--ink);color:var(--bg);font-size:18px;top:38%;left:30%;transform:rotate(-5deg)}
.drag{position:absolute;top:96px;left:var(--pad);font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;z-index:6;opacity:.7}
.stamp{position:absolute;width:120px;height:auto;pointer-events:none;z-index:3;animation:stamp 3.4s ease-out forwards}
@keyframes stamp{0%{transform:var(--r) scale(1.6);opacity:0}8%{transform:var(--r) scale(1);opacity:1}80%{opacity:1}100%{opacity:0;transform:var(--r) scale(1)}}
/* cintas cruzadas */
.tapes{position:relative;height:clamp(170px,20vw,260px);overflow:hidden;margin:-30px 0}
.tp{position:absolute;left:-10%;width:120%;padding:16px 0;overflow:hidden;font-size:clamp(22px,2.6vw,36px);font-weight:820;white-space:nowrap;mix-blend-mode:var(--blend)}
.tp .mq{display:flex;gap:32px;width:max-content;animation:mq 30s linear infinite}
.tp.t1{top:6%;background:var(--p);color:#fff;transform:rotate(-4deg)}
.tp.t2{top:52%;background:var(--s);color:#17123F;transform:rotate(3deg)}.tp.t2 .mq{animation-direction:reverse}
@keyframes mq{to{transform:translateX(-50%)}}
/* carteles que se apilan */
.stack{padding:clamp(60px,8vw,120px) var(--pad) 0}
.stack-h{font-size:clamp(46px,7.4vw,124px);line-height:.9;letter-spacing:-.05em;font-weight:860;margin-bottom:40px}
.card{position:sticky;top:calc(90px + var(--i) * 26px);min-height:min(78vh,760px);margin-bottom:12vh;border-radius:28px;overflow:hidden;display:grid;grid-template-columns:1fr 1fr;background:var(--cb);color:var(--cf);transform:rotate(var(--rot));box-shadow:0 30px 60px -20px rgba(10,8,40,.4);transition:background .5s,color .5s}
.card .txt{padding:clamp(28px,4vw,60px);display:flex;flex-direction:column;justify-content:space-between;gap:24px}
.card .num{font-size:14px;font-weight:850;letter-spacing:.16em}
.cname{font-size:clamp(90px,13vw,230px);line-height:.8;letter-spacing:-.065em;font-weight:880}
.plead{font-size:clamp(22px,2.4vw,34px);line-height:1.1;letter-spacing:-.025em;font-weight:780;margin-bottom:12px}
.pbody{max-width:42ch;opacity:.9;margin-bottom:24px;font-size:17px}
.pill{display:inline-flex;gap:10px;background:var(--cf);color:var(--cb);text-decoration:none;font-weight:800;padding:14px 22px;border-radius:999px;transition:transform .2s}
.pill:hover{transform:rotate(-3deg) scale(1.04)}.pill.soon{background:none;color:inherit;border:2px solid currentColor;padding:11px 20px}
.card .art{position:relative}.card .art svg{position:absolute;inset:0;width:100%;height:100%}
.card .art .tag{position:absolute;right:22px;top:22px;background:var(--cf);color:var(--cb);border-radius:999px;padding:8px 14px;font-weight:850;font-size:13px;letter-spacing:.1em;text-transform:uppercase;transform:rotate(6deg)}
/* la regla: rejilla de símbolos */
.rule{padding:clamp(90px,11vw,170px) var(--pad) 0}
.grid{display:grid;grid-template-columns:repeat(var(--cols),1fr);gap:clamp(6px,1.2vw,16px);margin:40px 0 24px}
.grid button{all:unset;cursor:pointer;aspect-ratio:124/78;display:block;border-radius:6px}
.grid button:focus-visible{outline:3px solid var(--ink);outline-offset:3px}
.grid svg{width:100%;height:100%;overflow:visible;transition:transform .35s cubic-bezier(.3,1.6,.5,1)}
.grid .pk{transition:transform .35s cubic-bezier(.3,1.6,.5,1)}
.grid button:hover svg{transform:rotate(-8deg) scale(1.15)}
.grid button:hover .pk{transform:translate(0px,32px)}
.grid .odd svg{--p:var(--a);transform:rotate(180deg)}
.rule h2{font-size:clamp(46px,7.4vw,124px);line-height:.9;letter-spacing:-.05em;font-weight:860}
.rule .cap{font-weight:650;opacity:.75}
/* fichas */
.sec{padding:clamp(90px,11vw,170px) var(--pad) 0}
.sec h2{font-size:clamp(46px,7.4vw,124px);line-height:.9;letter-spacing:-.05em;font-weight:860;margin-bottom:50px}
.fichas{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;align-items:start}
.ficha{background:var(--bg);border:2px solid var(--ink);border-radius:18px;overflow:hidden;transform:rotate(var(--rot));transition:transform .35s cubic-bezier(.3,1.4,.5,1),box-shadow .35s;box-shadow:6px 6px 0 var(--ink)}
.ficha:hover{transform:rotate(0) translateY(-10px);box-shadow:10px 14px 0 var(--s)}
.ficha .top{height:180px;border-bottom:2px solid var(--ink)}.ficha .top svg{width:100%;height:100%}
.ficha .b{padding:22px 22px 26px}
.ficha h3{font-size:clamp(26px,2.4vw,36px);line-height:1;letter-spacing:-.035em;margin-bottom:12px}
.ficha p{font-size:16px;margin-bottom:14px}.ficha a{font-weight:800}
.sellos{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;margin-top:70px}
.sello{position:relative;aspect-ratio:1;display:grid;place-items:center;text-align:center}
.sello svg{position:absolute;inset:0;width:100%;height:100%;animation:spin 26s linear infinite}
.sello:nth-child(even) svg{animation-direction:reverse}
.sello .ink2{font-size:clamp(34px,3.8vw,62px);font-weight:880;letter-spacing:-.05em;line-height:.9;white-space:nowrap}
.sello text{font-size:10.5px;font-weight:800;letter-spacing:.2em;text-transform:uppercase;fill:var(--ink)}
.about{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,6vw,96px);align-items:start}
.big{font-size:clamp(26px,2.8vw,42px);line-height:1.15;letter-spacing:-.025em;font-weight:740;margin-bottom:30px}
.person span{display:block;opacity:.7;font-size:16px}
.blocks{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.blocks li{list-style:none;padding:22px;border-radius:18px;color:#17123F;transition:transform .3s}
.blocks li:nth-child(1){background:var(--p);color:#fff;transform:rotate(-2deg)}.blocks li:nth-child(2){background:var(--s);transform:rotate(1.5deg)}
.blocks li:nth-child(3){background:var(--a);transform:rotate(1deg)}.blocks li:nth-child(4){background:var(--mix);color:var(--bg);transform:rotate(-1.5deg)}
.blocks li:hover{transform:rotate(0) scale(1.03)}
.blocks{margin:0;padding:0}.blocks b{font-size:14px;letter-spacing:.14em}.blocks h3{font-size:24px;letter-spacing:-.02em;margin:8px 0 6px;line-height:1.05}.blocks p{font-size:16px}
/* pie para arrancar */
footer{margin-top:clamp(100px,12vw,180px);background:var(--a);color:#17123F;padding:clamp(50px,6vw,90px) var(--pad) 0;position:relative}
footer .ttl{font-size:clamp(46px,7.4vw,124px);line-height:.88;letter-spacing:-.05em;font-weight:880;margin-bottom:24px}
footer .row{display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:40px;font-weight:700}
.tabs{display:flex;border-top:2px dashed #17123F;margin:0 calc(var(--pad) * -1)}
.tabs a{flex:1;min-width:0;border-right:2px dashed #17123F;text-decoration:none;padding:22px 10px 26px;display:flex;justify-content:center;transform-origin:top center;transition:transform .35s cubic-bezier(.3,1.6,.5,1),background .2s}
.tabs a:last-child{border-right:0}
.tabs a span{writing-mode:vertical-rl;transform:rotate(180deg);font-weight:850;font-size:17px;white-space:nowrap;height:170px;text-align:right}
.tabs a:hover{transform:rotate(7deg) translateY(10px);background:#fff}
.tabs a:nth-child(even):hover{transform:rotate(-7deg) translateY(10px)}
.lic{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;padding:22px 0;font-size:14px;font-weight:700}
.foot-logo{height:34px;width:auto}
@media(max-width:900px){
 .card{grid-template-columns:1fr;top:calc(80px + var(--i) * 16px)}.card .art{min-height:260px;order:-1}
 .fichas,.about,.blocks{grid-template-columns:1fr}.sellos{grid-template-columns:1fr 1fr}
 .stk.c1{width:110px;height:110px;font-size:16px;top:16%;left:4%}.stk.c3{width:100px;height:100px;font-size:13px;top:30%}.stk.c2{font-size:17px;top:12%;right:6%}.stk.c4{font-size:15px;top:26%;left:34%}
 .drag{display:none}.bigsym{left:10%;top:22%;width:80vw}.dots{width:70vw;top:4vh}
 .tabs a span{height:150px;font-size:15px}
}
'''
    cards = ''
    CC = [('var(--p)', '#FFFFFF', 'campo', -1.2), ('var(--s)', '#17123F', 'linea', 1.0), ('var(--ink)', 'var(--bg)', 'signo', -.6)]
    TAG = ['Ya disponible', 'Muy pronto', 'Open source']
    for i, (p, (cb, cf, v, rot)) in enumerate(zip(PRODUCTS, CC)):
        cards += f'''<article class="card" style="--i:{i};--rot:{rot}deg;--cb:{cb};--cf:{cf}">
 <div class="txt"><span class="num">{i + 1:02} — {esc(p['area']).upper()}</span><h3 class="cname">{esc(p['name'])}</h3>
  <div><p class="plead">{esc(p['lead'])}</p><p class="pbody">{esc(p['body'])}</p>{prod_link(p)}</div></div>
 <div class="art">{pat_v(v, i + 1)}<span class="tag">{TAG[i]}</span></div></article>'''
    fichas = ''.join(f'''<article class="ficha" style="--rot:{r}deg"><div class="top">{pat_v(v, seed, 600, 180)}</div><div class="b"><p class="eyebrow">{tag}</p>
 <h3>{esc(title)}</h3><p>{esc(body)}</p>{f'<a href="{l[1]}" rel="noopener">{l[0]} →</a>' if l else ''}</div></article>'''
                     for (tag, title, body, l, seed), r, v in zip(RESEARCH, [-2.5, 1.5, -1], ['campo', 'linea', 'grabado']))
    SELLO = ['especies · por su canto · ', 'sitios nuevos · cinco continentes · ', 'mori. v1 pocket · sin conexión · ', 'teoremas · verificados en lean 4 · ']
    sellos = ''
    for i, ((n, d), ring) in enumerate(zip(STATS, SELLO)):
        num = n.split(' ')[0]
        inner = f'<span class="v">{esc(num)}</span>' if num.replace(' ', '').isdigit() else esc(n.replace(' ', ' ')).replace(' MB', '<br>MB')
        da = f' data-n="{esc(num)}"' if num.replace(' ', '').isdigit() else ''
        sellos += (f'<div class="sello"{da}><svg viewBox="0 0 200 200" aria-hidden="true"><defs><path id="ring{i}" d="M100 100m-82 0a82 82 0 1 1 164 0a82 82 0 1 1-164 0"/></defs>'
                   f'<circle cx="100" cy="100" r="96" fill="none" stroke="var(--ink)" stroke-width="2"/><circle cx="100" cy="100" r="68" fill="none" stroke="var(--ink)" stroke-width="1" stroke-dasharray="3 5"/>'
                   f'<text><textPath href="#ring{i}" textLength="510">{esc((ring * 2).upper())}</textPath></text></svg>{ink2("b", inner)}<span class="sr" style="position:absolute;left:-9999px">{esc(d)}</span></div>')
    blocks = ''.join(f'<li><b>{i + 1:02}</b><h3>{esc(a)}</h3><p>{esc(b)}</p></li>' for i, (a, b) in enumerate(PRINCIPLES))
    tape = ''.join(f'<span>{esc(m)} ≈</span>' for m in MARQUEE)
    TABS = [('GitHub', 'https://github.com/almost-normal-labs'), ('hibi.', 'https://usehibi.pages.dev/'), ('mori.', 'https://github.com/almost-normal-labs/mori'),
            ('El Impostor Mexa', 'https://erickxsan.github.io/impostor-mexa/'), ('Problemas abiertos', 'https://github.com/lefttosolve2/open-math-agents'), ('Bala · Lean 4', 'https://github.com/erickxsan/bala-supercongruences')]
    tabs = ''.join(f'<a href="{u}" rel="noopener"><span>{esc(t)}</span></a>' for t, u in TABS)

    body = f'''{bar('C')}
<main>
<section class="poster" id="poster" aria-label="Portada">
 <span class="drag">Arrastra las calcomanías · haz clic para sellar</span>
 <div class="dots" aria-hidden="true"></div>
 {symbol_live('sym bigsym')}
 <div class="stk c1" aria-hidden="true">hecho en<br>México</div>
 <div class="stk c2" aria-hidden="true">ciencia abierta</div>
 <div class="stk c3" aria-hidden="true">sin<br>conexión</div>
 <div class="stk c4" aria-hidden="true">≈ v12</div>
 <h1 class="mega">{ink2('span', 'Casi', '', ' style="display:grid"')}{ink2('span', 'normal.', '', ' style="display:grid"')}<span style="position:absolute;left:-9999px">Almost Normal Labs: casi normal.</span></h1>
 <div class="pfoot"><p>Estudio independiente en México. Apps tranquilas para el día a día e investigación abierta en IA, física y matemáticas.</p>
  <div class="meta">Almost Normal Labs<br>Impreso en dos tintas<br>2026</div></div>
</section>
<div class="tapes" aria-hidden="true"><div class="tp t1"><div class="mq">{tape}{tape}</div></div><div class="tp t2"><div class="mq">{tape}{tape}</div></div></div>
<section class="stack" id="productos"><h2 class="stack-h">Tres apps,<br>cero ruido.</h2>{cards}</section>
<section class="rule" id="regla"><h2>Todo es regular<br>salvo una cosa.</h2><div class="grid" id="grid" style="--cols:14"></div>
 <p class="cap">Haz clic en cualquier ≈ para mover la excepción.</p></section>
<section class="sec" id="investigacion"><h2>Fichas de<br>laboratorio</h2><div class="fichas">{fichas}</div><div class="sellos">{sellos}</div></section>
<section class="sec" id="nosotros"><div class="about">
 <div><p class="eyebrow">Nosotros</p><p class="big">{ABOUT}</p><div class="person"><b>Erick Sandoval Flores</b><span>Diseño, desarrollo e investigación</span></div></div>
 <ul class="blocks">{blocks}</ul></div></section>
</main>
<footer><h2 class="ttl">Llévate<br>uno.</h2><div class="row"><span>Arranca la pestaña que quieras.</span>{colorbar_html()}</div>
 <nav class="tabs" aria-label="Enlaces">{tabs}</nav>
 <div class="lic">{logo(40, False, 'foot-logo', '#17123F')}<span>Estudio independiente · México · 2026</span></div></footer>
<script>{JS}
// calcomanías que se arrastran
document.querySelectorAll('.stk').forEach(s=>{{let sx,sy,ox=0,oy=0,rot=getComputedStyle(s).transform;
 s.addEventListener('pointerdown',e=>{{e.stopPropagation();s.setPointerCapture(e.pointerId);sx=e.clientX-ox;sy=e.clientY-oy;s.style.zIndex=9;s.style.filter='drop-shadow(0 16px 20px rgba(10,8,40,.3))'}});
 s.addEventListener('pointermove',e=>{{if(!s.hasPointerCapture(e.pointerId))return;ox=e.clientX-sx;oy=e.clientY-sy;s.style.translate=`${{ox}}px ${{oy}}px`}});
 s.addEventListener('pointerup',()=>{{s.style.filter=''}})}});
// sello al hacer clic
const poster=document.getElementById('poster'),SYM=document.querySelector('.bigsym').outerHTML;
poster.addEventListener('pointerdown',e=>{{if(e.target.closest('.stk,a,button'))return;const b=poster.getBoundingClientRect(),w=document.createElement('div');
 w.innerHTML=SYM;const s=w.firstChild;s.setAttribute('class','sym stamp');s.style.left=(e.clientX-b.left-60)+'px';s.style.top=(e.clientY-b.top-38)+'px';s.style.setProperty('--r',`rotate(${{(Math.random()*40-20).toFixed(0)}}deg)`);
 poster.appendChild(s);setTimeout(()=>s.remove(),3500)}});
// rejilla: una sola excepción
const grid=document.getElementById('grid'),SV=`{symbol_live('')}`;
function build(){{const cols=innerWidth<600?6:innerWidth<900?9:14,n=cols*(innerWidth<600?7:6);grid.style.setProperty('--cols',cols);grid.innerHTML='';
 for(let i=0;i<n;i++){{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label',`Símbolo ${{i+1}}`);b.innerHTML=SV;grid.appendChild(b)}}
 const k=Math.floor(n*.6+cols/2);grid.children[k].classList.add('odd')}}
grid.addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;grid.querySelector('.odd')?.classList.remove('odd');b.classList.add('odd')}});
build();let bw=innerWidth;addEventListener('resize',()=>{{if(Math.abs(innerWidth-bw)>120){{bw=innerWidth;build()}}}});
document.querySelectorAll('.sello[data-n]').forEach(countUp);
</script>
</body></html>'''
    return head('Almost Normal Labs · C · Cartel', 'c', css) + body

# ================================================================== índice de versiones
def index():
    css = '''
.wrap{padding:120px var(--pad) 80px;max-width:1500px;margin:auto}
h1{font-size:clamp(46px,7vw,112px);line-height:.9;letter-spacing:-.05em;font-weight:860;margin-bottom:20px}
.lead{max-width:50ch;font-weight:560;margin-bottom:50px}
.vs{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.vs a{display:block;text-decoration:none;border:2px solid var(--ink);border-radius:24px;overflow:hidden;transition:transform .25s,box-shadow .25s}
.vs a:hover{transform:translate(-5px,-5px);box-shadow:5px 5px 0 var(--p),10px 10px 0 var(--s)}
.vs .art{aspect-ratio:4/3;border-bottom:2px solid var(--ink)}.vs .art svg{width:100%;height:100%}
.vs .b{padding:24px}
.vs b{font-size:13px;letter-spacing:.16em}.vs h2{font-size:clamp(30px,3vw,46px);letter-spacing:-.04em;margin:6px 0 10px;line-height:1}
.vs p{font-size:16px}
.old{margin-top:30px;display:inline-block;font-weight:750}
@media(max-width:900px){.vs{grid-template-columns:1fr}}
'''
    VS = [('A', 'Imprenta', 'a-imprenta.html', 'campo', 0, 'La portada se imprime en pasadas mientras bajas: cobalto, rosa, cruce y amarillo. Productos en carrusel horizontal y la segunda tinta del símbolo sigue tu cursor.'),
          ('B', 'Frecuencia', 'b-frecuencia.html', 'linea', 2, 'Ondas vivas que se mezclan de verdad. Haz clic y emiten una onda. Cada producto y cada investigación tiene su propia señal animada: asistencia, gasto, cantos, partículas y Pascal mód 7.'),
          ('C', 'Cartel', 'c-cartel.html', 'signo', 1, 'Un cartel risográfico con grano: calcomanías que arrastras, sellos al hacer clic, cintas cruzadas, carteles que se apilan y un pie para arrancar pestañas.')]
    cards = ''.join(f'<a href="{f}"><div class="art">{pat_v(v, s, 800, 600)}</div><div class="b"><b>VERSIÓN {k}</b><h2>{n}</h2><p>{d}</p></div></a>' for k, n, f, v, s, d in VS)
    body = f'''{bar('')}
<main class="wrap"><h1>Tres versiones<br>del sitio.</h1><p class="lead">Misma marca, mismos textos, tres formas de moverse. Todas tienen modo Riso y Nocturno, funcionan en el teléfono y respetan «reducir movimiento».</p>
<div class="vs">{cards}</div><a class="old" href="../index.html">← Versión original (estática)</a></main>
<script>{JS}</script></body></html>'''
    return head('Almost Normal Labs · Versiones del sitio', 'i', css) + body

import json
def json_dumps(o): return json.dumps(o)

def build():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in [('a-imprenta.html', version_a), ('b-frecuencia.html', version_b), ('c-cartel.html', version_c), ('index.html', index)]:
        (OUT / name).write_text(fn(), encoding='utf-8')
        print(name, (OUT / name).stat().st_size // 1024, 'KB')

if __name__ == '__main__':
    build()
