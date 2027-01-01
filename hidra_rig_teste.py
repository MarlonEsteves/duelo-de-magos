# pinturas novas das criaturas de fogo e de água: juntas, boca, saída do golpe. As bocas sobrepostas das pinturas antigas saem
import re,json
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
RIG=dict(
m00=[[.3,.42,.24,.85,.28,.03,1.1,0],[.27,.7,.25,.86,.1,.04,1.3,.8,1],[.24,.6,.17,.33,.09,.05,1.2,2.2],[.47,.6,.57,.3,.09,.05,1.2,.6],[.66,.6,.95,.6,.19,-.07,1.4,1]],
m01=[[0.3, 0.385, 0.08, 0.485, 0.115, 0.085, 1.2, 0, 1, 0, 0.022], [0.36, 0.53, 0.13, 0.655, 0.118, 0.085, 1.2, 0.9, 1, 0, 0.022], [0.4, 0.63, 0.22, 0.87, 0.125, 0.085, 1.2, 1.9, 1, 0, 0.024], [0.455, 0.69, 0.405, 0.93, 0.085, 0.075, 1.2, 2.9, 1, 0, 0.016], [0.585, 0.67, 0.7, 0.885, 0.125, -0.085, 1.2, 6.9399999999999995, 1, 0, 0.024], [0.68, 0.53, 0.885, 0.75, 0.118, -0.085, 1.2, 7.84, 1, 0, 0.022], [0.735, 0.38, 0.935, 0.555, 0.115, -0.085, 1.2, 8.74, 1, 0, 0.022], [0.515, 0.6, 0.515, 0.84, 0.105, 0.055, 0.95, 2, 1], [0.345, 0.5, 0.3, 0.24, 0.095, 0.055, 0.95, 0.4], [0.69, 0.5, 0.735, 0.24, 0.095, -0.055, 0.95, 1.1]],
m02=[[.45,.6,.44,.93,.18,.03,1.1,0],[.22,.5,.15,.92,.14,.08,1,1],[.72,.52,.7,.86,.2,-.06,.9,2.1],[.2,.25,.05,.2,.11,.06,1.1,4.2],[.8,.25,.95,.2,.11,-.06,1.2,3.4],[.45,.35,.47,.08,.1,.05,1,2.5]],
m10=[[.33,.7,.06,.78,.2,.05,1.15,0,1],[.78,.35,.95,.48,.16,-.08,1.05,1]],
m11=[[.36,.68,.06,.76,.23,.045,1.1,0,1],[.56,.7,.5,.9,.13,.05,1.2,1.5],[.95,.35,.86,.84,.17,-.09,1.3,1.2]],
m12=[[.32,.58,.07,.66,.15,.06,1.2,.5,1],[.4,.68,.1,.92,.17,-.09,1.5,0,2],[.5,.62,.93,.85,.28,.09,1.5,.25,2],[.6,.33,.93,.15,.2,-.08,1.35,1.5]],
n00=[[.33,.6,.07,.68,.22,.045,1.1,0,1],[.85,.38,.95,.8,.16,-.09,1.2,1.2]],
n04=[[.33,.6,.08,.73,.2,.05,1,0,1],[.6,.68,.78,.88,.15,-.05,1,1]],
n10=[[.33,.6,.17,.62,.17,.03,1.1,0,1]],
n11=[[.3,.7,.07,.76,.16,.05,1.1,0,1],[.47,.72,.42,.86,.14,.04,1.25,1.7,1],[.7,.7,.86,.76,.15,-.05,1.15,3.1,1],[.75,.28,.95,.5,.15,-.1,1.5,1]],
n12=[[.4,.72,.33,.82,.12,.035,1.05,.5,1],[.25,.6,.05,.32,.2,.05,1,0,2],[.6,.75,.93,.45,.22,-.05,1,1,2]])
SAI=dict(m00=[.245,.765],m01=[.105,.6],m02=[.42,.55],m10=[.1,.75],m11=[.085,.67],m12=[.1,.62],n00=[.11,.67],n04=[.125,.705],n10=[.22,.54],n11=[.42,.81],n12=[.09,.37])
T=dict(m00=1.2,m10=1.15,n00=1.15,n10=1.15,m01=1.2,m11=1.1,n11=1.1,m02=1.05,m12=1.08,n12=1.08,n04=1.05)
j=lambda v:json.dumps(v,separators=(',',':'))
for k,v in RIG.items():
    t,n=re.subn(r'(?m)^%s:\[\[.*?\]\](,?)$'%k,lambda m:k+':'+j(v)+m[1],t);assert n==1,k
i=t.index('const SAIDA={');f=t.index('};',i);s=t[i:f]
for k,v in SAI.items():
    s,n=re.subn(r'\b%s:\[[^\]]*\]'%k,k+':'+j(v),s);assert n==1,k
t=t[:i]+s+t[f:]
i=t.index('const BOCA=')+11;f=t.index(';',i);B=json.loads(t[i:f]);[B.pop(k) for k in('m00','m01','m11','m12')];t=t[:i]+json.dumps(B)+t[f:]
i=t.index('const QUEMFW=');f=t.index('};',i)+2;t=t[:i]+'const QUEMFW={m10:[0,.17,.40],n10:[0,.15,.38],n11:[0,.13,.33,[[.1,.74],[.84,.74],[.435,.825]]],n12:[1,.14,.30],n00:[0,.17,.40],m01:[1,.075,.17,[[.105,.6],[.215,.82],[.405,.905]]],n04:[1,.16,.32]};'+t[f:]
i=t.index('/*FIG*/')+7;G,e=json.JSONDecoder().raw_decode(t[i:])
for k in('m00b','m01b','m11b','m12b'):G.pop(k,None)
for k,v in T.items():G[k]['tam']=v
from PIL import Image
for k in RIG:
    w,h=Image.open(f'/home/user/duelo/arte/{k}.webp').size;G[k]['lar']=round(w/h,3)
t=t[:i]+json.dumps(G)+t[i+e:]
# o começo do cometa sai da boca se desfazendo, sem corte reto
r("ctx.beginPath();ctx.rect(0,-h,k<1?L+w*.16:D,h*2);ctx.clip();if(Math.cos(an)<0)ctx.scale(1,-1);pecaFW(el,i%4*512,256+(i/4|0)*192,512,192,L-w*.849,-h/2,w,h);ctx.restore()","if(k>=1){ctx.beginPath();ctx.rect(0,-h,D,h*2);ctx.clip()}if(Math.cos(an)<0)ctx.scale(1,-1);const P=voaReto.p||(voaReto.p=Object.assign(document.createElement('canvas'),{width:512,height:192})),c=P.getContext('2d'),q=512/w,z0=(w*.849-L)*q;c.globalCompositeOperation='source-over';c.clearRect(0,0,512,192);for(let X=Math.max(0,(z0-d*.35*q)>>3<<3);X<512;X+=8){const u=Math.min(1,Math.max(.16,.16+(X-z0)/(Math.max(d*.15,Math.min(d*3.2,L*.75))*q)));c.drawImage(FW[el],i%4*512+X,256+(i/4|0)*192,8,192,X,96-96*u,8,192*u)}if(z0>-d*q){const g=c.createLinearGradient(z0-d*.3*q,0,z0+d*.3*q,0);g.addColorStop(0,'#0000');g.addColorStop(.4,'#0008');g.addColorStop(1,'#000');c.globalCompositeOperation='destination-in';c.fillStyle=g;c.fillRect(0,0,512,192)}ctx.imageSmoothingQuality='high';ctx.drawImage(P,L-w*.849,-h/2,w,h);ctx.restore()")
r("const w=d*6.4,h=w*.375,","if(k<1&&L<d*1.3)bolaFW(el,t,x0+(x1-x0)*z,y0+(y1-y0)*z,Math.max(d0,d*.75),1-L/(d*1.3));const w=d*6.4,h=w*.375,")
# a boca é medida na pintura: conta também o tamanho próprio de cada criatura
r("cx=rm.left+rm.width/2-aa.left;a.x1=cx","cx=rm.left+rm.width/2-aa.left;if(!ehDrg(mo)&&mo.el<2&&!'m01m02n12'.includes(k)){a.altM*=[.88,1,1.13][mo.nivel-1]*(FIG[k]?.tam||1)}a.x1=cx")
# Kraken: um ataque com os tentáculos azuis, o seguinte com os da cor do corpo
r(".concat(['fs_tent','fs_rocha'",".concat(['fs_tent','fs_tentv','fs_rocha'")
r("n!=='fs_tent'","!n.startsWith('fs_tent')");r("if(n==='fs_tent')for","if(n.startsWith('fs_tent'))for")
r("m02:['fs_tent']","m02:['fs_tent','fs_tentv']")
r("const PRECISA={","let vezTent=0;const tentDaVez=()=>doChao(vezTent++%2&&FX.fs_tentv?'fs_tentv':'fs_tent');\nconst PRECISA={")
r("doChao('fs_tent')","tentDaVez()",t.count("doChao('fs_tent')"))
import re as _re
t=_re.sub(r'(["\']?)fs_tent\1:\s*\{[^}]*\}',lambda m:m.group(0)+','+m.group(0).replace('fs_tent','fs_tentv'),t,count=1)
assert 'fs_tentv' in t.split('const FXN')[0] or 'fs_tentv":' in t or 'fs_tentv:' in t
# as bolas que esperam nas outras bocas acompanham o corpo quando ele avança
r(" corpo=(q,dx,dy,s)=>{if(usaGL())"," CPO={},corpo=(q,dx,dy,s)=>{CPO[q]=[dx,dy,s];if(usaGL())")
r("q.forEach(([x,y])=>bolaFW(el,(performance.now()-t0)/1000,x,y,d0))","const[u,v,z]=CPO[a.m]||[0,0,1];q.forEach(([x,y])=>bolaFW(el,(performance.now()-t0)/1000,a.xm+(x-a.xm)*z+u,a.peM-(a.peM-y)*z+v,d0))")
r("x0=B[i][0]+a.dx*.02,y0=B[i][1]","x0=n>1?a.xm+(B[i][0]-a.xm)*1.08+a.dx*.07:B[i][0]+a.dx*.02,y0=n>1?a.peM-(a.peM-B[i][1])*1.08:B[i][1]")
open(F,'w').write(t)
