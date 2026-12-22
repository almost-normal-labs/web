/* Piezas que comparten las propuestas: el ajolote de tomo. (portado de Mascota.java) y los cantos sintéticos. */
const Ajolote=(lienzo)=>{let modo=0,cu=0;const cv=lienzo&&lienzo.getContext('2d');
const COL={k:'#8a2f52',r:'#ffc3d0',l:'#ffe4ea',s:'#f8a0b6',g:'#f0527c',G:'#ff86a3',e:'#3a1730',i:'#fff',m:'#b32e57',p:'#ff7799',o:'#ffc24b',y:'#ffe27a',v:'#7b5bd6',V:'#a98bf0',t:'#b07a4a'};
const FL=[0,0,-1,-1,-1,0],SA=[1,0,-2,-3,-3,-2,0,1,0,0,-1,0,0,0,0,0],CAB=[[8,15],[6,17],[5,18],[5,18],[4,19],[4,19],[4,19],[4,19],[5,18],[6,17]],HAT=['......vv......','.....vVvv.....','.....vvvv.....','....vVvvvv....','...ovoooovo...','vvvvvvvvvvvvvv'];
const RAM=[[[4,8,3,8,2,8,1,8],[4,11,3,11,2,12,1,12],[4,13,3,14,2,15]],[[4,8,3,7,2,6,1,5],[4,10,3,10,2,10,1,9],[4,13,3,13,2,13,1,14]],[[4,7,3,6,3,5,2,4],[4,10,3,9,2,8,1,8],[4,12,3,12,2,12,1,12]],[[5,6,4,5,4,4,3,3],[4,8,3,7,2,6,1,5],[4,11,3,10,2,10,1,9]]];
const COLA=[['...ss','..sss','ssss.','sss..'],['.....','..sss','sssss','sss..'],['.....','sss..','sssss','..sss']];

const dibuja=()=>{const t=cu,act=modo===1,ok=modo===2,G=Array.from({length:24},()=>Array(24).fill('.'));
 const pon=(c,x,y)=>{if(x>=0&&x<24&&y>=0&&y<24)G[y][x]=c},fila=(c,a,b,y)=>{for(let x=a;x<=b;x++)pon(c,x,y)},dib=(x,y,f)=>f.forEach((l,j)=>[...l].forEach((c,i)=>c!=='.'&&pon(c,x+i,y+j)));
 let ram=0,sq=0,dy0=0,ojo=['ie','ee','ee'],oy=1,boca=['e..e','.ee.'],bx=10,by=0,ceja=0,mx=0,my=0,cach=0;
 if(act){if(t%32>28){ojo=['eee'];oy=2}if(t%24<14){boca=['ee'];bx=11;by=1}else{boca=['e.ee.e','.e..e.'];bx=9}ceja=1;my=1;ram=[1,2,1,0][t%4]}
 else if(ok){const j=SA[t%16];dy0=Math.min(j,0);sq=j===1?1:j<=-2?-1:0;ram=j<0?2:j===1?-1:(t>>1)%2;ojo=['.e.','e.e'];boca=['eeeeee','emmmme','.eppe.','..ee..'];bx=9;cach=1}
 else{const r=t%96;ram=[0,0,1,1,1,0][(t>>1)%6];if([20,21,50,51,54,55].includes(r)){ojo=['eee'];oy=2}if(r>28&&r<40)mx=1;else if(r>=40&&r<50)mx=-1;if(r>66&&r<86){ojo=['.e.','e.e'];oy=1;boca=['e.ee.e','.e..e.'];bx=9;cach=1}}
 const dy=(ok?dy0:FL[(t>>1)%6])+1,cy=dy+((t>>1)%6===2&&!ok?1:0),rap=act||ok;
 COLA[(t>>(rap?1:2))%3].forEach((l,j)=>dib(act?4:15,15+cy+j,[act?[...l].reverse().join(''):l]));
 for(const r of RAM[ram+1])for(let i=0;i<r.length;i+=2){const c=i>=r.length-4?'G':'g',x=r[i],y=r[i+1]+dy;for(const k of[0,1]){pon(c,x,y+k);pon(c,23-x,y+k)}}
 for(let y=15;y<=18;y++)fila('r',y===18?9:8,y===18?14:15,y+cy);fila('l',10,13,16+cy);fila('l',10,13,17+cy);
 if(ok&&dy<0){fila('r',7,8,18+cy);fila('r',15,16,18+cy)}else if((rap?t%2:(t>>2)%2)===1)fila('r',9,10,19+cy);else fila('r',13,14,19+cy);
 const w=(t>>1)%2,b=ok?[7,15,6,14-w,5,13-w]:[7,16,6,(t>>2)%2?17:16];
 for(let i=0;i<b.length;i+=2)for(const k of[0,1]){pon('r',b[i],b[i+1]+cy+k);if(!act)pon('r',23-b[i],b[i+1]+cy+k)}
 const va=t%4<2?0:2;if(act)for(const k of[0,1]){pon('r',16,16+cy+k);pon('r',17,16+cy-va+k)}
 const n=CAB.length-sq,y0=5+sq+dy;for(let i=0;i<n;i++){const f=CAB[sq===1&&i>=5?i+1:sq===-1&&i>5?i-1:i],k=sq===1&&i>1?1:0;fila('r',f[0]-k,f[1]+k,y0+i)}
 fila('l',8,11,y0+1);pon('l',7,y0+2);fila('s',8,15,y0+9-sq);
 const B=G.map(f=>f.slice()),ll=(x,y)=>x>=0&&x<24&&y>=0&&y<24&&B[y][x]!=='.';for(let y=0;y<24;y++)for(let x=0;x<24;x++)if(B[y][x]==='.'&&(ll(x+1,y)||ll(x-1,y)||ll(x,y+1)||ll(x,y-1)))G[y][x]='k';
 const f=dy+(sq===1?1:0),an=ojo[0].length===2;for(const[x,d]of[[7,0],[14,1]])dib(x+mx+(an?d:0),8+f+my+oy,ojo);dib(bx,12+f+by,boca);if(ceja){dib(7,7+f,['ee']);dib(15,7+f,['ee'])}
 for(const x of[5,17]){fila('p',x,x+1,13+f);if(cach)fila('p',x,x+1,12+f)}
 if(act){dib(5,dy,HAT);pon('t',18,16+cy-va);pon('t',19,15+cy-va);t%2?dib(19,13+cy-va,['.y.','yyy','.y.']):pon('y',20,14+cy-va)}
 if(ok&&t%16>1&&t%16<14)for(const[x,y,p]of[[2,4,(t>>1)%2],[21,3,1-(t>>1)%2]])p?dib(x-1,y-1,['.y.','yyy','.y.']):pon('y',x,y);
 if(!cv)return G;cv.clearRect(0,0,24,24);G.forEach((l,y)=>l.forEach((c,x)=>{if(COL[c]){cv.fillStyle=COL[c];cv.fillRect(x,y,1,1)}}))};

dibuja();
return{modo(m){modo=m;cu=0},paso(){cu++;return dibuja()},matriz:()=>{const g=dibuja();return g},colores:COL,dibuja}};
const Audio2=(()=>{let ax;const T=Math.PI*2;return{
 ctx(){ax||=new(window.AudioContext||webkitAudioContext)();ax.resume();return ax},
 canto(raro=false,cuando=0,vol=1,alto=1){const c=this.ctx(),f=raro?u=>.34+.42*u+.24*Math.sin(T*u*2.6):u=>.5-.4*Math.cos(T*u*.86),d=raro?.62:.36,t=c.currentTime+.03+cuando,n=80,h=new Float32Array(n),v=new Float32Array(n);
  for(let i=0;i<n;i++){const u=i/(n-1);h[i]=1500*2**(f(u)*1.35)*alto;v[i]=Math.sin(Math.PI*u)**.7*.14*vol}
  const s=c.createOscillator(),g=c.createGain();s.frequency.setValueCurveAtTime(h,t,d);g.gain.value=0;g.gain.setValueCurveAtTime(v,t,d);s.connect(g).connect(c.destination);s.start(t);s.stop(t+d+.02);return d},
 nota(hz,cuando=0,d=.25,vol=.12,tipo='triangle'){const c=this.ctx(),t=c.currentTime+.02+cuando,s=c.createOscillator(),g=c.createGain();s.type=tipo;s.frequency.value=hz;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol,t+.01);g.gain.exponentialRampToValueAtTime(.0001,t+d);s.connect(g).connect(c.destination);s.start(t);s.stop(t+d+.02)}}})();
