# sopro de fogo da Quimera, jorro de água do Leviatã, labaredas da Fênix, boca e respiração da Sereia
import json
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("const lancaFW=mo=>{const k=figM(mo),c=QUEMFW[k],el=mo.el;if(","""// fogo e água vivos: tiras de quadros; cada quadro é uma pintura
const VIVO={},QVIVO={m11:'sopro',n04:'jorro',m12:'labareda'},TVIVO={sopro:[4,512,256,36],jorro:[4,512,256,36],labareda:[6,320,160,16]},
 carregaVivo=n=>{if(calmo||!n||VIVO[n])return;const i=VIVO[n]=new Image();i.decoding='async';i.onerror=()=>setTimeout(()=>{delete VIVO[n]},5000);i.src='arte/fw_'+n+'.webp'},vivoOk=n=>!!n&&VIVO[n]?.complete&&VIVO[n].naturalWidth>0;
// um quadro: nasce em (x,y), vai na direção an, com o comprimento w; as línguas sempre sobem
const pecaVivo=(n,i,x,y,an,w,al=1,esp=1,fino=0)=>{const[c,sw,sh]=TVIVO[n],h=w*sh/sw*esp;ctx.save();soArena();ctx.globalAlpha=al;ctx.imageSmoothingQuality='high';ctx.translate(x,y);ctx.rotate(an);if(Math.cos(an)<0)ctx.scale(1,-1);const X=i%c*sw,Y=(i/c|0)*sh,o=VIVO[n];if(!fino)ctx.drawImage(o,X,Y,sw,sh,0,-h/2,w,h);
 else{/* nasce fino na garganta e abre no caminho, em fatias estreitas */const p=4,i0=22,N=Math.ceil(sw*.42/p),e=w/sw;for(let j=0;j<N;j++){const u=(j+.5)/N,z=fino+(1-fino)*u*u*(3-2*u),a=i0+j*p;ctx.drawImage(o,X+a,Y,p+1,sh,(a-i0)*e,-h*z/2,(p+1)*e,h*z)}const a=i0+N*p;ctx.drawImage(o,X+a,Y,sw-a,sh,(a-i0)*e,-h/2,(sw-a)*e,h)}ctx.restore()};
// onde está agora um ponto do corpo, contando o avanço e o recuo
const pontoCorpo=(a,x,y)=>{const[u,v,z]=CPO[a.m]||[0,0,1];return[a.xm+(x-a.xm)*z+u,a.peM-(a.peM-y)*z+v]};
// boca por dentro: g = garganta, b = onde a energia se junta, f = o que fica na frente (lábio, dentes de cima, bochecha). medido na pintura, x da esquerda, y do pé
const GOELA={m11:{g:[.13,.722],b:[.092,.715],f:[[.018,.785],[.035,.765],[.04,.742],[.051,.716],[.057,.756],[.075,.764],[.084,.735],[.093,.724],[.098,.759],[.12,.755],[.14,.745],[.148,.722],[.142,.7],[.128,.678],[.108,.66],[.115,.6],[.3,.5],[.3,1],[-.1,1],[-.1,.785]]},
 n04:{g:[.182,.733],b:[.118,.712],f:[[.018,.776],[.034,.762],[.048,.723],[.056,.758],[.068,.755],[.078,.728],[.083,.754],[.095,.748],[.106,.722],[.112,.757],[.132,.748],[.15,.755],[.172,.765],[.188,.748],[.194,.73],[.186,.712],[.16,.685],[.135,.655],[.125,.6],[.3,.5],[.3,1],[-.1,1],[-.1,.776]]}};
// um ponto da pintura no lugar em que está agora, com o pescoço e o avanço do corpo
const pontoVivo=(a,[x,y])=>{const p=Cena.boca(a.m,x,y);if(!p)return pontoCorpo(a,a.xm+(x-.5)*a.altM*(a.larV||1)*(a.lado||1),a.peM-y*a.altM);const r=app.querySelector('.arena').getBoundingClientRect(),z=app.getBoundingClientRect();return[p[0]+r.left-z.left,p[1]+r.top-z.top]};
// só desenha o que aparece pela abertura da boca: os dentes e o lábio ficam na frente
const pelaBoca=(a,k,fn)=>{ctx.save();ctx.beginPath();ctx.rect(-4e3,-4e3,8e3,8e3);GOELA[k].f.forEach((q,i)=>{const[x,y]=pontoVivo(a,q);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.closePath();ctx.clip('evenodd');fn();ctx.restore()};
async function juntaBoca(a,el,k,d,ms){let g=0,fim=0;const t0=performance.now();poe({k:'x',x:0,y:0,n:1e9,fn(p){if(fim){p.t=p.n;return}const[x,y]=pontoVivo(a,GOELA[k].b),t=(performance.now()-t0)/1000;pelaBoca(a,k,()=>bolaFW(el,t,x,y,d*g*(1+.05*Math.sin(t*40))))}});
 await anda(ms,q=>{g=ease(q);corpo(a.m,-a.dx*.05*saiR(q),0,1+.05*saiR(q));const[x,y]=pontoVivo(a,GOELA[k].b);Cena.magia(x,y,COR[el],q*2.2);if(q<.8){const f=R(0,6.28),v=R(24,44);poe({k:'s',x:x+Math.cos(f)*v,y:y+Math.sin(f)*v,vx:-Math.cos(f)*v/10,vy:-Math.sin(f)*v/10,c:um(el?['#ffd257','#ff8a2e','#ffe9a8']:TOM[0]),w:R(1.4,2.8),n:11})}});return()=>{fim=1}}
// jato contínuo: o fogo lambe o alvo; a água empurra
async function jatoVivo(a,el,n,ms,kb){const nq=TVIVO[n][3],t0=performance.now(),vel=AVEL();let fim=0;const b0=pontoVivo(a,GOELA[kb].g),D=Math.hypot(a.x2-b0[0],a.y2-b0[1]),w=D*(el?1.34:1.3);
 poe({k:'x',x:0,y:0,n:1e9,fn(p){const k=(performance.now()-t0)*vel/ms;if(k>=1){p.t=p.n;return}const[x,y]=pontoVivo(a,GOELA[kb].g),an=Math.atan2(a.y2-y,a.x2-x),i=Math.min(nq-1,k*nq|0),L=Math.min(1,k*5)*Math.min(1,(1-k)*3);ctx.save();soArena();modo(1);luz(COR[el],x+Math.cos(an)*D*.45,y+Math.sin(an)*D*.45,D*.5,.34*L);luz(COR[el],a.x2,a.y2,D*.42,.3*L*Math.min(1,k*3));modo(0);ctx.restore();pelaBoca(a,kb,()=>{if(k<.66)bolaFW(el,k*4,x+Math.cos(an)*w*.012,y+Math.sin(an)*w*.012,a.altM*(el?.05:.054));pecaVivo(n,i,x,y,an,w,1,el?1.38:1.3,el?.24:.3)})}});
 let bat=0;await anda(ms*.72,k=>{const u=Math.min(1,k*2.25),x=a.x1+(a.x2-a.x1)*u,y=a.y1+(a.y2-a.y1)*u,f=Math.max(0,1-Math.max(0,k-.86)/.14);corpo(a.m,(el?-a.dx*.015:-a.dx*.03)*f+a.dx*.05*f+R(-1.1,1.1)*f,R(-.7,.7)*f,1+.07*f);Cena.magia(x,y,COR[el],3*f);
  if(u>=1&&f>.5){if(k-bat>(el?9:.2)||!bat){bat=k;estouroFW(el,a.x2+R(-12,12),a.y2+R(-16,12),a.alt*R(.34,.44),330);treme(0)}if(Math.random()<.6)(el?brasa:gota)(a.x2+R(-26,26),a.y2+R(-30,30),2,26)}else if(Math.random()<.5)(el?brasa:gota)(x,y,1,12)});Cena.magia(0,0,COR[el],0)}
// uma labareda: sai do corpo e vai reto, rápida, até o alvo
async function labareda(a,x0,y0,x1,y1,w0,w1,ms){const t0=performance.now(),an=Math.atan2(y1-y0,x1-x0),q0=R(0,16)|0;let k=0,fim=0;
 poe({k:'x',x:0,y:0,n:1e9,fn(p){if(fim){p.t=p.n;return}const z=k*k*.4+k*.6,w=w0+(w1-w0)*z,x=x0+(x1-x0)*z,y=y0+(y1-y0)*z,i=(q0+(performance.now()-t0)/1000*26|0)%16;ctx.save();soArena();modo(1);luz(COR[1],x,y,w*.5,.42);modo(0);ctx.restore();pecaVivo('labareda',i,x+Math.cos(an)*w*.06,y+Math.sin(an)*w*.06,an+Math.PI,w*Math.min(1,.45+k*2))}});
 await anda(ms,q=>{k=q;const z=q*q*.4+q*.6;if(Math.random()<.7)brasa(x0+(x1-x0)*z,y0+(y1-y0)*z,1,12)});fim=1}
const ATVIVO={
 // Quimera e Leviatã: juntam na boca e soltam tudo num jato só
 async jato(a,mo,k){const el=mo.el,n=QVIVO[k];toca(k==='n04'?'m01':k,Xm(a));const solta=await juntaBoca(a,el,k,a.altM*(el?.12:.14),el?330:400);solta();toca(el?'sopro':'v0',Xm(a),1,el?1:.7);toca('v'+el,Xm(a),.8,.9);bate(a,90,.9);await jatoVivo(a,el,n,el?1250:1180,k);batFW=el;volta(a)},
 // Fênix: três batidas de asa; cada uma joga três labaredas
 async asas(a){const W=a.altM*(FIG.m12?.lar||1),L=a.lado||1,P0=[[.2,.68],[.4,.56],[.64,.64]].map(([x,y])=>[a.xm+(x-.5)*W*L,a.peM-y*a.altM]);toca('m12',Xm(a));
  for(let b=0;b<3;b++){Cena.monstro(b?1:.6,2.1);await anda(b?230:320,k=>{corpo(a.m,-a.dx*.035*saiR(k),-7*saiR(k),1+.04*saiR(k));for(const[x,y]of P0)if(Math.random()<.5)brasa(x+R(-18,18),y+R(-14,14),1,8);Cena.magia(a.xm,a.peM-a.altM*.7,COR[1],k*1.6)});
   Cena.monstro(1,-2.2);toca('asa',Xm(a),1,.85+b*.08);toca('v1',Xm(a),.8,1+b*.12);anda(130,k=>corpo(a.m,a.dx*.06*k,-7*(1-k),1.05));
   const V=P0.map(([x,y],i)=>T(i*45).then(async()=>{const ult=b===2&&i===2,q=pontoCorpo(a,x,y),x1=a.x2+(ult?0:[-15,4,13][(i+b)%3]+R(-4,4)),y1=a.y2+(ult?0:[-26,14,-6][(i+b*2)%3]+R(-5,5));await labareda(a,q[0],q[1],x1,y1,a.altM*.46,a.alt*(.86+b*.09),270);if(ult)return;estouroFW(1,x1,y1,a.alt*(.4+b*.04),330);toca('b1',Xa(a),.4,1.15+i*.1);brasa(x1,y1,8,20)}));
   if(b<2){await T(170)}else await Promise.all(V)}
  Cena.magia(0,0,COR[1],0);Cena.monstro(0,0);batFW=1;volta(a)}};
const lancaFW=mo=>{const k=figM(mo),c=QUEMFW[k],el=mo.el;if(QVIVO[k]&&usaGL()&&fwOk(el)&&vivoOk(QVIVO[k])&&!calmo)return a=>k==='m12'?ATVIVO.asas(a,mo):ATVIVO.jato(a,mo,k);if(""")
# se a tira ainda não chegou, usa a bola aprovada, nunca o fogo antigo
r("const QUEMFW={","const QUEMFW={m11:[0,.17,.4],m12:[0,.15,.4],")
r("if(QUEMFW[k])carregaFW(mo.el);","if(QUEMFW[k]){carregaFW(mo.el);carregaVivo(QVIVO[k])}")
# Sereia e Kraken: um ataque só, sempre o mesmo, com ou sem o motor de efeitos
r("Ef.ok||k==='n05'?MAGO[k]","Ef.ok||['n05','m00','m02'].includes(k)?MAGO[k]")
i=t.rindex("async m00(a){toca('m00'");f=t.index('\n',i);m=t[i:f]
import re
m2=re.sub(r"const h=Ef\.solta\('rugido'.*?\)\)\)?;if\(h\)anda\(420,k=>h\.em\([^;]*?\)\)(?=\},i\*110)","",m)
if m2==m:
    a=m.index("const h=Ef.solta");b=m.index("},i*110)");m2=m[:a]+m[b:]
m2=m2.replace("*.55})","})").replace("await prep(a,300);","await prep(a,300);Cena.monstro(1,null);await T(90);").replace("await T(640);","await T(600);Cena.monstro(0,null);")
assert 'Cena.monstro(0' in m2 and 'Cena.monstro(1' in m2;t=t[:i]+m2+t[f:]
B=json.load(open('boca_m00.json'))
r('const BOCA={','const PEITO={m00:[.34,.63,.13,.11]};\nconst BOCA={"m00":'+json.dumps(B)+', ')
r("boca:BOCA[nb],","boca:BOCA[nb],peito:PEITO[nb],")
open(F,'w').write(t)
# respiração: o peito enche e desce, os ombros e a cabeça acompanham de leve; a cauda não estica
F='/home/user/duelo/cena.js';t=open(F).read()
r("uniform vec4 Rq[3],Bc;" if "uniform vec4 Rq[3],Bc;" in t else "uniform vec4 Oa[27];",("uniform vec4 Rq[3],Bc;" if "uniform vec4 Rq[3],Bc;" in t else "uniform vec4 Oa[27];")+"uniform vec4 Pq[3];uniform float Pv[3];")
a="{float q=smoothstep(.06,.62,u.y);u.x-=Rz.x*q;"
r(a,"{vec4 q=Pq[Jo];if(q.z>0.){float e=Pv[Jo];vec2 d=(u-q.xy)/q.zw;float f=exp(-dot(d,d)*1.3);u.y-=.0075*e*smoothstep(q.y-q.w*1.4,q.y+q.w*.6,u.y)*smoothstep(q.x+q.z*3.,q.x+q.z*1.6,u.x);u-=(u-q.xy)*f*.075*e;}}\n  "+a)
r("gl.uniform4fv(u('Rq'),rzQ);","gl.uniform4fv(u('Rq'),rzQ);gl.uniform4fv(u('Pq'),peQ);gl.uniform1fv(u('Pv'),pvQ);")
r("const sv=k=>","const peQ=new Float32Array(12),pvQ=new Float32Array(3),ss3=x=>x*x*(3-2*x),folego=T=>{const c=3.7,p=(T/c+.06*Math.sin(T*.31))%1;return p<.38?ss3(p/.38):p<.84?1-ss3((p-.38)/.46):0};\nconst sv=k=>")
r("osB.fill(0);rzQ.fill(0);","osB.fill(0);rzQ.fill(0);peQ.fill(0);")
r("tb?sv(bo):0],n*4);","tb?sv(bo):0],n*4);if(x.peito){peQ.set(x.peito,n*4);pvQ[n]=folego(T);rzQ[n*4+1]*=.15;rzQ[n*4+2]=0}")
open(F,'w').write(t);print('chamas certo')
