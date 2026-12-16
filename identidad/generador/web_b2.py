"""Frecuencia, segunda versión. Ejecutar con py -3.14 identidad/generador/web_b2.py."""
from web_diseno import (ABOUT, APPS, CAL, CAL_CSS, LAB, OUT, RES, SIGNALS,
                        esc, head, link, logo, page, prin_li, symbol_live, wordmark)


STYLE = CAL_CSS + """
body{overflow-x:visible}
.top,.band,.cover{padding-inline:max(5vw,(100% - 1240px)/2)}
.top{padding-block:14px;gap:24px}
.top .logo{height:36px}
#pausa{display:flex;align-items:center;justify-content:center;font-size:0;width:46px;height:46px;border:1px solid var(--line);background:none}
#pausa:before{content:'';border-inline:4px solid;width:5px;height:16px}
#pausa[aria-pressed=true]:before{border:8px solid transparent;border-left:13px solid;width:0;height:0;margin-left:10px}
#pausa:hover,.btn:hover{background:var(--mix);color:var(--bg);transform:none}
#pausa:disabled{display:none}
.cover{position:relative;isolation:isolate;cursor:crosshair;height:clamp(590px,76svh,820px);padding-top:clamp(64px,10svh,118px)}
#ondas{position:absolute;inset:0;width:100%;height:100%;z-index:-1}
.intro{width:53%;pointer-events:none}
h1{font-size:clamp(36px,4.15vw,52px);letter-spacing:-.048em;line-height:1.04}
.intro p{margin:24px 0 28px;max-width:min(44ch,90%);text-wrap:pretty}
.acts{pointer-events:auto;width:fit-content;align-items:center;gap:22px}
a.btn{transition:none}
.textlink{display:inline-flex;align-items:center;gap:9px;min-height:46px;font-weight:740;text-decoration:none;border-bottom:1px solid var(--line)}
.textlink:hover,.frow a:hover{color:var(--mix)}
.tip{display:flex;align-items:center;gap:10px;position:absolute;bottom:24px;right:max(5vw,(100% - 1240px)/2);font-weight:600;font-size:16px}
.tip:before{content:'';width:7px;height:7px;border-radius:50%;background:var(--s);outline:1px solid var(--s);outline-offset:5px;margin-right:5px}
.quieto .tip{display:none}.quieto .cover{cursor:auto}
.band{border-top:1px solid var(--line);padding-block:clamp(56px,6vw,92px)}
h2{font-size:clamp(36px,4vw,48px);letter-spacing:-.045em}
h3{font-size:32px;letter-spacing:-.038em;line-height:1.08}
.apps,.lab,.about,.research{display:grid;gap:clamp(22px,3vw,48px)}
.apps{grid-template-columns:repeat(3,1fr);margin-top:42px}
.viz{position:relative;aspect-ratio:1.42;background:var(--t,#0B0A26);overflow:hidden;border-radius:16px}
.viz canvas{width:100%;height:100%;position:absolute;inset:0}
.cal{inset:8% 10%;gap:clamp(6px,.8vw,12px)}
.cal span{transition:none}
.wm{height:72px;width:auto;max-width:100%;margin:22px 0 10px}
.app{display:flex;flex-direction:column;align-items:flex-start}
.app .viz{width:100%}
.app p,.research p,.lab p,.about p{max-width:54ch;text-wrap:pretty}
.app p{margin-bottom:24px}
.app .textlink,.soon{margin-top:auto}
.soon{box-shadow:none;padding:0;font-weight:600;color:var(--mix)}
#investigacion h2{margin-bottom:44px}
.research{align-items:center;grid-template-columns:29fr 26fr 38fr;border-top:1px solid var(--line);padding-block:32px}
.research:last-child{padding-bottom:0}
.research .viz{aspect-ratio:1.8}
.research h3{overflow-wrap:anywhere}
.topic{font-weight:680;color:var(--mix);margin-bottom:9px}
.research .textlink{margin-top:12px}
.about,.lab{grid-template-columns:1fr 1fr}
.about p{margin-top:22px;max-width:42ch}
.sym{width:68%;max-width:340px;overflow:visible;margin:54px 0 70px 3%}
.about li{border-top:1px solid var(--line);padding:22px 0}
.about li p,.lab p{margin-top:10px}
.lab{margin-top:34px}
.lab a{text-decoration:none;border-top:1px solid var(--line);padding-top:24px}
.lab a:hover h3{color:var(--mix)}
.big{width:100%;height:auto;margin-bottom:36px}
.frow nav a{min-width:44px;justify-content:center}
@media(max-width:1050px){
 .top{gap:10px}.top nav a{padding-inline:9px}
 .research{grid-template-columns:38% 1fr;gap:16px 32px}
 .research .viz{grid-row:span 2;aspect-ratio:1.32}
 .research header{align-self:end}.research div{align-self:start}
}
@media(max-width:900px){
 .cover{height:auto;padding-top:48px;padding-bottom:clamp(310px,52vw,450px)}
 .intro{width:100%}.intro p{max-width:46ch}
 h1{font-size:clamp(32px,6.85vw,48px)}
 .apps{grid-template-columns:1fr;gap:46px}
 .app{display:grid;grid-template-columns:46% 1fr;gap:12px 32px;justify-items:start}
 .app .viz{grid-row:span 3;aspect-ratio:1.2}
 .app p,.wm{margin:0}.wm{height:58px;align-self:end}
 .app .textlink,.soon{margin:0;align-self:start}
 .about,.lab{grid-template-columns:1fr}.sym{margin:44px auto 66px}
}
@media(max-width:760px){
 .top{gap:2px;padding-block:8px 2px}.top nav{justify-content:space-between}
 .top nav a{padding:0}.top .logo{height:31px}
 html{scroll-padding-top:110px}
}
@media(max-width:600px){
 .top nav a:last-child{display:none}
 .intro p{margin:18px 0 22px}.acts{gap:14px;font-size:16px}
 .btn{padding:0 16px}
 .app,.research{display:flex;flex-direction:column;align-items:flex-start;gap:16px}
 .app .viz,.research .viz{width:100%;aspect-ratio:1.42}
 .wm{align-self:start}.research header{align-self:start}
 .lab{gap:34px}.tip{bottom:20px}
}
"""


# El campo tiene dos familias de curvas. La altura libre depende del texto real.
FIELD = r"""
const cover=document.querySelector('.cover'),c=document.querySelector('#ondas'),ctx=cv(c);
const mouse={x:0,y:0,strength:0,active:false},pulses=[];
let time=0,topSpace=0;
const measure=()=>{topSpace=document.querySelector('.acts').getBoundingClientRect().bottom-cover.getBoundingClientRect().top+26};
new ResizeObserver(()=>{measure();c.draw()}).observe(document.querySelector('.intro'));
function locate(e){
 const b=c.getBoundingClientRect();
 return {x:e.clientX-b.left,y:e.clientY-b.top};
}
cover.addEventListener('pointermove',e=>{
 if(!paused)Object.assign(mouse,locate(e),{active:true});
});
cover.addEventListener('pointerleave',()=>mouse.active=false);
cover.addEventListener('pointerdown',e=>{
 if(paused||e.target.closest('a'))return;
 pulses.push({...locate(e),start:time});
 if(pulses.length>5)pulses.shift();
});
const bell=v=>Math.exp(-v*v);
c.draw=()=>{
 const w=c.W,h=c.H,small=w<=900,n=small?11:17;
 const floor=small?topSpace:0,H=h-floor-58;
 ctx.clearRect(0,0,w,h);
 ctx.globalCompositeOperation='screen';
 ctx.lineWidth=H/(small?32:45);
 ctx.lineJoin='round';
 const paths=[new Path2D(),new Path2D(),new Path2D()];
 for(let i=0;i<n;i++){
  const f=i/(n-1),pink=i%2,phase=time*.52+f*2.7+pink*.85;
  const path=paths[i===n-5?2:pink];
  for(let X=-20;X<w+25;X+=4){
   const u=X/w;
   const peak=(small?.65:.784)+f*.16+.048*Math.sin(phase);
   const crest=bell((u-peak)/(small?.27:.155));
   const left=bell((u-.14-.07*Math.sin(phase))/(small?.25:.18));
   let y=floor+H*((small?.65:.88)+f*(small?.33:.26)
    -crest*((small?.53:.79)-f*(small?.24:.28))
    -left*(small?.28:.105)+.036*Math.sin(u*12+phase*1.6));
   if(mouse.strength>.01){
    const dx=X-mouse.x,dy=y-mouse.y;
    y+=mouse.strength*55*Math.tanh(dy/42)*Math.exp(-(dx*dx+dy*dy)/26000);
   }
   for(const p of pulses){
    const age=time-p.start,d=Math.hypot(X-p.x,y-p.y)-age*490;
    y+=Math.sin(d/18)*60*bell(d/68)*Math.exp(-age*.85);
   }
   const guard=small?1:1-ease(clamp((u-.49)/.18));
   const limit=topSpace*guard;
   if(y<limit+32)y=limit+32*Math.exp((y-limit-32)/32);
   const bottom=h-72+100*ease(clamp((w-X-Math.max(.05*w,(w-1240)/2)-225)/150));
   if(y>bottom-38)y=bottom-38*Math.exp((bottom-38-y)/38);
   if(X< -19)path.moveTo(X,y);else path.lineTo(X,y);
  }
 }
 paths.forEach((path,i)=>{
  if(i===2)ctx.globalCompositeOperation='source-over';
  ctx.strokeStyle=[C.p,C.s,C.a][i];ctx.stroke(path);
 });
};
measure();c.draw();
animate(c,dt=>{
 time+=dt;
 mouse.strength=lerp(mouse.strength,mouse.active?1:0,.11);
 while(pulses.length&&time-pulses[0].start>4)pulses.shift();
 c.draw();
});
"""



MOTION = r"""
// El espectrograma se dibuja completo incluso al pausar o cambiar el ancho.
VIZ.canto=(c,x)=>{
 let t=0;
 return {step(dt){t+=dt*.12},draw(){
  const w=c.W,h=c.H;
  x.clearRect(0,0,w,h);
  x.globalCompositeOperation='screen';
  for(let i=0;i<w;i+=3){
   const u=i/w+t,k=Math.floor(u*9),a=u*9-k;
   x.fillStyle=k%3?C.p:C.s;
   const freq=.57+.11*Math.sin(k*32)+.12*Math.sin(a*5+k)*a;
   for(let j=0;j<3;j++){
    x.globalAlpha=Math.pow(Math.sin(a*Math.PI),2)*(1-j*.28);
    x.fillRect(i,h*(freq-j*.17),3,h*(.07-j*.016));
   }
   x.globalAlpha=.32;
   for(let j=0;j<8;j++)x.fillRect(i,h*(.88+.09*Math.sin(i*43+j*72)),2,2);
  }
  x.globalAlpha=1;
 }};
};
document.querySelectorAll('[data-k]').forEach(el=>mount(el,el.dataset.k));
const days=[...document.querySelectorAll('.cal span')];
let beat=0;
function calendar(){
 days.forEach((day,i)=>{
  const pos=(i+35-Math.floor(beat))%35;
  day.className=pos===0?'u':pos<6?'':i%9===4?'x':'on';
 });
}
calendar();
animate(days[0].parentElement,dt=>{beat+=dt*3;calendar()});
const symbol=document.querySelector('.sym');
let angle=0;
animate(symbol,dt=>{
 angle+=dt*.78;
 symbol.style.setProperty('--ox',7+9*Math.sin(angle));
 symbol.style.setProperty('--oy',18+42*Math.sin(angle));
});
function pauseLabel(){
 pb.setAttribute('aria-label',pb.title=pb.textContent);
}
pauseLabel();
pb.addEventListener('click',pauseLabel);
const preference=matchMedia('(prefers-reduced-motion: reduce)');
function reduce(){
 pb.disabled=preference.matches;
 if(pb.disabled){paused=true;syncPause();pauseLabel()}
}
reduce();preference.addEventListener('change',reduce);
"""


def build():
    visuals = [
        ('Asistencia del mes', 'var(--p)', CAL),
        ('Gasto del mes', 'var(--s)', '<canvas data-k="zen"></canvas>'),
        ('Espectrograma de cantos', '#0B0A26', '<canvas data-k="canto"></canvas>'),
    ]
    descriptions = [
        'Lleva la asistencia, las calificaciones y los pagos de tus alumnos en un solo lugar.',
        'Una app para llevar tus finanzas personales con calma.',
        'Identifica 11 377 especies por su canto. Sin conexión, mori. v1 Pocket ocupa de 35 a 182 MB y está listo para Android, iOS y Python. Código abierto con licencia Apache-2.0.',
    ]
    apps = ''.join(f"""<article class="app" id="{a['k']}">
 <div class="viz" style="--t:{color}" role="img" aria-label="{title}">{art}</div>
 {wordmark(a['name'])}<p>{description}</p>{link(a['link'], 'textlink')}</article>"""
                   for a, (title, color, art), description in zip(APPS, visuals, descriptions))
    graphs = [('osc', 'Oscilograma de un canto'), ('pm', 'Partículas de PM₂.₅'),
              ('pascal', 'Triángulo de Pascal módulo 7')]
    research = []
    for (topic, title, description, action), (kind, caption) in zip(RES, graphs):
        if kind == 'pascal':
            description = ('Verificamos en Lean 4 tres teoremas del artículo de Peter Bala. '
                           'También encontramos un contraejemplo a una afirmación publicada.')
        research.append(f"""<article class="research">
 <figure class="viz" role="img" aria-label="{caption}"><canvas data-k="{kind}"></canvas></figure>
 <header><p class="topic">{topic}</p><h3>{esc(title)}</h3></header>
 <div><p>{esc(description)}</p>{link(action, 'textlink') if action else ''}</div></article>""")
    lab = ''.join(f'<a href="{url}"><h3>{esc(title)} ↗</h3><p>{esc(desc)}</p></a>'
                  for title, desc, url in LAB)
    body = head('Almost Normal Labs · Aplicaciones e investigación abierta',
                'Estudio independiente en México', STYLE, night=True)
    body += f"""
<section class="cover">
 <canvas id="ondas" aria-hidden="true"></canvas>
 <div class="intro"><h1>Herramientas tranquilas.<br>Ciencia abierta.</h1>
 <p>Somos un estudio independiente en México. Creamos apps para la vida diaria e investigamos en IA, física y matemáticas.</p>
 <div class="acts"><a class="btn" href="#aplicaciones">Ver aplicaciones ↓</a>
 <a class="textlink" href="#investigacion">Investigación ↓</a></div></div>
 <span class="tip">Toca para emitir una onda</span>
</section>
<section class="band" id="aplicaciones"><h2>Aplicaciones</h2><div class="apps">{apps}</div></section>
<section class="band" id="investigacion"><h2>Investigación abierta</h2>{''.join(research)}</section>
<section class="band about" id="estudio">
 <div><h2>El estudio</h2><p>{ABOUT}</p>
 <p><strong>Erick Sandoval Flores</strong><br>Diseño, desarrollo e investigación</p>
 {symbol_live()}<p>El cobalto representa las herramientas y el rosa, la ciencia. Donde se cruzan aparece una tercera tinta. Ahí trabajamos.</p></div>
 <ul>{prin_li(lambda i: '')}</ul>
</section>
<section class="band"><h2>Del laboratorio</h2><div class="lab">{lab}</div></section>
</main>
<footer class="band">{logo(100, False, 'big')}
 <div class="frow"><nav aria-label="Enlaces"><a href="https://github.com/almost-normal-labs">GitHub ↗</a>
 <a href="https://usehibi.pages.dev/">hibi.</a><a href="https://github.com/almost-normal-labs/mori">mori.</a>
 <a href="index.html">Otras versiones</a><a href="#inicio">Volver arriba ↑</a></nav>
 <span>Estudio independiente · México · 2026</span></div>
</footer>"""
    signals = SIGNALS[:SIGNALS.index(' ondas(')] + SIGNALS[SIGNALS.index(' osc('):SIGNALS.index(' mini(')]
    signals += '};\n' + SIGNALS[SIGNALS.index('const mount='):SIGNALS.index('const attendance=')]
    signals = signals.replace('#FFD23F', '#F5E65B').replace('#17123F', '#14123A')
    signals = signals.replace('let t=RM?99:0', 'let t=3.5')
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'b-frecuencia-v2.html').write_text(page(body, signals + MOTION + FIELD), encoding='utf-8')


if __name__ == '__main__':
    build()

