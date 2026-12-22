/* Enjambre 3D: cuatro objetos que se deshacen en bolitas y se vuelven a armar en el siguiente.
   Necesita three.min.js. Lo usa a6.html (fuente: identidad/generador/ronda2/a6.txt).
   La bolita 0 es siempre la amarilla: la excepción que pasa de un objeto a otro. */
const Enjambre3D=(canvas,{RM=false,fondos,chico=false})=>{
THREE.ColorManagement.legacyMode=false;
const T=THREE,TAU=Math.PI*2,N=chico?900:1500,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),V3=(...a)=>new T.Vector3(...a),su=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const R=new T.WebGLRenderer({canvas,antialias:true,alpha:true});R.outputEncoding=T.sRGBEncoding;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
const E=new T.Scene(),K=new T.PerspectiveCamera(26,1,.1,80),G=new T.Group();E.add(G);
E.add(new T.HemisphereLight('#ffffff','#f0d3dc',.84));
const sol=new T.DirectionalLight('#fff3dd',.98);sol.position.set(-4.5,9,6.5);sol.castShadow=true;sol.shadow.mapSize.set(chico?1024:2048,chico?1024:2048);Object.assign(sol.shadow.camera,{left:-4.6,right:4.6,top:4.6,bottom:-4.6,near:1,far:24});sol.shadow.bias=-.0005;sol.shadow.normalBias=.025;sol.shadow.radius=5;E.add(sol);
const lu=new T.DirectionalLight('#b9c6ff',.28);lu.position.set(6,3,-5);E.add(lu);

/* ---- disolver: cada objeto tiene su solidez de 0 a 1 ---- */
const U=[0,0,0,0].map(()=>({value:0}));let ob=0;
const disuelve=(m,u)=>{m.onBeforeCompile=s=>{s.uniforms.uS=u;s.vertexShader='varying vec3 vPd;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvPd=(modelMatrix*vec4(position,1.)).xyz;');
 s.fragmentShader=`varying vec3 vPd;uniform float uS;
float hh(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float rr(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}
`+s.fragmentShader.replace('#include <clipping_planes_fragment>','#include <clipping_planes_fragment>\nif(uS<.999&&rr(vPd*6.)*.96+.02>uS)discard;')};return m};
const mats=new Map(),mat=(c,r=.5)=>{const k=ob+c+r;if(!mats.has(k))mats.set(k,disuelve(new T.MeshStandardMaterial({color:c,roughness:r}),U[ob]));return mats.get(k)};
const matV=(r=.5)=>disuelve(new T.MeshStandardMaterial({vertexColors:true,roughness:r}),U[ob]);
const prof=U.map(u=>disuelve(new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking}),u));
const M=(g,c,p=[0,0,0],r)=>{const m=new T.Mesh(g,c.isMaterial?c:mat(c,r));m.position.set(...p);m.castShadow=m.receiveShadow=true;m.customDepthMaterial=prof[ob];return m};
const esf=(r,c,p,e)=>{const m=M(new T.SphereGeometry(r,40,28),c,p);e&&m.scale.set(...e);return m},cil=(a,b,h,c,p,n=40)=>M(new T.CylinderGeometry(a,b,h,n),c,p);
const bloque=(w,h,d,r,c,p)=>{const b=.045,W=w/2-r-b,H=h/2-r-b,s=new T.Shape();s.absarc(W,H,r,0,TAU/4);s.absarc(-W,H,r,TAU/4,TAU/2);s.absarc(-W,-H,r,TAU/2,TAU*.75);s.absarc(W,-H,r,TAU*.75,TAU);const g=new T.ExtrudeGeometry(s,{depth:d-2*b,bevelEnabled:true,bevelSize:b,bevelThickness:b,bevelSegments:5,curveSegments:10});g.translate(0,0,-d/2+b);return M(g,c,p)};
const pinta=(g,f)=>{const p=g.attributes.position,a=new Float32Array(p.count*3),c=new T.Color();for(let i=0;i<p.count;i++){f(c,p.getX(i),p.getY(i),p.getZ(i),i);c.toArray(a,i*3)}g.setAttribute('color',new T.BufferAttribute(a,3))};
const col=c=>new T.Color(c),P2=(...a)=>a.map(q=>new T.Vector2(...q));

/* ---- los cuatro objetos. Cada uno devuelve cómo se mueve y dónde van sus bolitas ---- */
const ave=g=>{const p=new T.Group();p.position.set(0,.98,0);g.add(p);
 /* cuerpo y cabeza son una sola superficie */
 const sd=v=>{const e=Math.hypot((v.x+.12)/1.08,(v.y-.72)/.8,v.z/.78),a=(e-1)*.8,b=Math.hypot(v.x-.62,v.y-1.42,v.z)-.56,c=Math.hypot((v.x+1.02)/.5,(v.y-.78)/.24,v.z/.3),d=(c-1)*.25,mn=(a,b,k)=>{const h=cl(.5+.5*(b-a)/k);return b+(a-b)*h-k*h*(1-h)};return mn(mn(a,b,.42),d,.3)};
 const ge=new T.SphereGeometry(1,150,110),po=ge.attributes.position,no=ge.attributes.normal,o=V3(.02,.9,0),d=V3(),v=V3(),h=.004;
 for(let i=0;i<po.count;i++){d.fromBufferAttribute(po,i).normalize();let r=.05;for(let k=0;k<60;k++){v.copy(o).addScaledVector(d,r);const e=sd(v);r-=e*.6;if(Math.abs(e)<.0005)break}v.copy(o).addScaledVector(d,r);po.setXYZ(i,v.x,v.y,v.z);const n=V3(sd(V3(v.x+h,v.y,v.z))-sd(V3(v.x-h,v.y,v.z)),sd(V3(v.x,v.y+h,v.z))-sd(V3(v.x,v.y-h,v.z)),sd(V3(v.x,v.y,v.z+h))-sd(V3(v.x,v.y,v.z-h))).normalize();no.setXYZ(i,n.x,n.y,n.z)}
 const az=col('#2F4BFF'),pe=col('#FFF1DE');pinta(ge,(c,x,y,z)=>c.copy(az).lerp(pe,su(.035,-.035,Math.hypot((x-.62)/.72,(y-.5)/.74,z/.62)-1)));p.add(M(ge,matV(.55)));
 for(const s of[-1,1]){p.add(esf(.082,'#17123F',[.86,1.56,s*.475]));p.add(esf(.024,'#ffffff',[.905,1.595,s*.545]));
  const w=new T.Group();[[0,0,.86,.4,'#2F1AA8',0],[-.33,-.17,.74,.29,'#4A36D6',.05],[-.6,-.31,.58,.2,'#7C8CFF',.09]].forEach(([x,y,l,a,c,z])=>{const f=esf(1,c,[x,y,s*(.0-z*.5)],[l,a,.12]);f.rotation.z=.3;w.add(f)});w.position.set(-.18,.8,s*.77);w.rotation.x=-s*.16;p.add(w);(p.userData.a||=[]).push([w,s])}
 [-.2,0,.2].forEach((a,i)=>{const f=esf(1,i===1?'#3D2BC4':'#2F1AA8',[-1.55,.86-Math.abs(a)*.12,a*.9],[.56,.055,.15]);f.rotation.set(0,a*1.4,-.2);p.add(f)});
 const pico=(l,r,c)=>{const q=M(new T.LatheGeometry(P2([r,0],[r*.78,l*.38],[r*.46,l*.7],[r*.16,l*.93],[0,l]),28),c);q.rotation.z=-TAU/4;return q};
 const pa=new T.Group(),pb=new T.Group();pa.add(pico(.44,.17,'#FFD23F'));pa.scale.y=.8;pb.add(pico(.34,.13,'#F2A93B'));pb.scale.y=.7;pa.position.set(1.12,1.45,0);pb.position.set(1.1,1.37,0);p.add(pa,pb);
 for(const z of[-.24,.24]){g.add(cil(.034,.034,.62,'#F2A93B',[.06,.82,z],14));for(const a of[-.5,0,.5]){const q=M(new T.CapsuleGeometry(.04,.2,6,12),'#F2A93B',[.06+Math.cos(a)*.11,.57,z+Math.sin(a)*.11]);q.rotation.set(0,-a,TAU/4);g.add(q)}}
 const ra=cil(.19,.215,3.5,'#6E3F2C',[0,.35,0],28);ra.rotation.z=TAU/4;g.add(ra);for(const s of[-1,1])for(const[r,c,k]of[[s>0?.172:.196,'#D9A877',0],[.1,'#B9804F',.006],[.045,'#D9A877',.012]]){const q=cil(r,r,.02,c,[s*(1.745+k),.35,0],28);q.rotation.z=TAU/4;g.add(q)}
 const br=cil(.07,.1,.7,'#6E3F2C',[-1.15,.6,.12],18);br.rotation.set(.35,0,.5);g.add(br);
 const n=chico?34:46;let can=-9;
 return{n,toca:t=>can=t,v:(t,dt)=>{const k=RM?0:su(0,.06,t-can)*su(1.4,1.25,t-can);pb.rotation.z=-k*(.18+.22*Math.abs(Math.sin(t*19)));pa.rotation.z=k*.13;p.rotation.z=Math.sin(t*1.1)*.025+k*.07;for(const[w,s]of p.userData.a)w.rotation.x=-s*(.16+k*.16*(1+Math.sin(t*24)));p.position.y=.98+Math.sin(t*2.2)*.012},
  /* el canto: una onda de bolitas que sale del pico y rodea al ave */
  b:(i,t,o)=>{const f=i/(n-1),a=.12+f*2.72,on=su(0,.3,t-can-f*.8)*su(1.7,1,t-can-f*.8),am=(.055+on*.3)*Math.sin(Math.PI*cl(f*1.04+.03)),r=2.03+am*Math.sin(f*38-t*3.2);const e=i===0?(t*.045)%1:f,A=i===0?.12+e*2.72:a,r2=i===0?2.36:r;o.set(.05+Math.cos(A)*r2,1.62+Math.sin(A)*r2*.86,.15);return i===0?.075:.026+.034*Math.sin(Math.PI*f)+on*.012},color:i=>i?'#FFF6E8':'#FFD23F'}};
const pelo=g=>{const h=new T.Group();g.add(h);const C=new T.CatmullRomCurve3([[-7,-.1,1.2],[-4.4,.35,.7],[-2.3,.78,.25],[-.5,1.35,0],[.7,2.35,-.1],[1.5,3.9,-.2],[2,5.8,-.3],[2.3,8,-.4]].map(q=>V3(...q))),RA=.38,nu=chico?620:900,nv=chico?48:72,f=C.computeFrenetFrames(nu,false);
 const po=[],co=[],ix=[],osc=col('#46251F'),cla=col('#7F4C3B'),c=new T.Color(),v=V3();
 for(let i=0;i<=nu;i++){const u=i/nu,q=C.getPointAt(u);for(let j=0;j<=nv;j++){const a=(j%nv)/nv*TAU,w=u*112+.9*Math.sin(a+u*19)+.55*Math.sin(a*2+1.3+u*61)+.22*Math.sin(a*5+u*97),k=w-Math.floor(w),r=RA*(1-.03*k*su(0,.03,u)*su(1,.97,u));v.copy(q).addScaledVector(f.normals[i],Math.cos(a)*r).addScaledVector(f.binormals[i],Math.sin(a)*r);po.push(v.x,v.y,v.z);c.copy(cla).lerp(osc,su(0,.3,k)*.92);co.push(c.r,c.g,c.b);if(i<nu&&j<nv){const m=i*(nv+1)+j;ix.push(m,m+1,m+nv+1,m+1,m+nv+2,m+nv+1)}}}
 const ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(po,3));ge.setAttribute('color',new T.Float32BufferAttribute(co,3));ge.setIndex(ix);ge.computeVertexNormals();const no=ge.attributes.normal;for(let i=0;i<=nu;i++){const a=i*(nv+1),b=a+nv;v.set(no.getX(a)+no.getX(b),no.getY(a)+no.getY(b),no.getZ(a)+no.getZ(b)).normalize();no.setXYZ(a,v.x,v.y,v.z);no.setXYZ(b,v.x,v.y,v.z)}
 const mt=matV(.34);mt.side=T.DoubleSide;h.add(M(ge,mt));
 for(const e of[0,1]){const q=C.getPointAt(e),ta=C.getTangentAt(e).multiplyScalar(e?1:-1);[[RA*.995,'#5A3129',0],[RA*.9,'#A9705A',.008],[RA*.3,'#3A1F1B',.016]].forEach(([r,k,z])=>{const m=M(new T.CylinderGeometry(r,r,.03,48),k,q.clone().addScaledVector(ta,z).toArray());m.quaternion.setFromUnitVectors(V3(0,1,0),ta);h.add(m)})}
 const n=chico?50:84,Q=C.getSpacedPoints(120),r25=RA*2.5/70,PT=[-1.35,2.55,.7],D=Array.from({length:n},(_,i)=>{const a=i*2.399963,r=.7+((i*37)%100)/100*1.55,p=V3(Math.cos(a)*r,.35+((i*53)%100)/100*3.1,Math.sin(a)*r*.8+.2);let m=9,q0;for(const q of Q){const d=q.distanceTo(p);if(d<m){m=d;q0=q}}if(m<RA+.2)p.sub(q0).setLength(RA+.2+(i%7)*.06).add(q0);return p});D[0].set(...PT);
 let so=-9;return{n,toca:t=>so=t,v:t=>{h.position.y=Math.sin(t*.9)*.035},r25,punto:()=>V3(...PT),pelo:()=>C.getPointAt(.53),
  b:(i,t,o)=>{const d=D[i],k=su(0,.25,t-so)*su(3,.4,t-so);if(!i){o.copy(d);o.y+=Math.sin(t*.8)*.04;return r25*1.02}const a=k*1.1*(1+i%3*.3)+t*.05,x=d.x*Math.cos(a)-d.z*Math.sin(a)*.8,z=d.x*Math.sin(a)*.8+d.z*Math.cos(a);o.set(x+Math.sin(t*.6+i)*.05,d.y+Math.sin(t*.75+i*1.7)*.07+k*.3*Math.sin(i),z);return r25},color:i=>i?'#17123F':'#FFD23F'}};
const primos=g=>{const L=[3,5,7,11,13,17,19,23],RB=.155,F=[];
 const tex=(n,f)=>{const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');x.fillStyle=f;x.fillRect(0,0,256,256);x.fillStyle='#fff';x.font='860 190px "Albert Sans",sans-serif';x.letterSpacing='-10px';x.textAlign='center';x.textBaseline='alphabetic';const m=x.measureText(n);x.fillText(n,123,128+(m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/2);const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;t.anisotropy=8;return t};
 L.forEach((n,i)=>{const u=!i,h=u?1.2:1.2+i*.225,w=new T.Group(),q=new T.Group(),c=u?'#FF4F2E':['#2F1AA8','#3A24BE'][i%2];q.add(bloque(.535,h,.3,.065,c,[0,h/2,0]));const m=new T.Mesh(new T.PlaneGeometry(.44,.44),disuelve(new T.MeshStandardMaterial({map:tex(n,c),roughness:.5}),U[ob]));m.position.set(0,h-.34,.1505);m.receiveShadow=true;q.add(m);
  const x=-1.6+i*.51;w.position.set(u?-1.98:x,0,u?.55:.62-1.05*Math.sin((x+1.3)*.72));w.rotation.y=u?.1:-x*.07;if(u)q.position.x=.27;w.add(q);if(u){w.rotation.z=.34}g.add(w);F.push({w,h,q,i})});
 let sa=-9;const salto=(i,t)=>{const k=(t-sa-i*.07)/.5;return k>0&&k<1?Math.sin(k*Math.PI):0};
 return{n:L.length,toca:t=>sa=t,v:t=>{F.forEach((f,i)=>{if(i)f.w.position.y=salto(i,t)*.22;else f.w.rotation.z=.34+Math.sin(t*1.7)*.02+(RM?0:.16*Math.sin(Math.min(8,(t-sa))*9)*Math.exp(-Math.min(8,t-sa)*2.2))})},
  b:(i,t,o)=>{const f=F[i];if(!i){const e=t-sa,k=RM?0:Math.max(0,1-e/2.2);o.set(-1.95+Math.sin(t*.7)*.07+Math.sin(e*3)*k*.16,RB,1.25+Math.cos(t*.5)*.04);return RB}o.copy(f.w.position);o.y+=f.h+RB*.97+salto(i-.6,t)*.34;return RB},color:i=>i?'#FFF6E8':'#FFD23F'}};
const logo=g=>{const s=new T.Shape(),f=y=>26-y;s.moveTo(-54,f(28));s.quadraticCurveTo(-26,f(4),0,f(20));s.quadraticCurveTo(26,f(36),54,f(15));s.lineTo(54,f(37));s.quadraticCurveTo(27,f(59),0,f(42));s.quadraticCurveTo(-27,f(25),-54,f(50));s.closePath();
 const ge=new T.ExtrudeGeometry(s,{depth:20,bevelEnabled:true,bevelSize:1.3,bevelThickness:1.3,bevelSegments:5,curveSegments:48}),e=.0345,a=M(ge,'#2F4BFF',[-.12,2.05,-.5]),b=M(ge,'#FF5AA8',[.12,1.12,0]);a.scale.setScalar(e);b.scale.setScalar(e);g.add(a,b);
 const RB=.2,q=(p0,p1,p2,t)=>(1-t)**2*p0+2*t*(1-t)*p1+t*t*p2,dq=(p0,p1,p2,t)=>2*(1-t)*(p1-p0)+2*t*(p2-p1);let sa=-9;
 return{n:1,toca:t=>sa=t,v:t=>{a.position.y=2.05+Math.sin(t*1.05)*.07;b.position.y=1.12+Math.sin(t*1.05+1.2)*.07},
  b:(i,t,o)=>{const w=.5+.44*Math.sin(t*.62),l=w<.5,k=l?w*2:w*2-1,X=l?[-54,-26,0]:[0,26,54],Y=l?[-2,22,6]:[6,-10,11],x=q(...X,k),y=q(...Y,k),dx=dq(...X,k),dy=dq(...Y,k),m=Math.hypot(dx,dy),j=cl((t-sa)/.9);o.set(a.position.x+x*e-dy/m*(RB+.045),a.position.y+y*e+dx/m*(RB+.045)+(RM?0:Math.sin(j*Math.PI)*.9),a.position.z+10*e);return RB},color:()=>'#FFD23F'}};

/* ---- base ---- */
const base=new T.Mesh(new T.LatheGeometry(P2([0,-.32],[2.65,-.32],[2.692,-.3],[2.7,-.26],[2.7,-.07],[2.697,-.045],[2.685,-.022],[2.663,-.007],[2.635,0],[2.6,0],[0,0]),120),new T.MeshStandardMaterial({roughness:.75}));base.receiveShadow=base.castShadow=true;E.add(base);
const suelo=new T.Mesh(new T.PlaneGeometry(40,40),new T.ShadowMaterial({color:'#17123F',opacity:.13}));suelo.rotation.x=-TAU/4;suelo.position.y=-.33;suelo.receiveShadow=true;E.add(suelo);
/* ---- objetos y puntos de su superficie ---- */
const O=[ave,pelo,primos,logo].map((f,j)=>{ob=j;const g=new T.Group();G.add(g);const o=f(g);o.g=g;o.v(0,0);g.updateMatrixWorld(true);
 const tr=[],a=V3(),b=V3(),c=V3(),x=V3();let sum=0;g.traverse(m=>{if(!m.isMesh||m.material.map)return;const p=m.geometry.attributes.position,ix=m.geometry.index,nt=(ix?ix.count:p.count)/3,co=m.geometry.attributes.color,salta=Math.max(1,Math.floor(nt/9000));for(let i=0;i<nt;i+=salta){const q=[0,1,2].map(k=>ix?ix.getX(i*3+k):i*3+k);a.fromBufferAttribute(p,q[0]).applyMatrix4(m.matrixWorld);b.fromBufferAttribute(p,q[1]).applyMatrix4(m.matrixWorld);c.fromBufferAttribute(p,q[2]).applyMatrix4(m.matrixWorld);x.copy(b).sub(a).cross(c.clone().sub(a));sum+=x.length()*salta;tr.push([sum,(a.x+b.x+c.x)/3,(a.y+b.y+c.y)/3,(a.z+b.z+c.z)/3,co?[co.getX(q[0]),co.getY(q[0]),co.getZ(q[0])]:m.material.color.toArray()])}});
 o.p=new Float32Array(N*3);o.c=new Float32Array(N*3);const or=Array.from({length:N},(_,i)=>i);for(let i=N-1;i>0;i--){const k=Math.floor(Math.random()*(i+1));[or[i],or[k]]=[or[k],or[i]]}
 let k=0;for(let i=0;i<N;i++){const s=(i+Math.random())/N*sum;while(k<tr.length-1&&tr[k][0]<s)k++;const q=tr[k],n=or[i]*3;o.p.set(q.slice(1,4),n);o.c.set(q[4],n)}
 g.visible=false;return o});
O.forEach(o=>{for(let i=0;i<o.n;i++)o.c.set(col(o.color(i)).toArray(),i*3)});
/* ---- bolitas ---- */
const Bo=new T.InstancedMesh(new T.SphereGeometry(1,chico?12:16,chico?9:12),new T.MeshStandardMaterial({roughness:.45}),N);Bo.castShadow=Bo.receiveShadow=true;Bo.frustumCulled=false;G.add(Bo);Bo.instanceColor=new T.InstancedBufferAttribute(new Float32Array(N*3),3);
const pos=new Float32Array(N*3),vel=new Float32Array(N*3),tam=new Float32Array(N),az=Float32Array.from({length:N},()=>Math.random()),MX=Bo.instanceMatrix.array,CO=Bo.instanceColor.array;
for(let i=0;i<N;i++){const a=Math.random()*TAU,r=1+Math.random()*2;pos.set([Math.cos(a)*r,.3+Math.random()*3.6,Math.sin(a)*r*.7],i*3);tam[i]=.045;CO.set(O[0].c.subarray(i*3,i*3+3),i*3)}
/* aro que señala la partícula */
const aro=new T.Mesh(new T.TorusGeometry(.105,.0085,10,56),new T.MeshBasicMaterial({color:'#17123F'}));aro.visible=false;G.add(aro);
const lente=new T.Mesh(new T.CircleGeometry(.1,48),aro.material);lente.position.z=-.03;aro.add(lente);
const fo=fondos.map(col),fa=fo[0].clone(),bl=col('#ffffff'),S=[0,0,0,0],tv=V3(),bv=V3();
let cual=-1,desde=0,t=0,ry=0,vy=0,arr=false,vuelta=0,W=1,H=1;
const listo=()=>cual>=0?S[cual]:0;
const ve=i=>{if(i===cual)return;const antes=cual;cual=i;desde=0;if(RM){S.fill(0);if(i>=0)S[i]=1}else if(antes>=0&&i>=0)vuelta+=i>antes?-TAU:TAU};
const paso=(dt,quieto)=>{if(!RM&&!quieto)t+=dt;else if(cual>=0&&O[cual].vivo>0)t+=dt;if(cual>=0&&O[cual].vivo>0)O[cual].vivo-=dt;desde+=dt;
 S.forEach((s,j)=>{const m=j===cual&&(RM||desde>1.25);S[j]=cl(s+(m?dt/.55:-dt/.3));U[j].value=S[j];O[j].g.visible=S[j]>0;if(S[j]>0)O[j].v(t,dt)});
 if(!arr){vy*=Math.exp(-dt*3);ry+=vy*dt;const r=((ry+Math.PI)%TAU+TAU)%TAU-Math.PI;ry=r*Math.exp(-dt*(Math.abs(vy)>.5?0:.55))}vuelta*=Math.exp(-dt*2.7);
 G.rotation.y=ry+vuelta+(RM?0:Math.sin(t*.42)*.13);base.rotation.y=G.rotation.y;
 if(cual>=0)fa.lerp(fo[cual],1-Math.exp(-dt*(RM?99:4.2)));base.material.color.copy(fa).lerp(bl,.16).multiplyScalar(.86);
 const o=O[Math.max(0,cual)],lib=cual<0,cu=desde>1.45||RM,df=1-Math.exp(-dt*7);let n=0;
 for(let i=0;i<N;i++){const k=i*3,re=i<o.n&&!lib;let r;if(re){r=o.b(i,t,bv)}else if(lib){const a=t*.25+az[i]*TAU;bv.set(Math.cos(a)*(1+((i*7)%50)/25),.4+((i*13)%90)/27+Math.sin(t+i)*.1,Math.sin(a)*(1+((i*7)%50)/25)*.8);r=.045}else{bv.set(o.p[k],o.p[k+1],o.p[k+2]);r=cu?0:.047}
  if(!re&&cu&&tam[i]<.0008){if(RM||desde>2.6){pos[k]=bv.x;pos[k+1]=bv.y;pos[k+2]=bv.z;vel[k]=vel[k+1]=vel[k+2]=0}}
  if(RM||(re&&desde>2.6&&S[cual]===1)){const q=RM?1:1-Math.exp(-dt*14);pos[k]+=(bv.x-pos[k])*q;pos[k+1]+=(bv.y-pos[k+1])*q;pos[k+2]+=(bv.z-pos[k+2])*q;tam[i]+=(r-tam[i])*(RM?1:df)}
  else{const sale=desde-.08-az[i]*.3;if(sale<0&&!lib){}else{const e=lib?0:Math.exp(-sale*5)*20,K0=lib?6:26+az[i]*26,c=2*Math.sqrt(K0)*.86;for(let a=0;a<3;a++){const q=a===0?bv.x:a===1?bv.y:bv.z,p=pos[k+a],ex=a===1?e*(.5+az[(i*3+1)%N]):e*(p*.8+(az[(i*3+a)%N]-.5)*2.4);vel[k+a]+=((q-p)*K0*(1-Math.exp(-Math.max(0,sale)*3.2)*.9)-vel[k+a]*c*.8+ex)*dt;pos[k+a]+=vel[k+a]*dt}if(pos[k+1]<.05){pos[k+1]=.05;vel[k+1]*=-.4}}
   tam[i]+=(r-tam[i])*(cu&&!re?1-Math.exp(-dt*(4+az[i]*7)):df)}
  for(let a=0;a<3;a++)CO[k+a]+=(o.c[k+a]-CO[k+a])*(RM?1:1-Math.exp(-dt*3.4));
  const m=i*16,s=tam[i]<.0008?0:tam[i];MX[m]=MX[m+5]=MX[m+10]=s;MX[m+15]=1;MX[m+12]=pos[k];MX[m+13]=pos[k+1];MX[m+14]=pos[k+2];if(s)n=i+1}
 Bo.count=n;Bo.instanceMatrix.needsUpdate=Bo.instanceColor.needsUpdate=true;
 aro.visible=cual===1&&S[1]>.6;if(aro.visible){aro.position.set(pos[0],pos[1],pos[2]);aro.scale.setScalar(su(.6,1,S[1]));aro.quaternion.copy(G.quaternion).invert().multiply(K.quaternion)}
 R.render(E,K)};
const medir=(w,h,parte)=>{W=w;H=h;R.setPixelRatio(Math.min(devicePixelRatio||1,chico?1.75:2));R.setSize(W,H,false);K.aspect=W/H;const hu=Math.max(5.6,5.95*H/(parte*W)),d=hu/2/Math.tan(13*Math.PI/180);K.position.set(0,1.24+d*.25,d*.968);K.lookAt(0,1.24,0);if(parte<1)K.setViewOffset(W,H,W*(1-parte)/2,0,W,H);else K.clearViewOffset();K.updateProjectionMatrix()};
const pro=v=>{tv.copy(v).applyMatrix4(G.matrixWorld).project(K);return[(tv.x+1)/2*W,(1-tv.y)/2*H]};
return{ve,paso,medir,listo,agarra:()=>{arr=true;vy=0},gira:(d,dt)=>{ry+=d;vy=cl(d/Math.max(.008,dt),-9,9)},suelta:()=>arr=false,toca:()=>{if(cual<0)return;O[cual].vivo=2.4;O[cual].toca(t)},particula:()=>{bv.set(pos[0],pos[1],pos[2]);return pro(bv)},cabello:()=>pro(O[1].pelo())}};
