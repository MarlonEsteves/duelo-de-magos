# bolas e cometas de fogo e de água nas criaturas: reto, rápido, nasce pequeno na boca e explode no alvo
import re
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
r("await(k=>k==='dr'?golpeDrg:Ef.ok||k==='n05'?MAGO[k]:ataque(k))(","await(k=>k==='dr'?golpeDrg:lancaFW(mo)||(Ef.ok||k==='n05'?MAGO[k]:ataque(k)))(")
r("// o mago lança: ergue o cajado, junta a magia na ponta",r"""// PODERES DE FOGO E DE ÁGUA: uma folha por elemento (bola, cometa, estouro). Vão em linha reta, sem subir e cair, e explodem no corpo do alvo
const FW={},carregaFW=el=>{if(calmo||!(el<2)||FW[el])return;const i=FW[el]=new Image();i.decoding='async';i.onerror=()=>setTimeout(()=>{delete FW[el]},5000);i.src='arte/fw_'+['agua','fogo'][el]+'.webp'},fwOk=el=>el<2&&FW[el]?.complete&&FW[el].naturalWidth>0;
const pecaFW=(el,sx,sy,sw,sh,x,y,w,h)=>{ctx.imageSmoothingQuality='high';ctx.drawImage(FW[el],sx,sy,sw,sh,x,y,w,h)};
const bolaFW=(el,t,x,y,d,a=1)=>{if(d<1)return;ctx.save();soArena();modo(1);luz(COR[el],x,y,d*1.05,.5*a);modo(0);ctx.globalAlpha=a;ctx.translate(x,y);ctx.rotate(t*(el?-9:4.5));pecaFW(el,(t*26|0)%8*256,0,256,256,-d/2,-d/2,d,d);ctx.restore()};
const estouroFW=(el,x,y,w,ms=640)=>{const t0=performance.now(),g=R(-.5,.5);poe({k:'x',x:0,y:0,n:1e9,fn(p){const k=(performance.now()-t0)*AVEL()/ms;if(k>=1){p.t=p.n;return}const i=k*12|0;ctx.save();soArena();ctx.translate(x,y);ctx.rotate(g);pecaFW(el,i%6*340,832+(i/6|0)*340,340,340,-w/2,-w/2,w,w);ctx.restore()}})};
// tipo 0 = bola, 1 = cometa. Termina quando acerta; o resto da cauda ainda entra no alvo
async function voaReto(el,tipo,x0,y0,x1,y1,d0,d1,ms=230){const an=Math.atan2(y1-y0,x1-x0),D=Math.hypot(x1-x0,y1-y0),t0=performance.now();let k=0,fim=0;
 poe({k:'x',x:0,y:0,n:1e9,fn(p){if(fim){p.t=p.n;return}const z=k*k*.35+k*.65,t=(performance.now()-t0)/1000,d=d0+(d1-d0)*Math.min(1,z),L=D*z;if(!tipo){if(k<1)bolaFW(el,t,x0+(x1-x0)*z,y0+(y1-y0)*z,d);return}
  const w=d*6.4,h=w*.375,i=(t*26|0)%12,X=x0+Math.cos(an)*Math.min(L,D),Y=y0+Math.sin(an)*Math.min(L,D);ctx.save();soArena();if(k<1){modo(1);luz(COR[el],X,Y,d*1.5,.5);modo(0)}ctx.globalAlpha=1;ctx.translate(x0,y0);ctx.rotate(an);ctx.beginPath();ctx.rect(0,-h,k<1?L+w*.16:D,h*2);ctx.clip();if(Math.cos(an)<0)ctx.scale(1,-1);pecaFW(el,i%4*512,256+(i/4|0)*192,512,192,L-w*.849,-h/2,w,h);ctx.restore()}});
 await anda(ms,q=>{k=q;const z=q*q*.35+q*.65,x=x0+(x1-x0)*z,y=y0+(y1-y0)*z;Cena.magia(x,y,COR[el],2.8);if(q>.15&&q<1)(el?brasa:gota)(x,y,1,d1*.3)});Cena.magia(0,0,COR[el],0);if(tipo)anda(ms*.9,q=>{k=1+q*.9}).then(()=>{fim=1});else fim=1}
let batFW=-1;
// junta a energia na boca: nasce pequena e cresce, com brilhos correndo para dentro
const juntaFW=async(a,el,B,d,ms)=>{let g=0,fim=0;const t0=performance.now();poe({k:'x',x:0,y:0,n:1e9,fn(p){if(fim){p.t=p.n;return}const t=(performance.now()-t0)/1000;for(const[x,y]of B)bolaFW(el,t,x-a.dx*.05*g,y,d*g*(1+.05*Math.sin(t*40)))}});
 await anda(ms,k=>{g=ease(k);corpo(a.m,-a.dx*.05*saiR(k),0,1+.05*saiR(k));const[x,y]=B[0];Cena.magia(x,y,COR[el],k*2.2);if(k<.8)for(const[x,y]of B){const f=R(0,6.28),v=R(26,48);poe({k:'s',x:x-a.dx*.05*g+Math.cos(f)*v,y:y+Math.sin(f)*v,vx:-Math.cos(f)*v/10,vy:-Math.sin(f)*v/10,c:um(el?['#ffd257','#ff8a2e','#ffe9a8']:TOM[0]),w:R(1.4,2.8),n:11})}});return()=>{fim=1}};
// quem usa o quê: tipo, tamanho na boca e no alvo (em partes da altura), e de que bocas sai
const QUEMFW={m10:[0,.17,.40],n10:[0,.16,.38],n11:[0,.13,.33,[[.14,.66],[.44,.65]]],n12:[1,.14,.30],n00:[0,.17,.40],m01:[1,.075,.17,[[.05,.64],[.17,.82],[.31,.36]]],n04:[1,.14,.30]};
const lancaFW=mo=>{const k=figM(mo),c=QUEMFW[k],el=mo.el;if(!c||!usaGL()||!fwOk(el))return null;return async a=>{const[tipo,f0,f1,bocas]=c,W=a.altM*(FIG[k]?.lar||1),B=bocas?bocas.map(([x,y])=>[a.xm+(x-.5)*W*(a.lado||1),a.peM-y*a.altM]):[[a.x1,a.y1]],d0=a.altM*f0,d1=Math.min(150,a.alt*f1),n=B.length;toca(({n04:'m01',n00:'m01',n11:'m11'})[k]||'m'+el+(mo.nivel-1),Xm(a));
 if(el===0&&n===1)toca('v0',Xm(a),.6,.9);const solta=await juntaFW(a,el,B.slice(0,n>1?n:1),d0,400);solta();
 for(let i=0;i<n;i++){const ult=i===n-1,x1=a.x2+(ult?0:R(-12,12)),y1=a.y2+(ult?0:(i-.5)*26),x0=B[i][0]+a.dx*.02,y0=B[i][1];if(!ult){const q=B.slice(i+1);let f=0;const t0=performance.now();poe({k:'x',x:0,y:0,n:1e9,fn(p){if(f){p.t=p.n;return}q.forEach(([x,y])=>bolaFW(el,(performance.now()-t0)/1000,x,y,d0))}});toca('v'+el,Xm(a),.9,1.1+i*.1);bate(a,90,.7);await voaReto(el,tipo,x0,y0,x1,y1,d0,d1,210);estouroFW(el,x1,y1,a.alt*.62,420);toca('b'+el,Xa(a),.5,1.2);(el?brasa:gota)(x1,y1,14,20);await T(70);f=1}
  else{toca('v'+el,Xm(a),1,1.05);bate(a,90,1);await voaReto(el,tipo,x0,y0,x1,y1,d0,d1,n>1?210:240)}}
 batFW=el;volta(a)}};
const impacto3=impacto;impacto=function(e,x,y,d){const meu=batFW===e&&fwOk(e);batFW=-1;if(!meu||calmo)return impacto3(e,x,y,d);const Z=pes(x),f=Math.min(1.25,.95+d*.006);poe({k:'g',x,y,c:COR[e],w:Z.alt*.42,cresce:1,n:12});estouroFW(e,x,y,Math.min(330,Z.alt*1.18*f));
 for(let i=0;i<(e?26:30);i++){const a=R(0,6.283),v=R(3,11)*f;poe({k:e?'s':'d',x:x+Math.cos(a)*14,y:y+Math.sin(a)*14,vx:Math.cos(a)*v,vy:Math.sin(a)*v-2,g:e?.14:.36,c:um(e?['#ffd257','#ff9a3d','#ff5a24']:TOM[0]),w:R(1.6,e?3.4:5),n:R(20,40)})}};
// o mago lança: ergue o cajado, junta a magia na ponta""")
# a pintura começa a carregar assim que a criatura aparece
r("figM=mo=>mo.boss!=null?'bs'+mo.boss:ehDrg(mo)?'drg'+(mo.el0??mo.el):kF(mo.el,mo.nivel-1,mo.s),","figM=mo=>{const k=mo.boss!=null?'bs'+mo.boss:ehDrg(mo)?'drg'+(mo.el0??mo.el):kF(mo.el,mo.nivel-1,mo.s);if(QUEMFW[k])carregaFW(mo.el);return k},")
r("VERP=54","VERP=55")
open(F,'w').write(t)
