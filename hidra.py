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
r(" bocaPronta(ms){const b=est&&ok&&temBoca(est);"," get hidra(){return!!(est&&ok&&['eu','ele'].some(q=>est[q]?.pt?.H&&tex[est[q].pt.img+'.webp']))},comanda(v){Rg.cmd=v;roda()},peca(q,k,x,y){const s=est?.[q],D=Ds[q];if(!s?.pt?.H||!PZ[q]||!D||!tex[s.img+'.webp'])return null;const o=dobraH(k,pH([x,y]),PZ[q]),h=s.h*D[2],v=vista(cv.clientWidth,cv.clientHeight);return[(s.x+D[0]+(o[0]-.5*HD.w/HD.h)*h*s.lado-v[0])/v[2]*cv.clientWidth,(s.y+D[1]-o[1]*h-v[1])/v[3]*cv.clientHeight]},\n bocaPronta(ms){const b=est&&ok&&(temBoca(est)||['eu','ele'].map(q=>est[q].pt?.H&&est[q].pt.img+'b.webp').find(Boolean));")
r("Rg.boca=Rg.asa=Rg.pe=Rg.la=0;","Rg.boca=Rg.asa=Rg.pe=Rg.la=Rg.cmd=0;")
r("function pintaB(q,x,T,H){","""// ---- Hidra: cada pescoço tem raiz, meio e nuca; a onda passa de um para o outro
const HD="""+json.dumps(Z,separators=(',',':'))+""";
const pH=([x,y])=>[x/HD.h,1-y/HD.h],PSC={e1:[[300,432],[205,420],[125,385],0,[95,425]],e2:[[335,350],[245,320],[165,285],1,[195,283]],e3:[[385,260],[300,210],[250,140],2.1,[195,129]],c:[[415,220],[385,150],[372,85],3.1,[368,64]],d3:[[540,240],[585,180],[600,125],4.2,[650,112]],d2:[[615,335],[690,280],[745,210],5.2,[815,200]],d1:[[655,432],[760,420],[815,350],6.1,[870,340]]};
for(const k in PSC){const q=PSC[k];for(const i of[0,1,2,4])q[i]=pH(q[i]);const u=(a,b)=>{const x=b[0]-a[0],y=b[1]-a[1],l=Math.hypot(x,y);return[x/l,y/l]};q.d=[u(q[0],q[1]),u(q[0],q[2]),u(q[1],q[2])];q.e=k[0]==='e'?1:k==='c'?.55:0}
const BRC={bE:{o:pH([350,350]),c:pH([316,390]),p:pH([284,484]),l:1},bD:{o:pH([588,352]),c:pH([624,392]),p:pH([652,488]),l:-1}},pertoH=(x,y)=>{let m=9,k='e1';for(const n in PSC){const q=PSC[n][4],d=Math.hypot(x-q[0],y-q[1]);if(d<m){m=d;k=n}}return k};
const CBG={h3:{n:'d3',o:pH([606,124]),s:[.004,-.010],r:.10,a:[.05,.20]},h2:{n:'d2',o:pH([766,202]),s:[-.006,.004],r:.16,a:[.16,.52]},h1:{n:'d1',o:pH([816,331]),s:[.0,-.004],r:.12,a:[.30,.62]}},CFR=pH([372,70]);
function poseH(z,x,T){const A=Rg,dt=Math.min(.05,Math.max(0,T-(z.t??T)));z.t=T;z.e??=0;z.ve??=0;z.g??=0;z.vg??=0;z.v??=[0,0,0];z.vr??=[0,0,0];for(let n=0;n<4;n++){const h=dt/4;
  // o braço manda primeiro, as cabeças obedecem logo atrás
  z.ve+=(((A.cmd||0)-z.e)*190-z.ve*19)*h;z.e+=z.ve*h;z.vg+=((z.e-z.g)*150-z.vg*17)*h;z.g+=z.vg*h;
  for(let i=0;i<3;i++){z.vr[i]+=(((A.cmd?1:0)-z.v[i])*(150-i*28)-z.vr[i]*(23-i*2))*h;z.v[i]+=z.vr[i]*h}z.vb+=((A.boca-z.b)*210-z.vb*25)*h;z.b+=z.vb*h;z.vl+=((A.la||0)-z.l)*9*h-z.vl*4.6*h;z.l+=z.vl*h}
 const on=(w,f)=>Math.sin(T*w+f)*.72+Math.sin(T*w*.618+f*2.3)*.28,cal=1-.72*Math.max(0,Math.min(1,z.b));z.ar=folego(T);z.P={};
 for(const k in PSC){const q=PSC[k],f=q[3],c=k==='c'?.75:1,aR=.125*c*on(1.45,-f)*cal,aM=.25*c*on(1.45,-f-.95)*cal,g=z.g;
  z.P[k]=[aR+(q.e?0:.05*g),aM+(q.e===1?0:k==='c'?.10*g:.17*g),-(aR+aM)*.62+.11*on(1.05,f*1.7)*cal+(q.e===1?.05*g:k==='c'?.06*g:0)];if(!q.e){const i=3-k[1],C=CBG['h'+k[1]],v=sv(z.v[i]),p=z.P[k];p[0]+=C.a[0]*v-.05*g;p[1]+=C.a[1]*v-.17*g;p[2]+=(C.r-C.a[0]-C.a[1])*v}}
 const e=z.e,re=Math.max(0,-e),va=Math.max(0,e);
 z.bE=[.07*on(1,.4)+.30*re-.98*va,.05*on(.95,-.5)-.35*re-.42*va,.05*on(.9,1.3)-.25*re-.05*va];z.bD=[-.07*on(1,1.2),-.05*on(.95,.3),-.05*on(.9,2.1)];
 z.cb=[.085*on(1,1)*cal+.05*z.g,.015*on(1,.2)*cal-.018*z.g,.006*on(1.1,2)-.012*Math.max(0,z.g)+.010*re];z.in=.022*on(.72,.5)+.020*re-.030*Math.max(0,z.g)+z.l}
function dobraH(k,p,z){const G=CBG[k];if(G){const v=Math.max(0,Math.min(1,z.v[3-k[1]])),f=Math.cos(v*Math.PI),l=z.fr?1:Math.max(.42,Math.abs(f))*(f<0?-1:1);if(z.fr){p[0]+=G.o[0]-CFR[0];p[1]+=G.o[1]-CFR[1]}p[0]=G.o[0]+(p[0]-G.o[0])*l+G.s[0]*sv(v);p[1]+=G.s[1]*sv(v);const a=z.P[G.n],N=PSC[G.n];giraB(p,...N[2],a[2]);giraB(p,...N[1],a[1]);giraB(p,...N[0],a[0]);p[0]-=.062*z.g;p[1]-=.0048*z.g}
 const N=PSC[k];if(N){const a=z.P[k],[R,M,V]=N,D=N.d,s=(o,d)=>(p[0]-o[0])*d[0]+(p[1]-o[1])*d[1],wN=ssB(-.035,.045,s(V,D[2])),wM=ssB(-.09,.09,s(M,D[1])),wR=ssB(-.015,.10,s(R,D[0])),u=Math.max(0,Math.min(1,s(R,D[1])/Math.hypot(V[0]-R[0],V[1]-R[1])));
  giraB(p,V[0],V[1],a[2]*wN);giraB(p,M[0],M[1],a[1]*wM);giraB(p,R[0],R[1],a[0]*wR);const w=u*u*(3-2*u);p[0]-=.062*z.g*w;p[1]-=.016*z.g*w*(N.e?1:.3)}
 const B=BRC[k];if(B){const a=z[k],s=(o,c)=>{const x=c[0]-o[0],y=c[1]-o[1],l=Math.hypot(x,y);return((p[0]-o[0])*x+(p[1]-o[1])*y)/l},wP=ssB(-.02,.035,s(B.p,[B.p[0]*2-B.c[0],B.p[1]*2-B.c[1]])),wC=ssB(-.045,.045,s(B.c,B.p));giraB(p,B.p[0],B.p[1],a[2]*wP);giraB(p,B.c[0],B.c[1],a[1]*wC);giraB(p,B.o[0],B.o[1],a[0])}
 if(k==='oE'||k==='oD'){const c=pH(k==='oE'?[385,300]:[555,300]);giraB(p,c[0],c[1],z[k==='oE'?'bE':'bD'][0]*.10)}
 if(k==='cab'){const c=pH([474,228]);giraB(p,c[0],c[1],z.cb[0]);p[0]+=z.cb[1];p[1]+=z.cb[2]}
 // o corpo todo: respira no peito e pende de leve, com os pés no lugar
 const c=.663,cy=.57,dx=p[0]-c,dy=p[1]-cy,q=ssB(.30,.05,Math.hypot(dx*.9,dy*1.15)),f=ssB(.07,.62,p[1]);p[0]+=dx*.040*z.ar*q+z.in*f;p[1]+=dy*.03*z.ar*q+.007*z.ar*ssB(.40,.60,p[1])-Math.abs(z.in)*.12*f;return p}
function pintaH(x,z){const b=tex[x.pt.img+'b.webp'],{NX,NY,d}=pB,P=HD.w/HD.h,mo=b?sv(z.b):0;if(b){gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,b.t);gl.uniform1i(pB.O,2)}
 for(const k0 of HD.o){if(k0==='hf'||k0[0]==='t')continue;const tv=k0[0]==='d'&&HD.r['t'+k0[1]]&&z.v[3-k0[1]]>.5?'t'+k0[1]:0;const vr=CBG[k0]?Math.cos(Math.max(0,Math.min(1,z.v[3-k0[1]]))*Math.PI):1;z.fr=Math.abs(vr)<.42;const k=k0,[x0,y0,x1,y1,ax,ay]=HD.r[z.fr?'hf':tv||k],w=x1-x0,h=y1-y0;let i=0;for(let m=0;m<=NY;m++)for(let n=0;n<=NX;n++){const u=n/NX*w,v=m/NY*h,p=dobraH(k,[(x0+u)/HD.h,1-(y0+v)/HD.h],z);d[i++]=((p[0]/P-BX[0])/(BX[1]-BX[0]))*2-1;d[i++]=1-p[1]/BX[2]*2;d[i++]=(ax+u)/HD.lw;d[i++]=(ay+v)/HD.lh}
  gl.uniform1f(pB.mo,!tv&&(PSC[k]||CBG[k])?mo:0);gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW);gl.drawElements(gl.TRIANGLES,pB.n,gl.UNSIGNED_SHORT,0)}z.fr=0;gl.uniform1f(pB.mo,0)}
function pintaB(q,x,T,H){""")
open(C,'w').write(t)
F='/home/user/duelo/index.html';t=open(F).read()
r("boca:BOCA[nb],peito:PEITO[nb],","...(nb==='m01'?{pt:{img:'m01p',H:1,J:{}}}:{boca:BOCA[nb]}),peito:PEITO[nb],")
r("return a=>k==='m12'?ATVIVO.asas(a,mo):ATVIVO.jato(a,mo,k);","return a=>k==='m12'?ATVIVO.asas(a,mo):ATVIVO.jato(a,mo,k);if(k==='m01'&&usaGL()&&fwOk(el)&&!calmo&&Cena.hidra)return a=>ATVIVO.comando(a,c);")
r(" async asas(a){",""" // a Hidra ergue os braços e manda: as seis cabeças atiram em rajada, e no fim a mão que aponta solta o jato dela
 async comando(a,c){const[tipo,f0,f1]=c,el=0,d0=a.altM*f0*.66,d1=Math.min(140,a.alt*f1*.9),id=vezCorpo,BB=[['e2',95,290],['e1',52,408],['e3',193,127],['c',368,69],['h3',652,122],['h2',818,212],['h1',874,350]],n=BB.length,MAO=['bE',272,536],r0=app.querySelector('.arena').getBoundingClientRect(),z0=app.getBoundingClientRect(),ox=r0.left-z0.left,oy=r0.top-z0.top,onde=b=>{const p=Cena.peca(a.m,...b);return p?[p[0]+ox,p[1]+oy]:[a.x1,a.y1]},t0=performance.now(),saiu=[];
  toca('m01',Xm(a));Cena.comanda(-1);let g=0,gm=0;poe({k:'x',x:0,y:0,n:1e9,fn(p){if(id!==vezCorpo||saiu.length>n){p.t=p.n;return}const t=(performance.now()-t0)/1000;if(g>0)for(let i=saiu.length;i<n;i++){const[x,y]=onde(BB[i]);bolaFW(el,t+i*.13,x,y,d0*g*(1+.05*Math.sin(t*40+i)))}if(gm>0){const[x,y]=onde(MAO);bolaFW(el,t,x,y,d0*2.1*gm*(1+.05*Math.sin(t*34)))}}});
  const puxa=(b,v0)=>{const[x,y]=onde(b),f=R(0,6.28),v=R(.7,1.2)*v0;poe({k:'s',x:x+Math.cos(f)*v,y:y+Math.sin(f)*v,vx:-Math.cos(f)*v/10,vy:-Math.sin(f)*v/10,c:um(TOM[0]),w:R(1.3,2.4),n:11})};
  await anda(620,k=>{g=ease(Math.max(0,(k-.3)/.7));corpo(a.m,-a.dx*.03*saiR(k),0,1+.03*saiR(k));const[x,y]=onde(BB[0]);Cena.magia(x,y,COR[el],k*1.9);if(k>.25&&k<.85)for(let i=0;i<n;i++)if(Math.random()<.6)puxa(BB[i],32)});
  // "ataca!"
  Cena.comanda(1);toca('v1',Xm(a),.9,.8);await anda(170,k=>corpo(a.m,a.dx*(-.03+.08*k),0,1.03+.02*k));
  const V=[];for(let i=0;i<n;i++){const[x0,y0]=onde(BB[i]),x1=a.x2+[-10,8,-4,12,-12,5,0][i]+R(-3,3),y1=a.y2+[8,24,-20,-4,16,-12,4][i];saiu.push(1);if(i%2===0)toca('v0',Xm(a),.75,1.1+i*.06);V.push(voaReto(el,tipo,x0,y0,x1,y1,d0,d1,215).then(()=>{estouroFW(el,x1,y1,a.alt*.46,360);toca('b0',Xa(a),.35,1.15+i*.05);gota(x1,y1,8,18)}));await T(95)}
  // a mão recolhe, junta a água na palma e empurra
  Cena.comanda(-.55);await Promise.all([...V,anda(330,k=>{gm=ease(k);corpo(a.m,a.dx*(.05-.05*k),0,1.05);const[x,y]=onde(MAO);Cena.magia(x,y,COR[el],k*2.4);if(k<.8){puxa(MAO,38);puxa(MAO,38)}})]);
  Cena.comanda(1.12);toca('v1',Xm(a),1,.7);await anda(150,k=>corpo(a.m,a.dx*.07*k,0,1.05+.02*k));const[mx,my]=onde(MAO);saiu.push(1);toca('v0',Xm(a),1,.85);await voaReto(el,1,mx,my,a.x2,a.y2,d0*2.1,Math.min(170,a.alt*.27),230);
  setTimeout(()=>Cena.comanda(0),330);batFW=el;volta(a)},
 async asas(a){""")
r("&&!'m01m02n12'.includes(k)","&&!'m02n12'.includes(k)");r('await Cena.bocaPronta(1500)',"await Cena.bocaPronta(k==='m01'?3500:1500)")
open(F,'w').write(t);print('hidra certo')
