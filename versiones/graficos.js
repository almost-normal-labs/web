const pausa = document.querySelector('#pausa')
const preferencia = matchMedia('(prefers-reduced-motion: reduce)')
const dosPi = 2 * Math.PI
const {sin, cos, exp, pow} = Math
const azul = '#2f4bff', rosa = '#ff5aa8', sol = '#ffd23f', tinta = '#17123f', papel = '#f5f1e8'
let tiempo = 0, anterior = 0, detenido = false, canal = 0
let destinoX = 0, destinoY = 0, x = 0, y = 0
const portada = document.querySelector('.portada')
portada.addEventListener('pointermove', e => {
  const r = portada.getBoundingClientRect()
  destinoX = (e.clientX-r.x)/r.width-.5
  destinoY = (e.clientY-r.y)/r.height-.5
})
portada.addEventListener('pointerleave', () => destinoX = destinoY = 0)

function disco(c,a,b,r,color){
  c.beginPath()
  c.arc(a,b,r,0,dosPi)
  c.fillStyle=color
  c.fill()
}

// Las dos máscaras conservan una tercera tinta en la intersección.
const grano = new Image()
grano.onload = () => dibujar()
grano.src = 'recursos/grano.png'
const trama = document.createElement('canvas')
trama.width = trama.height = 12
const puntos = trama.getContext('2d')
puntos.fillStyle = papel
for (const [a,b] of [[0,0],[6,0],[3,6],[9,6]]) puntos.fillRect(a,b,1.6,1.6)
function paisaje(c,w,h,t){
  const mov = t*.58+x
  const franja = (fase) => {
    const p = new Path2D()
    p.moveTo(-1,h)
    for(let i=-1;i<w+4;i+=3){
      const u=i/w
      const borde = .5+.5*cos(dosPi*u)
      const nivel = .75-.42*borde+.151*sin(2.1*dosPi*u + fase + .67*sin(mov))+
                    .045*cos(3*dosPi*u+mov+fase)+y*.065
      p.lineTo(i,h*nivel)
    }
    p.lineTo(w+3,h)
    p.closePath()
    return p
  }
  const a = franja(2.9), b = franja(.08)
  const r=Math.min(h*.285,w*.085)
  const cx=w*(.815+.018*cos(mov)+x*.04),cy=h*(.32+.05*sin(mov))
  disco(c,cx,cy,r,sol)
  c.fillStyle=rosa
  c.fill(b)
  c.save()
  c.clip(b)
  disco(c,cx,cy,r,'#ff853d')
  c.restore()
  c.fillStyle=azul
  c.fill(a)
  c.save()
  c.clip(a)
  c.fillStyle='#321ba9'
  c.fill(b)
  c.restore()
  // Trama de impresión en el borde de cada onda.
  c.save()
  c.clip(b)
  c.globalAlpha=.3
  c.fillStyle=c.createPattern(trama,'repeat')
  c.fillRect(0,0,w,h)
  c.restore()
  c.save()
  c.translate(w*.125+x*24,h*.19)
  c.rotate(t*.35)
  c.fillStyle=sol
  for(let n=0;n<6;n++){
    c.fillRect(-r*.39,-r*.06,r*.78,r*.12)
    c.rotate(Math.PI/6)
  }
  c.restore()
  if(grano.naturalWidth){
    c.globalCompositeOperation='source-atop'
    c.globalAlpha=.16
    c.fillStyle=c.createPattern(grano,'repeat')
    c.fillRect(0,0,w,h)
  }
}

function ondas(c,w,h,t,noche){
  const linea = c.createLinearGradient(0,0,w,0)
  linea.addColorStop(0,noche?'#667dff':azul)
  linea.addColorStop(.35,noche?'#9c92ff':'#665aff')
  linea.addColorStop(.64,noche?'#ff75bf':'#db2884')
  linea.addColorStop(1,noche?'#ffe65b':'#ff8036')
  c.strokeStyle=linea
  c.lineWidth=Math.max(.85,w/560)
  for(let i=0;i<72;i++){
    const v=i/71
    c.beginPath()
    for(let j=0;j<=180;j++){
      const u=j/180
      const env=pow(sin(Math.PI*u),.84)
      const altura=.5+.22*(v-.5)+env*(.208*sin(8*u+3*v+t*.62+x*3)
                +.112*cos(14*u-4*v+t*.46)+.066*sin(17*u+v*5-t*.84)+y*.085)
      c.lineTo(w*(.025+.95*u),h*altura)
    }
    c.globalAlpha=.5+.47*sin(v*Math.PI)
    c.stroke()
  }
  c.globalAlpha=1
}
function particulas(c,w,h,t,noche){
  const colores=[noche?'#8898ff':azul,rosa,noche?sol:'#f18b24']
  for(let i=0;i<65;i++)for(let j=0;j<38;j++){
    const u=i/64, v=j/37
    const g=sin(u*9+t+x*4+v*4)+cos(v*8+t*.48-u*6)
    const px=w*(.08+u*.84+.035*g)
    const py=h*(.23+v*.55+.085*g+.048*sin(t*.8+u*13+v*3)+y*.14)
    disco(c,px,py,(1.75+.58*g)*w/620,colores[g>.95?2:g>-.4?1:0])
  }
}
function orbitas(c,w,h,t,noche){
  c.save()
  c.translate(w/2,h/2)
  c.rotate(t*.08)
  const r=Math.min(w,h)*.43
  for(let i=0;i<48;i++){
    c.rotate(Math.PI/48)
    c.beginPath()
    c.strokeStyle=i<24?(noche?'#8e9aff':azul):rosa
    c.ellipse(0,0,r*(.87+.12*sin(i*.4+t)),r*(.38+.21*cos(i*.4+t*.6+x*4)),0,0,dosPi)
    c.stroke()
    if(i%8===0)disco(c,r*(.87+.12*sin(i*.4+t)),0,4,sol)
  }
  c.restore()
}
function taller(c,w,h,t,tipo){
  const r=Math.min(w,h)
  c.translate(w/2,h/2)
  if(tipo==='flor'){
    c.rotate(t*.27+x*.6)
    for(let i=0;i<14;i++){
      c.rotate(dosPi/14)
      c.beginPath()
      c.ellipse(0,-.247*r,r*(.078+.012*cos(t*1.2)),r*.194,0,0,dosPi)
      c.fillStyle=papel
      c.fill()
    }
    disco(c,0,0,r*.13,sol)
    disco(c,0,0,r*.064,rosa)
  }else if(tipo==='orbital'){
    c.rotate(t*.19)
    for(let i=0;i<10;i++){
      c.rotate(Math.PI/10)
      c.beginPath()
      c.ellipse(0,0,r*.435,r*(.18+.05*sin(t+x)),0,0,dosPi)
      c.lineWidth=r*.01
      c.strokeStyle=tinta
      c.stroke()
    }
    disco(c,0,0,r*.128,sol)
    disco(c,.38*r,0,r*.055,papel)
  }else{
    c.rotate(-.55)
    for(let i=-10;i<=10;i++){
      c.beginPath()
      for(let j=-110;j<=110;j++){
        const u=j/100
        c.lineTo(u*r,r*(i*.085+.113*sin(u*7+t*.85+i*.23+x*3)))
      }
      c.strokeStyle=[sol,azul,papel,rosa][(i+12)%4]
      c.lineWidth=.056*r
      c.stroke()
    }
  }
}

function investigacion(c,w,h,t,i,noche){
  const color=noche?'#8794ff':azul
  if(i===0){
    for(let j=0;j<48;j++){
      let a=(.11+.78*pow(sin(j*.14),4))*(.42+.58*Math.abs(sin(.57*j+t*1.6)))
      c.fillStyle=j>24?rosa:color
      c.fillRect(j*w/48,h*(1-a)/2,w/75,a*h)
    }
  }else if(i===1){
    for(let j=0;j<94;j++){
      const a=(j*.618+t*(.017+j%3*.01))%1
      disco(c,a*w,h*(.5+.31*sin(j*8.4+t*.55)+.09*cos(a*9+t)),1.2+j%4*.7,[color,rosa,sol][j%3])
    }
  }else{
    for(let k=0;k<3;k++){
      c.beginPath()
      for(let j=0;j<=320;j++){
        const a=j*dosPi/320
        c.lineTo(w*(.5+.47*sin(3*a+t*.29+k*.28)),h*(.5+.42*sin(4*a)))
      }
      c.strokeStyle=[color,rosa,color][k]
      c.lineWidth=1.3
      c.stroke()
    }
  }
}

const dibujos = [...document.querySelectorAll('canvas')].map(lienzo => {
  const c=lienzo.getContext('2d', {willReadFrequently: lienzo.parentElement.classList.contains('paisaje')})
  const clase=lienzo.parentElement.classList
  const indice=[...document.querySelectorAll('.mini')].indexOf(lienzo)
  const pintar = clase.contains('paisaje') ? paisaje :
    clase.contains('visor') ? (...args)=>[ondas,particulas,orbitas][canal](...args) :
    indice>=0 ? (c,w,h,t,n)=>investigacion(c,w,h,t,indice,n) :
    (c,w,h,t)=>taller(c,w,h,t,clase[1])
  return {lienzo,c,pintar,visible:true}
})
function dibujar(){
  for(const d of dibujos){
    if(!d.visible) continue
    const {lienzo,c,pintar}=d
    const w=lienzo.clientWidth,h=lienzo.clientHeight
    if(!w || !h)continue
    const escala=Math.min(devicePixelRatio,2)
    if(lienzo.width!==Math.round(w*escala)||lienzo.height!==Math.round(h*escala)){
      lienzo.width=Math.round(w*escala)
      lienzo.height=Math.round(h*escala)
    }
    c.save()
    c.scale(escala,escala)
    c.clearRect(0,0,w,h)
    pintar(c,w,h,tiempo,raiz.dataset.modo==='nocturno')
    c.restore()
  }
}
const vista = new IntersectionObserver(entradas=>{
  for(const e of entradas) dibujos.find(d=>d.lienzo===e.target).visible=e.isIntersecting
  dibujar()
})
dibujos.forEach(d=>vista.observe(d.lienzo))
let fotograma
function animar(ahora){
  if(ahora-anterior>=1000/40){
    tiempo+=Math.min(.05,(ahora-anterior)/1000)
    anterior=ahora
    x+=(destinoX-x)*.08
    y+=(destinoY-y)*.08
    dibujar()
  }
  fotograma=requestAnimationFrame(animar)
}
function detener(valor){
  detenido=valor
  raiz.classList.toggle('pausa',valor)
  pausa.setAttribute('aria-pressed',valor)
  pausa.title=valor?'Reanudar animaciones':'Pausar animaciones'
  cancelAnimationFrame(fotograma)
  dibujar()
  if(!valor)fotograma=requestAnimationFrame(animar)
}
pausa.hidden=false
pausa.onclick=()=>detener(!detenido)
preferencia.onchange=()=>detener(preferencia.matches)
detener(preferencia.matches)
window.addEventListener('resize',dibujar)
modo.addEventListener('click',dibujar)
const canales=document.querySelectorAll('.canales button')
canales.forEach((b,i)=>b.onclick=()=>{
  canal=i
  canales.forEach((boton,j)=>boton.setAttribute('aria-pressed',j===i))
  dibujar()
})
const mezcla=document.querySelector('#mezclar')
if(mezcla) mezcla.onclick=()=>{
  const mosaico=document.querySelector('.mosaico')
  const piezas=[...mosaico.children]
  const posiciones=piezas.map(p=>p.getBoundingClientRect())
  const orden=Math.random()>.5?[2,0,3,1]:[3,2,0,1]
  orden.forEach(i=>mosaico.append(piezas[i]))
  if(!detenido)piezas.forEach((p,i)=>{
    const r=p.getBoundingClientRect()
    const a=posiciones[i]
    p.animate([{transform:'translate('+(a.x-r.x)+'px,'+(a.y-r.y)+'px) scale(.94)'},{transform:'none'}],{duration:580,easing:'cubic-bezier(.2,.72,.22,1)'})
  })
}
const entrada=new IntersectionObserver(entradas=>{
  for(const e of entradas)if(e.isIntersecting){
    e.target.classList.add('aparece')
    entrada.unobserve(e.target)
  }
})
document.querySelectorAll('article,.linea,#estudio').forEach(el=>entrada.observe(el))

