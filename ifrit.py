# Ifrit em peças: junta as mãos, a bola de fogo cresce entre elas e ele empurra os dois braços
import json
C='/home/user/duelo/cena.js';t=open(C).read();Z=json.load(open('ipecas.json'))
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("x.pt.H?poseH(z,x,T):poseB(z,x,T);\n const P=x.pt.H?HD.w/HD.h:im.p,","x.pt.H?(x.pt.H===2?poseI:poseH)(z,x,T):poseB(z,x,T);\n const P=x.pt.H?fH(x).w/fH(x).h:im.p,")
r("function pintaH(x,z){","""const HF="""+json.dumps(Z,separators=(',',':'))+""",fH=x=>x.pt.H===2?HF:HD,qH=x=>x.pt.H===2?dobraI:dobraH,pI=([x,y])=>[x/HF.h,1-y/HF.h];
// poses: ombro e cotovelo da esquerda, ombro e cotovelo da direita, avanço do ombro direito, corpo, asas
const IJ={E:[pI([222,272]),pI([205,352])],D:[pI([500,238]),pI([568,318])]},IP={0:[0,0,0,0,0,0,0],[-1]:[-.057,2.205,.765,-1.795,0,.055,.10],1:[.246,-.726,-2.049,.867,1,-.085,-.24]};
function poseI(z,x,T){const A=Rg,dt=Math.min(.05,Math.max(0,T-(z.t??T)));z.t=T;z.q??=IP[0].map(()=>0);z.w??=IP[0].map(()=>0);const c=Math.sign(A.cmd||0),al=IP[c],k=c>0?430:c<0?150:90,am=c>0?34:c<0?22:17;
 for(let n=0;n<4;n++){const h=dt/4;for(let i=0;i<7;i++){z.w[i]+=((al[i]-z.q[i])*k-z.w[i]*am)*h;z.q[i]+=z.w[i]*h}z.vl+=((A.la||0)-z.l)*9*h-z.vl*4.6*h;z.l+=z.vl*h}
 const on=(w,f)=>Math.sin(T*w+f)*.72+Math.sin(T*w*.618+f*2.3)*.28,q=z.q,ca=c?.25:1;z.ar=folego(T);
 z.E=[q[0]+.05*on(.9,.4)*ca,q[1]+.07*on(.9,-.5)*ca];z.D=[q[2]-.045*on(.9,1.1)*ca,q[3]-.06*on(.9,.2)*ca];z.az=q[6]+.045*on(1.05,.8);z.cb=.035*on(.7,2)+.35*q[5];z.in=.014*on(.6,.5)+q[5]+z.l}
function dobraI(k,p,z){const l=k[1];if(k==='bE'){const[S,E]=IJ.E,a=z.E,s=(p[0]-E[0])*-.63+(p[1]-E[1])*-.777,w=ssB(-.060,.060,s);giraB(p,E[0],E[1],a[1]*w);giraB(p,S[0],S[1],a[0])}
 if(k==='bD'){const[S,E]=IJ.D,a=z.D,q=Math.max(0,Math.min(1.1,z.q[4])),dx=.22,dy=-.975,s=(p[0]-E[0])*dx+(p[1]-E[1])*dy,w=ssB(-.062,.062,s),e=1+q*.1*w;p[0]=E[0]+(p[0]-E[0])*e;p[1]=E[1]+(p[1]-E[1])*e;giraB(p,E[0],E[1],a[1]*w);giraB(p,S[0],S[1],a[0]);p[0]-=q*50/HF.h;p[1]-=q*6/HF.h}
 if(k[0]==='u'||k[0]==='f'){const[S,E]=IJ[l],a=z[l];const q=Math.max(0,Math.min(1.1,z.q[4]));if(k[0]==='f'){const e=1+q*(l==="E"?0:.1);p[0]=E[0]+(p[0]-E[0])*e;p[1]=E[1]+(p[1]-E[1])*e;giraB(p,E[0],E[1],a[1])}giraB(p,S[0],S[1],a[0]);if(l==='D'){p[0]-=q*50/HF.h;p[1]-=q*6/HF.h}}
 if(k==='corpo'||k==='barba'){const y=ssB(.20,.34,p[1]),D=pI([498,175]),E=pI([232,190]);giraB(p,D[0],D[1],z.az*y*ssB(0,.17,p[0]-D[0]));giraB(p,E[0],E[1],-z.az*.8*ssB(.48,.56,p[1])*ssB(0,.12,E[0]-p[0]));const c=pI([300,215]);giraB(p,c[0],c[1],z.cb*ssB(.17,.05,Math.hypot((p[0]-c[0]+.03)*1,(p[1]-c[1]-.04)*.8)))}
 const c=pI([360,300]),dx=p[0]-c[0],dy=p[1]-c[1],q=ssB(.30,.05,Math.hypot(dx*.9,dy*1.1)),f=ssB(.10,.66,p[1]);p[0]+=dx*.030*z.ar*q+z.in*f;p[1]+=dy*.022*z.ar*q+.007*z.ar*ssB(.40,.60,p[1])-Math.abs(z.in)*.16*f;return p}
function pintaH(x,z){const HD=fH(x),dobraH=qH(x);""")
r("tv=k0[0]==='d'&&","tv=x.pt.H===1&&k0[0]==='d'&&")
r("gl.uniform1f(pB.mo,!tv&&(PSC[k]||CBG[k])?mo:0);","gl.uniform1f(pB.mo,x.pt.H===1&&!tv&&(PSC[k]||CBG[k])?mo:0);")
r("const vr=CBG[k0]?","const vr=x.pt.H===1&&CBG[k0]?")
r("const o=dobraH(k,pH([x,y]),PZ[q]),h=s.h*D[2]","const F=fH(s),o=qH(s)(k,[x/F.h,1-y/F.h],PZ[q]),h=s.h*D[2]");r("(o[0]-.5*HD.w/HD.h)*h*s.lado-v[0]","(o[0]-.5*F.w/F.h)*h*s.lado-v[0]")
r("...(e[q].pt.H?[e[q].pt.img+'b.webp']:[])","...(e[q].pt.H===1?[e[q].pt.img+'b.webp']:[])")
r("est[q].pt?.H&&est[q].pt.img+'b.webp'","est[q].pt?.H&&est[q].pt.img+(est[q].pt.H===1?'b.webp':'.webp')")
r("if(x.pt&&PZ[q]){const o=x.pt.H?","if(x.pt&&PZ[q]&&x.pt.H!==2){const o=x.pt.H?")
open(C,'w').write(t)
F='/home/user/duelo/index.html';t=open(F).read()
r("...(nb==='m01'?{pt:{img:'m01p',H:1,J:{}}}:","...(nb==='m01'?{pt:{img:'m01p',H:1,J:{}}}:nb==='n12'?{pt:{img:'n12p',H:2,J:{}}}:")
r("Cena.bocaPronta(k==='m01'?3500:1500)","Cena.bocaPronta(k==='m01'||k==='n12'?3500:1500)")
r("return a=>ATVIVO.comando(a,c);","return a=>ATVIVO.comando(a,c);if(k==='n12'&&usaGL()&&fwOk(el)&&!calmo&&Cena.hidra)return a=>ATVIVO.maos(a,c);")
r(" async asas(a){",""" // o Ifrit junta as mãos ao lado do corpo, a bola cresce entre elas e sai quando ele empurra os braços
 async maos(a,c){const el=1,d0=a.altM*c[1]*1.5,id=vezCorpo,r0=app.querySelector('.arena').getBoundingClientRect(),z0=app.getBoundingClientRect(),ox=r0.left-z0.left,oy=r0.top-z0.top,pt=(k,x,y)=>{const p=Cena.peca(a.m,k,x,y);return p?[p[0]+ox,p[1]+oy]:[a.x1,a.y1]},t0=performance.now();let g=0,fr=0,fim=0;
  const onde=()=>{const e=pt('bE',62,492),d=pt('bD',540,520),L=a.lado||1,m=[(e[0]+d[0])/2,(e[1]+d[1])/2],f=[Math.min(e[0]*L,d[0]*L)*L-L*d0*.30,(e[1]+d[1])/2];return[m[0]+(f[0]-m[0])*fr,m[1]+(f[1]-m[1])*fr]};
  toca('m10',Xm(a));Cena.comanda(-1);poe({k:'x',x:0,y:0,n:1e9,fn(p){if(fim||id!==vezCorpo){p.t=p.n;return}if(g<=0)return;const t=(performance.now()-t0)/1000,[x,y]=onde();bolaFW(el,t,x,y,d0*g*(1+.06*Math.sin(t*38)))}});
  await anda(820,k=>{g=ease(Math.max(0,(k-.28)/.72));corpo(a.m,-a.dx*.04*saiR(k),0,1+.03*saiR(k));const[x,y]=onde();Cena.magia(x,y,COR[el],k*2.6);if(k>.25&&k<.9)for(let i=0;i<2;i++){const f=R(0,6.28),v=R(34,62);poe({k:'s',x:x+Math.cos(f)*v,y:y+Math.sin(f)*v,vx:-Math.cos(f)*v/10,vy:-Math.sin(f)*v/10,c:um(['#ffd257','#ff8a2e','#ffe9a8']),w:R(1.5,3),n:11})}});
  // prende a respiração: a bola se aperta nas mãos e dispara de uma vez, numa linha só, como um tiro
  await anda(110,k=>{g=1-.24*Math.sin(k*3.14);corpo(a.m,-a.dx*(.04+.02*k),0,1.03)});
  const[x,y]=onde(),x1=a.x2,y1=Math.max(a.y2-a.alt*.34,Math.min(a.y2,y+Math.abs(x-a.x2)*.07)),an=Math.atan2(y1-y,x1-x);a.yi=y1;Cena.comanda(1);toca('v1',Xm(a),1,.75);toca('b1',Xm(a),.7,1.35);fim=1;
  anda(90,k=>corpo(a.m,a.dx*(-.06+.14*k),0,1.03+.04*k)).then(()=>anda(260,k=>corpo(a.m,a.dx*(.08-.05*ease(k)),0,1.07-.03*k)));
  setTimeout(()=>{const px=x+(x1-x)*.50,py=y+(y1-y)*.50;estouroFW(el,px,py,a.altM*.36,170);poe({k:'g',x:px,y:py,c:COR[el],w:a.altM*.4,cresce:1,n:8});for(let i=0;i<22;i++){const f=an+R(-.5,.5),v=R(7,19);poe({k:'s',x:px,y:py,vx:Math.cos(f)*v,vy:Math.sin(f)*v,c:um(['#ffd257','#ff8a2e','#ffe9a8']),w:R(1.8,3.6),n:12})}},60/AVEL());
  await voaReto(el,1,x,y,x1,y1,d0*1.08,Math.min(200,a.alt*.38),165);
  setTimeout(()=>Cena.comanda(0),380);batFW=el;volta(a)},
 async asas(a){""")
i=t.rindex('impactaMago(el,q,x2,y2,forca)');t=t[:i]+'impactaMago(el,q,x2,a.yi??y2,forca)'+t[i+len('impactaMago(el,q,x2,y2,forca)'):]
r('VERP=55','VERP=56')
open(F,'w').write(t);print('ifrit certo')
