# Hidra em peças: pescoços de serpente, peito que respira e o braço que comanda o ataque das cabeças
import json
C='/home/user/duelo/cena.js';t=open(C).read();Z=json.load(open('hpecas.json'))
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
# segunda pintura (boca aberta) no desenho das peças
r("uniform sampler2D C,N;uniform float T,fo;","uniform sampler2D C,N,O;uniform float T,fo,mo;")
r(" vec4 c=texture(C,u);if(c.a<.004)discard;A=c;"," vec4 c=texture(C,u);if(mo>.004)c=mix(c,texture(O,u),mo);if(c.a<.004)discard;A=c;")
r("fo:gl.getUniformLocation(p,'fo'),fb:{}}}","fo:gl.getUniformLocation(p,'fo'),O:gl.getUniformLocation(p,'O'),mo:gl.getUniformLocation(p,'mo'),fb:{}}}")
r("gl.uniform1f(pB.fo,x.pt.fogo?1:0);","gl.uniform1f(pB.fo,x.pt.fogo?1:0);gl.uniform1i(pB.O,0);gl.uniform1f(pB.mo,0);if(x.pt.H){pintaH(x,z);gl.disable(gl.BLEND);gl.bindVertexArray(null);gl.bindFramebuffer(gl.FRAMEBUFFER,null);return F}")
r("poseB(z,x,T);\n const P=im.p,","x.pt.H?poseH(z,x,T):poseB(z,x,T);\n const P=x.pt.H?HD.w/HD.h:im.p,")
r("?[e[q].pt.img+'.webp',e[q].pt.img+'m.webp']:[]);","?[e[q].pt.img+'.webp',e[q].pt.img+'m.webp',...(e[q].pt.H?[e[q].pt.img+'b.webp']:[])]:[]);")
r("if(x.pt&&PZ[q]){const o=dobraB(2,[bx*p,by],PZ[q],x.pt.J),","if(x.pt&&PZ[q]){const o=x.pt.H?dobraH(pertoH(bx*p,by),[bx*p,by],PZ[q]):dobraB(2,[bx*p,by],PZ[q],x.pt.J),")
r(" bocaPronta(ms){const b=est&&ok&&temBoca(est);"," get hidra(){return!!(est&&ok&&['eu','ele'].some(q=>est[q]?.pt?.H&&tex[est[q].pt.img+'.webp']))},comanda(v){Rg.cmd=v;roda()},\n bocaPronta(ms){const b=est&&ok&&(temBoca(est)||['eu','ele'].map(q=>est[q].pt?.H&&est[q].pt.img+'b.webp').find(Boolean));")
r("Rg.boca=Rg.asa=Rg.pe=Rg.la=0;","Rg.boca=Rg.asa=Rg.pe=Rg.la=Rg.cmd=0;")
r("function pintaB(q,x,T,H){","""// ---- Hidra: cada pescoço tem raiz, meio e nuca; a onda passa de um para o outro
const HD="""+json.dumps(Z,separators=(',',':'))+""";
const pH=([x,y])=>[x/HD.h,1-y/HD.h],PSC={e1:[[300,432],[205,420],[125,385],0,[95,425]],e2:[[335,350],[245,320],[165,285],1,[195,283]],e3:[[385,260],[300,210],[250,140],2.1,[195,129]],c:[[415,220],[385,150],[372,85],3.1,[368,64]],d3:[[540,240],[585,180],[600,125],4.2,[650,112]],d2:[[615,335],[690,280],[745,210],5.2,[815,200]],d1:[[655,432],[760,420],[815,350],6.1,[870,340]]};
for(const k in PSC){const q=PSC[k];for(const i of[0,1,2,4])q[i]=pH(q[i]);const u=(a,b)=>{const x=b[0]-a[0],y=b[1]-a[1],l=Math.hypot(x,y);return[x/l,y/l]};q.d=[u(q[0],q[1]),u(q[0],q[2]),u(q[1],q[2])];q.e=k[0]==='e'?1:k==='c'?.55:0}
const BRC={bE:{o:pH([350,350]),c:pH([316,390]),p:pH([284,484]),l:1},bD:{o:pH([588,352]),c:pH([624,392]),p:pH([652,488]),l:-1}},pertoH=(x,y)=>{let m=9,k='e1';for(const n in PSC){const q=PSC[n][4],d=Math.hypot(x-q[0],y-q[1]);if(d<m){m=d;k=n}}return k};
function poseH(z,x,T){const A=Rg,dt=Math.min(.05,Math.max(0,T-(z.t??T)));z.t=T;z.e??=0;z.ve??=0;z.g??=0;z.vg??=0;for(let n=0;n<4;n++){const h=dt/4;
  // o braço manda primeiro, as cabeças obedecem logo atrás
  z.ve+=(((A.cmd||0)-z.e)*190-z.ve*19)*h;z.e+=z.ve*h;z.vg+=((z.e-z.g)*150-z.vg*17)*h;z.g+=z.vg*h;
  z.vb+=((A.boca-z.b)*210-z.vb*25)*h;z.b+=z.vb*h;z.vl+=((A.la||0)-z.l)*9*h-z.vl*4.6*h;z.l+=z.vl*h}
 const on=(w,f)=>Math.sin(T*w+f)*.72+Math.sin(T*w*.618+f*2.3)*.28,cal=1-.72*Math.max(0,Math.min(1,z.b));z.ar=folego(T);z.P={};
 for(const k in PSC){const q=PSC[k],f=q[3],c=k==='c'?.75:1,aR=.125*c*on(1.45,-f)*cal,aM=.25*c*on(1.45,-f-.95)*cal,g=z.g;
  z.P[k]=[aR+(q.e?0:.05*g),aM+(q.e===1?0:k==='c'?.10*g:.17*g),-(aR+aM)*.62+.11*on(1.05,f*1.7)*cal+(q.e===1?.05*g:.06*g)]}
 const e=z.e,re=Math.max(0,-e),va=Math.max(0,e);
 z.bE=[.07*on(1,.4)+.30*re-.98*va,.05*on(.95,-.5)-.35*re-.42*va,.05*on(.9,1.3)-.25*re-.05*va];z.bD=[-.07*on(1,1.2)+.95*re+.16*va,-.05*on(.95,.3)+.55*re+.1*va,-.05*on(.9,2.1)+.2*re];
 z.cb=[.085*on(1,1)*cal+.05*z.g,.015*on(1,.2)*cal-.018*z.g,.006*on(1.1,2)-.012*Math.max(0,z.g)+.010*re];z.in=.022*on(.72,.5)+.020*re-.030*Math.max(0,z.g)+z.l}
function dobraH(k,p,z){const N=PSC[k];if(N){const a=z.P[k],[R,M,V]=N,D=N.d,s=(o,d)=>(p[0]-o[0])*d[0]+(p[1]-o[1])*d[1],wN=ssB(-.035,.045,s(V,D[2])),wM=ssB(-.09,.09,s(M,D[1])),wR=ssB(-.015,.10,s(R,D[0])),u=Math.max(0,Math.min(1,s(R,D[1])/Math.hypot(V[0]-R[0],V[1]-R[1])));
  giraB(p,V[0],V[1],a[2]*wN);giraB(p,M[0],M[1],a[1]*wM);giraB(p,R[0],R[1],a[0]*wR);const w=u*u*(3-2*u);p[0]-=.062*z.g*w;p[1]-=.016*z.g*w*(N.e?1:.3)}
 const B=BRC[k];if(B){const a=z[k],s=(o,c)=>{const x=c[0]-o[0],y=c[1]-o[1],l=Math.hypot(x,y);return((p[0]-o[0])*x+(p[1]-o[1])*y)/l},wP=ssB(-.02,.035,s(B.p,[B.p[0]*2-B.c[0],B.p[1]*2-B.c[1]])),wC=ssB(-.045,.045,s(B.c,B.p));giraB(p,B.p[0],B.p[1],a[2]*wP);giraB(p,B.c[0],B.c[1],a[1]*wC);giraB(p,B.o[0],B.o[1],a[0])}
 if(k==='oE'||k==='oD'){const c=pH(k==='oE'?[385,300]:[555,300]);giraB(p,c[0],c[1],z[k==='oE'?'bE':'bD'][0]*.10)}
 if(k==='cab'){const c=pH([474,228]);giraB(p,c[0],c[1],z.cb[0]);p[0]+=z.cb[1];p[1]+=z.cb[2]}
 // o corpo todo: respira no peito e pende de leve, com os pés no lugar
 const c=.663,cy=.57,dx=p[0]-c,dy=p[1]-cy,q=ssB(.30,.05,Math.hypot(dx*.9,dy*1.15)),f=ssB(.07,.62,p[1]);p[0]+=dx*.040*z.ar*q+z.in*f;p[1]+=dy*.03*z.ar*q+.007*z.ar*ssB(.40,.60,p[1])-Math.abs(z.in)*.12*f;return p}
function pintaH(x,z){const b=tex[x.pt.img+'b.webp'],{NX,NY,d}=pB,P=HD.w/HD.h,mo=b?sv(z.b):0;if(b){gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,b.t);gl.uniform1i(pB.O,2)}
 for(const k of HD.o){const[x0,y0,x1,y1,ax,ay]=HD.r[k],w=x1-x0,h=y1-y0;let i=0;for(let m=0;m<=NY;m++)for(let n=0;n<=NX;n++){const u=n/NX*w,v=m/NY*h,p=dobraH(k,[(x0+u)/HD.h,1-(y0+v)/HD.h],z);d[i++]=((p[0]/P-BX[0])/(BX[1]-BX[0]))*2-1;d[i++]=1-p[1]/BX[2]*2;d[i++]=(ax+u)/HD.lw;d[i++]=(ay+v)/HD.lh}
  gl.uniform1f(pB.mo,PSC[k]?mo:0);gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW);gl.drawElements(gl.TRIANGLES,pB.n,gl.UNSIGNED_SHORT,0)}gl.uniform1f(pB.mo,0)}
function pintaB(q,x,T,H){""")
open(C,'w').write(t)
F='/home/user/duelo/index.html';t=open(F).read()
r("boca:BOCA[nb],peito:PEITO[nb],","...(nb==='m01'?{pt:{img:'m01p',H:1,J:{}}}:{boca:BOCA[nb]}),peito:PEITO[nb],")
r("return a=>k==='m12'?ATVIVO.asas(a,mo):ATVIVO.jato(a,mo,k);","return a=>k==='m12'?ATVIVO.asas(a,mo):ATVIVO.jato(a,mo,k);if(k==='m01'&&usaGL()&&fwOk(el)&&!calmo&&Cena.hidra)return a=>ATVIVO.comando(a,c);")
r(" async asas(a){",""" // a Hidra ergue os braços, aponta para o alvo e as cabeças atacam uma atrás da outra, na ordem do gesto
 async comando(a,c){const[tipo,f0,f1,BB]=c,el=0,d0=a.altM*f0*.7,d1=Math.min(150,a.alt*f1),n=BB.length,id=vezCorpo,ra=()=>{const r=app.querySelector('.arena').getBoundingClientRect(),z=app.getBoundingClientRect();return[r.left-z.left,r.top-z.top]},[ox,oy]=ra(),boca=i=>{const p=Cena.boca(a.m,...BB[i]);return p?[p[0]+ox,p[1]+oy]:[a.x1,a.y1]};
  toca('m01',Xm(a));Cena.comanda(-1);let g=0;const solta=[];const t0=performance.now();poe({k:'x',x:0,y:0,n:1e9,fn(p){if(solta.length>=n||id!==vezCorpo){p.t=p.n;return}const t=(performance.now()-t0)/1000;for(let i=solta.length;i<n;i++){const[x,y]=boca(i);bolaFW(el,t,x,y,d0*g*(1+.05*Math.sin(t*40)))}}});
  await anda(520,k=>{g=ease(k);corpo(a.m,-a.dx*.03*saiR(k),0,1+.03*saiR(k));const[x,y]=boca(0);Cena.magia(x,y,COR[el],k*2.2);if(k<.8)for(let i=0;i<n;i++){const[x,y]=boca(i),f=R(0,6.28),v=R(24,44);poe({k:'s',x:x+Math.cos(f)*v,y:y+Math.sin(f)*v,vx:-Math.cos(f)*v/10,vy:-Math.sin(f)*v/10,c:um(TOM[0]),w:R(1.4,2.8),n:11})}});
  // "ataca!"
  Cena.comanda(1);toca('v1',Xm(a),.9,.8);await anda(190,k=>corpo(a.m,a.dx*(-.03+.08*k),0,1.03+.02*k));
  for(let i=0;i<n;i++){const ult=i===n-1,x1=a.x2+(ult?0:R(-12,12)),y1=a.y2+(ult?0:(i-.5)*26);if(i){Cena.comanda(.72);await T(70);Cena.comanda(1.12)}const[x0,y0]=boca(i);solta.push(1);toca('v'+el,Xm(a),ult?1:.9,1.1+i*.1);await voaReto(el,tipo,x0,y0,x1,y1,d0,d1,210);if(ult)break;estouroFW(el,x1,y1,a.alt*.62,420);toca('b'+el,Xa(a),.5,1.2);gota(x1,y1,14,20)}
  setTimeout(()=>Cena.comanda(0),330);batFW=el;volta(a)},
 async asas(a){""")
open(F,'w').write(t);print('hidra certo')
