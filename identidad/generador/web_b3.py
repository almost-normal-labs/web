"""Frecuencia, tercera versión: la v2 de Astra con el juego de las versiones A (Imprenta) y B (Frecuencia).
Ejecutar con py -3.14 identidad/generador/web_b3.py  →  web/diseno/b-frecuencia-v3.html

Se respeta lo que corrigió la v2: las ondas enmarcan el titular sin taparlo, no hay bloques de color a todo lo ancho
que corten la página y las aplicaciones van antes que la explicación de la marca. Se añade:
- la portada se imprime al cargar: cobalto, luego rosa fuera de registro que se acomoda, luego el amarillo;
- una onda de progreso en dos tintas bajo la cabecera;
- nombres de las apps en dos tintas que entran en registro al aparecer y se desfasan al pasar el cursor;
- cinta de palabras que corre más rápido cuando haces scroll (una sola palabra en amarillo: la excepción);
- cifras que se imprimen en registro al bajar;
- visualizaciones que responden sin carteles que lo expliquen: el canto sigue al puntero, las partículas se
  apartan y estallan al tocar, zeni se calma y Pascal cambia de módulo al hacer clic;
- hibi. y zeni con su identidad real (familia «Sello sereno»: washi, sumi, sello bermellón, jade y ocre);
- en el estudio, la segunda tinta del símbolo sigue al puntero;
- el pie tiene hilos que se abren al pasar el cursor.
"""
import re
from pathlib import Path

from web_b2 import STYLE as STYLE2, FIELD as FIELD2, MOTION
from web_diseno import (ABOUT, APPS, CAL, FIGS, LAB, OUT, RES, SIGNALS,
                        esc, head, link, logo, mark, prin_li, symbol_live, wordmark, page)

STYLE = STYLE2 + r"""
.top{position:sticky}
.prog{position:absolute;left:0;right:0;bottom:-5px;width:100%;height:10px;pointer-events:none;overflow:visible}
.prog path{fill:none;stroke-width:3;stroke-linecap:round;stroke-dasharray:1 1;stroke-dashoffset:1;vector-effect:non-scaling-stroke}
.prog .p2{transform:translate(0,3px)}
.wm{overflow:visible}
.wm .bk{transform:translate(var(--rx,-34px),var(--ry,-46px));opacity:var(--ro,0);transition:transform .9s cubic-bezier(.3,1.5,.5,1),opacity .5s}
.app.in .wm .bk{--rx:5px;--ry:7px;--ro:1}
.app.in:hover .wm .bk{--rx:16px;--ry:20px}
.app .viz{transition:transform .35s cubic-bezier(.3,1.5,.5,1),box-shadow .35s}
.app:hover .viz{transform:translateY(-6px) rotate(-.6deg);box-shadow:8px 10px 0 var(--bk)}
.tape{overflow:hidden;padding:clamp(22px,3vw,40px) 0;border-top:1px solid var(--line)}
.mq{display:flex;align-items:center;gap:clamp(20px,2.4vw,36px);width:max-content;will-change:transform}
.mq span{font-size:clamp(46px,7vw,104px);font-weight:860;letter-spacing:-.05em;line-height:1;color:transparent;-webkit-text-stroke:1.5px var(--p);white-space:nowrap}
.mq span.one{color:var(--a);-webkit-text-stroke:0}
.mq svg{height:clamp(26px,3.6vw,52px);width:auto;flex:none}
.figs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:56px;border-top:2px solid var(--ink)}
.fig{padding:26px 20px 30px;border-right:1px solid var(--line)}
.fig:first-child{padding-left:0}.fig:last-child{border-right:0}
.fig .num{display:grid;font-size:clamp(34px,3.9vw,56px);line-height:1;letter-spacing:-.045em;font-weight:860;margin-bottom:12px}
.fig .num>span{grid-area:1/1;font-size:inherit;max-width:none}
.num .k2{color:var(--s);transform:translate(var(--dx,.03em),var(--dy,.05em))}
.num .k1{position:relative}
.fig p{font-size:16px;max-width:24ch}
.bench-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:36px}
.bench-grid figure{border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#08111F}
.bench-grid img{display:block;width:100%;height:auto}
.bench-grid figcaption{padding:12px 16px;font-size:14px;opacity:.78;border-top:1px solid var(--line)}
.research .viz:has([data-k=pascal]){cursor:pointer}
/* hibi. y zeni: familia «Sello sereno» (washi, sumi, una nota bermellón; jade y ocre para datos) */
.seal{position:absolute;left:6%;top:8%;width:11%;height:auto;z-index:1}
#hibi .cal{inset:14% 8% 12% 24%;gap:clamp(5px,.7vw,10px)}
#hibi .cal span{border-radius:6px;transform:none;background:transparent;box-shadow:inset 0 0 0 1.5px #E8DFCF;transition:background .3s,box-shadow .3s}
#hibi .cal span.on{background:#2E8C7E;box-shadow:none}
#hibi .cal span.x{background:#F9E3DE;box-shadow:inset 0 0 0 1.5px #EFB7AA}
#hibi .cal span.u{background:#D9472C;box-shadow:0 0 0 3px #F6F1E8,0 0 0 5px #D9472C;border-radius:50%}
footer{position:relative;overflow:hidden}
footer>canvas{position:absolute;inset:0;width:100%;height:100%}
footer>*:not(canvas){position:relative}
@media(max-width:900px){.figs{grid-template-columns:repeat(2,minmax(0,1fr))}.fig:nth-child(2){border-right:0}.fig:nth-child(3){padding-left:0}.bench-grid{grid-template-columns:1fr}.symnote{margin:-46px auto 40px;text-align:center}}
@media(max-width:420px){.figs{grid-template-columns:minmax(0,1fr)}.fig{padding-left:0;border-right:0;border-bottom:1px solid var(--line)}}
@media(hover:none){.viz .hint{opacity:.85}}
"""

# Portada: cada tinta se imprime en su turno; la rosa y la amarilla llegan fuera de registro y se acomodan.
OLD_STROKE = """ paths.forEach((path,i)=>{
  if(i===2)ctx.globalCompositeOperation='source-over';
  ctx.strokeStyle=[C.p,C.s,C.a][i];ctx.stroke(path);
 });"""
NEW_STROKE = """ paths.forEach((path,i)=>{
  if(i===2)ctx.globalCompositeOperation='source-over';
  const r=RM?1:ease(clamp((time-[0,.5,1.25][i])/1.35));
  if(r<=0)return;
  ctx.save();ctx.beginPath();ctx.rect(0,0,w*r+2,h);ctx.clip();
  if(i)ctx.translate(-46*(1-r),-70*(1-r));
  ctx.strokeStyle=[C.p,C.s,C.a][i];ctx.stroke(path);ctx.restore();
 });"""
assert OLD_STROKE in FIELD2
FIELD = FIELD2.replace(OLD_STROKE, NEW_STROKE)

# Antes de montar las visualizaciones: seguimiento del puntero y versiones interactivas.
PRE = r"""
document.querySelectorAll('.viz canvas,footer>canvas').forEach(c=>{const f=c.parentElement;c._m={x:-1e4,y:-1e4,in:0};
 f.addEventListener('pointermove',e=>{const b=c.getBoundingClientRect();c._m.x=e.clientX-b.left;c._m.y=e.clientY-b.top;c._m.in=1});
 f.addEventListener('pointerleave',()=>{c._m.in=0})});
VIZ.osc=(c,x)=>{let t=0,k=1,cx=.5;return{step(dt){t+=dt;const m=c._m;k=lerp(k,m.in?1.9:1,.08);cx=m.in?lerp(cx,clamp(m.x/c.W,.1,.9),.12):lerp(cx,.5+.35*Math.sin(t*.4),.05)},
 draw(){const W=c.W,H=c.H;x.globalCompositeOperation='source-over';x.fillStyle='#0B0A26';x.fillRect(0,0,W,H);x.globalCompositeOperation='screen';
  for(const [cc,off] of [[C.p,0],[C.s,.9]]){x.strokeStyle=cc;x.lineWidth=2.4;x.beginPath();
   for(let X=0;X<=W;X+=2){const u=X/W,env=Math.exp(-((u-cx-off*.04)**2)/(.012*k)),y=H/2+Math.sin(X*.22+t*9+off)*Math.sin(X*.031+t)*H*.3*env*Math.min(k,1.45);if(X)x.lineTo(X,y);else x.moveTo(X,y)}x.stroke()}
  x.globalCompositeOperation='source-over'}}};
VIZ.pm=(c,x)=>{let t=0;const P=[...Array(90)].map(()=>({x:Math.random(),y:Math.random(),vx:0,vy:0,r:Math.random()<.18,v:.02+Math.random()*.05,ph:Math.random()*6}));
 c.parentElement.addEventListener('pointerdown',()=>{const m=c._m,mx=m.x/c.W,my=m.y/c.H;for(const p of P){const dx=p.x-mx,dy=p.y-my,d=Math.hypot(dx,dy)+.02,f=.9*Math.exp(-d*5);p.vx+=dx/d*f;p.vy+=dy/d*f}});
 return{step(dt){t+=dt;const m=c._m;for(const p of P){if(m.in){const dx=p.x-m.x/c.W,dy=p.y-m.y/c.H,d2=dx*dx+dy*dy+.003;p.vx+=dx*.0035/d2;p.vy+=dy*.0035/d2}
   p.vx*=.9;p.vy*=.9;p.x+=p.vx*dt+Math.sin(t+p.ph)*.0008;p.y+=p.vy*dt-p.v*dt*(p.r?.5:1);
   if(p.y<-.05)p.y=1.05;if(p.y>1.05)p.y=-.05;if(p.x<-.05)p.x=1.05;if(p.x>1.05)p.x=-.05}},
 draw(){const W=c.W,H=c.H,s=Math.min(W,H);x.globalCompositeOperation='source-over';x.fillStyle='#0B0A26';x.fillRect(0,0,W,H);x.globalCompositeOperation='screen';
  for(const p of P){x.fillStyle=p.r?C.s:C.p;x.beginPath();x.arc(p.x*W,p.y*H,p.r?s*.024:s*.009,0,7);x.fill()}
  x.fillStyle=C.a;x.beginPath();x.arc(W*(.5+.3*Math.sin(t*.3)),H*(.5+.25*Math.cos(t*.23)),s*.032,0,7);x.fill();x.globalCompositeOperation='source-over'}}};
VIZ.pascal=(c,x)=>{const mods=[7,3,5,11];let mi=0,t=RM?99:3.5;
 c.parentElement.addEventListener('click',()=>{mi=(mi+1)%mods.length;t=RM?99:0;c.draw()});
 return{step(dt){t+=dt},draw(){const W=c.W,H=c.H,N=49,m=mods[mi],s=Math.min(W/N,H*.86/N),ox=W/2,oy=H*.07,rows=Math.min(N,Math.floor(t*16));
  x.globalCompositeOperation='source-over';x.fillStyle='#0B0A26';x.fillRect(0,0,W,H);let row=[1];
  for(let n=0;n<rows;n++){for(let j=0;j<=n;j++){const v=row[j]%m;if(v){x.fillStyle=v===1?C.p:v===m-1?C.s:(v%2?C.mix:C.a);x.fillRect(ox+(j-n/2)*s-s*.45,oy+n*s,s*.9,s*.9)}}
   const nr=[1];for(let j=1;j<=n;j++)nr.push((row[j-1]+row[j])%m);nr.push(1);row=nr}}}};
// zeni: papel kraft, curva en jade, presupuesto en ocre y una sola nota bermellón
VIZ.zen=(c,x)=>{let t=0,a=1;return{step(dt){t+=dt*.5;a=lerp(a,c._m.in?.35:1,.04)},draw(){const W=c.W,H=c.H,L=W*.08,R=W*.9,B=H*.86,pts=[];x.clearRect(0,0,W,H);
  for(let i=0;i<=60;i++){const u=i/60;pts.push([L+u*(R-L),H*.64-Math.sin(u*9+t*.7)*H*.07*a*(1-u*.7)-u*H*.16])}
  x.strokeStyle='#D8CDB8';x.lineWidth=1.5;x.beginPath();x.moveTo(L,B);x.lineTo(R,B);x.stroke();
  x.setLineDash([6,8]);x.strokeStyle='#D9A23A';x.lineWidth=2;x.beginPath();x.moveTo(L,H*.36);x.lineTo(R,H*.36);x.stroke();x.setLineDash([]);
  x.fillStyle='rgba(46,140,126,.16)';x.beginPath();x.moveTo(pts[0][0],B);pts.forEach(p=>x.lineTo(p[0],p[1]));x.lineTo(pts[60][0],B);x.fill();
  x.strokeStyle='#23705F';x.lineWidth=Math.max(3,W*.008);x.lineJoin='round';x.lineCap='round';x.beginPath();pts.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.stroke();
  const e=pts[60];x.fillStyle='#D9472C';x.beginPath();x.arc(e[0],e[1],Math.max(6,W*.019),0,7);x.fill();x.strokeStyle='#EFE8DB';x.lineWidth=3;x.stroke()}}};
// tomo.: voz manos libres + objetivos táctiles locales en pantalla Android
VIZ.tomo=(c,x)=>{let t=0,tx=.52,ty=.44;const nodes=[[.38,.32],[.64,.32],[.38,.56],[.64,.56],[.51,.74]];
 return{step(dt){t+=dt;const m=c._m,tgt=nodes[Math.floor(t*.7)%nodes.length];
  tx=lerp(tx,m.in?clamp(m.x/c.W,.28,.72):tgt[0],.1);ty=lerp(ty,m.in?clamp(m.y/c.H,.2,.8):tgt[1],.1)},
 draw(){const W=c.W,H=c.H,pw=W*.44,ph=H*.78,px=(W-pw)/2,py=(H-ph)/2;
  x.globalCompositeOperation='source-over';x.fillStyle='#0B0A26';x.fillRect(0,0,W,H);
  x.strokeStyle='rgba(243,240,255,.22)';x.lineWidth=2;x.beginPath();x.roundRect(px,py,pw,ph,16);x.stroke();
  for(const [nx,ny] of nodes){x.fillStyle='rgba(84,104,255,.18)';x.beginPath();x.roundRect(nx*W-W*.08,ny*H-H*.055,W*.16,H*.11,8);x.fill()}
  x.globalCompositeOperation='screen';
  for(const [col,amp,ph] of [[C.p,18,0],[C.s,12,1.6]]){x.strokeStyle=col;x.lineWidth=2.2;x.beginPath();
   for(let X=W*.08;X<=W*.92;X+=3){const u=(X-W*.08)/(W*.84),env=Math.sin(u*Math.PI),y=H*.5+Math.sin(u*16+t*5+ph)*amp*env;if(X>W*.08)x.lineTo(X,y);else x.moveTo(X,y)}x.stroke()}
  const cx=tx*W,cy=ty*H,r=Math.min(W,H)*(.036+.015*Math.sin(t*5));
  x.strokeStyle=C.a;x.lineWidth=2.5;x.beginPath();x.arc(cx,cy,r*1.8,0,7);x.stroke();
  x.fillStyle=C.a;x.beginPath();x.arc(cx,cy,r*.65,0,7);x.fill();
  x.globalCompositeOperation='source-over'}}};
VIZ.hilos=(c,x)=>{let t=0,k=0,mx=-1e4,my=-1e4;return{step(dt){t+=dt;const m=c._m;k=lerp(k,m.in?1:0,.06);if(m.in){mx=lerp(mx<-9e3?m.x:mx,m.x,.15);my=lerp(my<-9e3?m.y:my,m.y,.15)}},
 draw(){const W=c.W,H=c.H;x.clearRect(0,0,W,H);x.globalCompositeOperation='screen';x.lineWidth=2;
  for(let i=0;i<18;i++){const b=H*.04+i*H/17;x.strokeStyle=i===12?C.a:(i%2?C.s:C.p);x.globalAlpha=.5;x.beginPath();
   for(let X=0;X<=W;X+=8){let y=b+Math.sin(X/W*7+t*.5+i*.4)*12;if(k>.01){const dx=X-mx,dy=b-my;y+=dy/(Math.abs(dy)+24)*46*k*Math.exp(-(dx*dx+dy*dy)/(2*150*150))}if(X)x.lineTo(X,y);else x.moveTo(X,y)}x.stroke()}
  x.globalAlpha=1;x.globalCompositeOperation='source-over'}}};
"""

POST = r"""
// los nombres entran en registro al aparecer
const arrive=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');arrive.unobserve(e.target)}}),{threshold:.35});
document.querySelectorAll('.app').forEach(a=>{if(RM)a.classList.add('in');else arrive.observe(a)});
// progreso, cifras y cinta
const prog=[...document.querySelectorAll('.prog path')],nums=[...document.querySelectorAll('.num')];
const onScroll=()=>{const se=document.documentElement,p=clamp(scrollY/Math.max(1,se.scrollHeight-innerHeight));prog.forEach(e=>{e.style.strokeDashoffset=String(1-p)});
 nums.forEach(n=>{const b=n.getBoundingClientRect(),q=RM?1:ease(clamp((innerHeight-b.top)/(innerHeight*.5)));n.style.setProperty('--dx',lerp(.32,.03,q).toFixed(3)+'em');n.style.setProperty('--dy',lerp(-.28,.05,q).toFixed(3)+'em')})};
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);onScroll();
const mq=document.querySelector('.mq');let shift=0,lastY=scrollY,vel=0;
animate(mq,dt=>{const y=scrollY;vel=lerp(vel,Math.abs(y-lastY)/Math.max(dt,.001),.08);lastY=y;shift-=(55+vel*.45)*dt;const half=mq.scrollWidth/2;if(-shift>half)shift+=half;mq.style.transform=`translateX(${shift.toFixed(1)}px)`});
// en el estudio, la segunda tinta del símbolo sigue al puntero; si no, se mueve sola
const about=document.getElementById('estudio'),sa=symbol._a,auto=sa.tick;let fol=null,sox=7,soy=18;
about.addEventListener('pointermove',e=>{const b=symbol.getBoundingClientRect();fol=[clamp(7+(e.clientX-b.left-b.width/2)/b.width*34,-34,50),clamp(18+(e.clientY-b.top-b.height/2)/b.height*34,-26,64)]});
about.addEventListener('pointerleave',()=>{fol=null});
sa.tick=dt=>{if(fol){sox=lerp(sox,fol[0],.14);soy=lerp(soy,fol[1],.14);symbol.style.setProperty('--ox',sox.toFixed(2));symbol.style.setProperty('--oy',soy.toFixed(2))}
 else{auto(dt);sox=parseFloat(symbol.style.getPropertyValue('--ox'))||7;soy=parseFloat(symbol.style.getPropertyValue('--oy'))||18}};
"""


# Fondo nocturno: azul marino profundo en lugar del índigo violeta (#14123A) de la v2.
PALETTE = {'#14123A': '#0E1A2E',   # fondo y tinta oscura
           '#0B0A26': '#08111F',   # fondo de las visualizaciones
           '#1E1B4D': '#17263D'}   # superficie suave

MARCAS = Path(__file__).with_name('marcas')


def seal(name):
    """Sello de la app (familia hibi) en línea, sin título para que no se lea dos veces."""
    archivo = 'zeni-mon.svg' if name == 'zeni' else f'{name}-sello.svg'
    svg = (MARCAS / archivo).read_text(encoding='utf-8').strip()
    svg = re.sub(r'<title>.*?</title>', '', svg)
    svg = re.sub(r'<defs>.*?</defs>', '', svg).replace(' filter="url(#tinta)"', '')
    return svg.replace('<svg ', '<svg class="seal" aria-hidden="true" ', 1).replace(' role="img"', '').replace(' aria-label="Hibi"', '').replace(' aria-label="zeni"', '')


def two_ink_wordmark(name, accent):
    """Nombre de la app con su segunda tinta en una capa que CSS puede mover."""
    return wordmark(name, accent).replace('<g transform="translate(5 7)"', '<g class="bk"', 1)


def progress_wave():
    pts = ' '.join(f'{x} {5 + 3.5 * (1 if (x // 25) % 2 else -1)}' for x in range(0, 1001, 25))
    d = 'M0 5 ' + ' '.join(f'Q{x - 12.5} {5 + (4 if (x // 25) % 2 else -4)} {x} 5' for x in range(25, 1001, 25))
    return (f'<svg class="prog" viewBox="0 0 1000 10" preserveAspectRatio="none" aria-hidden="true">'
            f'<path pathLength="1" d="{d}" stroke="var(--p)"/><path class="p2" pathLength="1" d="{d}" stroke="var(--s)"/></svg>')


def build():
    visuals = [
        ('Asistencia del mes', '#F6F1E8', seal('hibi') + CAL, '#E8573B'),
        ('Gasto del mes', '#EFE8DB', seal('zeni') + '<canvas data-k="zen"></canvas>', '#45B09E'),
        ('Espectrograma de cantos', '#0B0A26', '<canvas data-k="canto"></canvas>', 'var(--a)'),
        ('Control por voz sin conexión', '#0B0A26', '<canvas data-k="tomo"></canvas>', 'var(--p)'),
    ]
    descriptions = [
        'Lleva la asistencia, las calificaciones y los pagos de tus alumnos en un solo lugar.',
        'Una app para llevar tus finanzas personales con calma.',
        'Identifica 11 377 especies por su canto. Sin conexión, mori. v1 Pocket ocupa de 35 a 182 MB y supera a Perch 2.0, BirdNET+ V3.0, BirdMAE y ConvNeXT. Apache-2.0.',
        'Controla tu teléfono Android por voz, 100 % sin conexión y sin root. Aceleración en NPU Qualcomm Hexagon (~807 ms por toque, 91 ms voz local) en un APK de 43 MB.',
    ]
    apps = ''.join(f"""<article class="app" id="{a['k']}" style="--bk:{bk}">
 <div class="viz" style="--t:{color}" role="img" aria-label="{title}">{art}</div>
 {two_ink_wordmark(a['name'], bk)}<p>{description}</p>{link(a['link'], 'textlink')}</article>"""
                   for a, (title, color, art, bk), description in zip(APPS, visuals, descriptions))
    graphs = [('osc', 'Oscilograma de un canto', ''),
              ('pm', 'Partículas de PM₂.₅', ''),
              ('pascal', 'Triángulo de Pascal', '')]
    research = []
    for (topic, title, description, action), (kind, caption, extra) in zip(RES, graphs):
        if kind == 'pascal':
            description = ('Verificamos en Lean 4 tres teoremas del artículo de Peter Bala. '
                           'También encontramos un contraejemplo a una afirmación publicada.')
        research.append(f"""<article class="research">
 <figure class="viz" aria-label="{caption}"><canvas data-k="{kind}" aria-hidden="true"></canvas>{extra}</figure>
 <header><p class="topic">{topic}</p><h3>{esc(title)}</h3></header>
 <div><p>{esc(description)}</p><div class="acts">{link(action, 'textlink') if action else ''}{'<a class="textlink" href="https://huggingface.co/almost-normal-labs/mori-v1-pocket-global" rel="noopener">Hugging Face <span aria-hidden="true">→</span></a><a class="textlink" href="https://doi.org/10.5281/zenodo.25435501" rel="noopener">DOI Zenodo <span aria-hidden="true">→</span></a>' if kind == 'osc' else ''}</div></div></article>""")
    figs = '<div class="figs">' + ''.join(
        f'<div class="fig"><b class="num"><span class="k2" aria-hidden="true">{esc(n).replace(" ", "&nbsp;")}</span>'
        f'<span class="k1">{esc(n).replace(" ", "&nbsp;")}</span></b><p>{esc(d)}</p></div>' for n, d in FIGS) + '</div>'
    words = ['hibi.', 'zeni', 'mori.', 'tomo.', 'bioacústica', 'calidad del aire', 'matemáticas', 'ciencia abierta', 'casi normal']
    tape = ''.join(f'<span{" class=\"one\"" if w == "casi normal" else ""}>{esc(w)}</span>{mark(22, False)}' for w in words)
    lab = ''.join(f'<a href="{url}"><h3>{esc(title)} ↗</h3><p>{esc(desc)}</p></a>' for title, desc, url in LAB)
    body = head('Almost Normal Labs · Aplicaciones e investigación abierta',
                'Sitio del estudio Almost Normal Labs, de noche: portada que se imprime en dos tintas y responde al cursor, apps con visualizaciones vivas, cinta de palabras, investigación con gráficos interactivos y un símbolo cuya segunda tinta sigue al cursor. Landing de estudio, portafolio.',
                STYLE, night=True)
    body = body.replace('</header>', progress_wave() + '</header>', 1)
    body += f"""
<section class="cover">
 <canvas id="ondas" aria-hidden="true"></canvas>
 <div class="intro"><h1>Herramientas tranquilas.<br>Ciencia abierta.</h1>
 <p>Somos un estudio independiente en México. Creamos apps para la vida diaria e investigamos en IA, física y matemáticas.</p>
 <div class="acts"><a class="btn" href="#aplicaciones">Ver aplicaciones ↓</a>
 <a class="textlink" href="#investigacion">Investigación ↓</a></div></div>
</section>
<section class="band" id="aplicaciones"><h2>Aplicaciones</h2><div class="apps">{apps}</div></section>
<div class="tape" aria-hidden="true"><div class="mq">{tape}{tape}</div></div>
<section class="band" id="investigacion"><h2>Investigación abierta</h2>{''.join(research)}{figs}
<div class="bench-grid">
 <figure><img src="../graficas/03-resumen-5-continentes-nocturno.png" alt="mori. v1 y mori. v1 Pocket frente a Perch 2.0, BirdNET+ V3.0, BirdMAE y ConvNeXT en 5 sitios no vistos" loading="lazy"><figcaption>mori. v1 y mori. v1 Pocket frente a modelos base y BirdSet XCL (5 continentes, 3-view TTA).</figcaption></figure>
 <figure><img src="../graficas/02-tamano-vs-precision-nocturno.png" alt="Tamaño del modelo contra F1 por ventana en 5 continentes: mori. v1 Pocket en 182 MB" loading="lazy"><figcaption>Eficiencia: mori. v1 Pocket (182 MB INT8) logra más F1 que los modelos completos de 345–413 MB.</figcaption></figure>
</div></section>
<section class="band about" id="estudio">
 <div><h2>El estudio</h2><p>{ABOUT}</p>
 <p><strong>Erick Sandoval Flores</strong><br>Diseño, desarrollo e investigación</p>
 {symbol_live()}
 <p>El cobalto representa las herramientas y el rosa, la ciencia. Donde se cruzan aparece una tercera tinta. Ahí trabajamos.</p></div>
 <ul>{prin_li(lambda i: '')}</ul>
</section>
<section class="band"><h2>Del laboratorio</h2><div class="lab">{lab}</div></section>
</main>
<footer class="band"><canvas data-k="hilos" aria-hidden="true"></canvas>{logo(100, True, 'big')}
 <div class="frow"><nav aria-label="Enlaces"><a href="https://github.com/almost-normal-labs">GitHub ↗</a>
 <a href="https://usehibi.pages.dev/">hibi.</a><a href="https://github.com/almost-normal-labs/mori">mori.</a>
 <a href="https://github.com/almost-normal-labs/tomo">tomo.</a>
 <a href="index.html">Otras versiones</a><a href="#inicio">Volver arriba ↑</a></nav>
 <span>Estudio independiente · México · 2026</span></div>
</footer>"""
    # mismas señales que la v2 (de osc a mini) más mount
    signals = SIGNALS[:SIGNALS.index(' ondas(')] + SIGNALS[SIGNALS.index(' osc('):SIGNALS.index(' mini(')]
    signals += '};\n' + SIGNALS[SIGNALS.index('const mount='):SIGNALS.index('const attendance=')]
    signals = signals.replace('#FFD23F', '#F5E65B').replace('#17123F', '#14123A')
    html = page(body, signals + PRE + MOTION + FIELD + POST)
    for old, new in PALETTE.items():
        html = html.replace(old, new).replace(old.lower(), new)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'b-frecuencia-v3.html').write_text(html, encoding='utf-8')
    print('ok', (OUT / 'b-frecuencia-v3.html').stat().st_size // 1024, 'KB')


if __name__ == '__main__':
    build()
