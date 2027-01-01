# pinturas novas das criaturas de fogo e de água: juntas, boca, saída do golpe. As bocas sobrepostas das pinturas antigas saem
import re,json
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
RIG=dict(
m00=[[.5,.45,.36,.85,.3,.04,1.1,0],[.37,.77,.33,.88,.12,.05,1.3,.8,1],[.5,.84,.85,.74,.16,.08,1.6,1.4],[.26,.66,.08,.78,.1,.07,1.2,2.2],[.6,.58,.78,.46,.09,.05,1.2,.6],[.6,.11,.85,.15,.13,.1,1.5,1]],
m01=[[.3,.58,.06,.66,.1,.08,1.2,0,1],[.38,.65,.2,.83,.1,.075,1.05,1.3,1],[.45,.62,.36,.92,.1,.07,1.3,2.6,1],[.55,.62,.65,.92,.1,-.07,1.15,3.7],[.6,.58,.93,.76,.1,-.08,1.25,4.9],[.62,.5,.93,.62,.09,-.07,1.1,.7],[.43,.48,.31,.4,.12,.04,.95,2,1],[.74,.3,.81,.42,.1,.1,1.4,1]],
m02=[[.52,.5,.52,.8,.24,.03,1.1,0],[.3,.48,.07,.5,.13,.06,1,1],[.21,.5,.13,.76,.11,.09,1.1,4.2],[.75,.5,.85,.88,.2,-.08,.9,2.1],[.75,.3,.93,.2,.12,-.06,1.2,3.4],[.25,.28,.06,.32,.11,.07,1,2.5]],
m10=[[.33,.6,.06,.68,.2,.05,1.15,0,1],[.82,.4,.82,.92,.26,-.08,1.05,1]],
m11=[[.35,.66,.08,.65,.25,.045,1.1,0,1],[.62,.65,.55,.87,.14,.05,1.2,1.5],[.93,.5,.8,.81,.16,-.09,1.3,1.2]],
m12=[[.3,.6,.17,.66,.15,.06,1.2,.5,1],[.25,.68,.06,.9,.2,-.09,1.5,0,2],[.42,.6,.93,.9,.3,.09,1.5,.25,2],[.55,.28,.9,.45,.25,-.08,1.35,1.5]],
n00=[[.35,.62,.07,.66,.22,.045,1.1,0,1],[.82,.25,.95,.5,.18,-.09,1.2,1.2]],
n04=[[.35,.65,.08,.78,.22,.05,1,0,1],[.4,.88,.62,.9,.1,.05,1,1],[.88,.15,.97,.3,.12,.08,1.3,1.4]],
n10=[[.3,.6,.12,.62,.16,.03,1.1,0,1]],
n11=[[.28,.68,.08,.8,.15,.05,1.1,0,1],[.45,.72,.42,.9,.14,.04,1.25,1.7,1],[.68,.68,.83,.8,.15,-.05,1.15,3.1,1],[.72,.28,.92,.48,.14,-.1,1.5,1]],
n12=[[.38,.76,.37,.84,.11,.035,1.05,.5,1],[.28,.77,.06,.5,.2,.05,1,0,2],[.58,.78,.93,.5,.22,-.05,1,1,2]])
SAI=dict(m00=[.33,.81],m01=[.3,.37],m02=[.46,.52],m10=[.1,.66],m11=[.11,.59],m12=[.15,.66],n00=[.12,.57],n04=[.13,.76],n10=[.19,.5],n11=[.42,.8],n12=[.2,.4])
T=dict(m10=.95,n00=.95)
j=lambda v:json.dumps(v,separators=(',',':'))
for k,v in RIG.items():
    t,n=re.subn(r'(?m)^%s:\[\[.*?\]\](,?)$'%k,lambda m:k+':'+j(v)+m[1],t);assert n==1,k
i=t.index('const SAIDA={');f=t.index('};',i);s=t[i:f]
for k,v in SAI.items():
    s,n=re.subn(r'\b%s:\[[^\]]*\]'%k,k+':'+j(v),s);assert n==1,k
t=t[:i]+s+t[f:]
i=t.index('const BOCA=')+11;f=t.index(';',i);B=json.loads(t[i:f]);[B.pop(k) for k in('m00','m01','m11','m12')];t=t[:i]+json.dumps(B)+t[f:]
i=t.index('const QUEMFW=');f=t.index('};',i)+2;t=t[:i]+'const QUEMFW={m10:[0,.17,.40],n10:[0,.15,.38],n11:[0,.13,.33,[[.13,.73],[.84,.73],[.42,.8]]],n12:[1,.14,.30],n00:[0,.17,.40],m01:[1,.075,.17,[[.05,.635],[.16,.815],[.355,.9]]],n04:[1,.16,.32]};'+t[f:]
i=t.index('/*FIG*/')+7;G,e=json.JSONDecoder().raw_decode(t[i:])
for k in('m00b','m01b','m11b','m12b'):G.pop(k,None)
for k,v in T.items():G[k]['tam']=v
t=t[:i]+json.dumps(G)+t[i+e:]
# o começo do cometa sai da boca se desfazendo, sem corte reto
r("ctx.beginPath();ctx.rect(0,-h,k<1?L+w*.16:D,h*2);ctx.clip();if(Math.cos(an)<0)ctx.scale(1,-1);pecaFW(el,i%4*512,256+(i/4|0)*192,512,192,L-w*.849,-h/2,w,h);ctx.restore()","if(k>=1){ctx.beginPath();ctx.rect(0,-h,D,h*2);ctx.clip()}if(Math.cos(an)<0)ctx.scale(1,-1);const P=voaReto.p||(voaReto.p=Object.assign(document.createElement('canvas'),{width:512,height:192})),c=P.getContext('2d'),q=512/w,z0=(w*.849-L)*q;c.globalCompositeOperation='source-over';c.clearRect(0,0,512,192);for(let X=Math.max(0,(z0-d*.35*q)>>3<<3);X<512;X+=8){const u=Math.min(1,Math.max(.16,.16+(X-z0)/(Math.max(d*.15,Math.min(d*3.2,L*.75))*q)));c.drawImage(FW[el],i%4*512+X,256+(i/4|0)*192,8,192,X,96-96*u,8,192*u)}if(z0>-d*q){const g=c.createLinearGradient(z0-d*.3*q,0,z0+d*.3*q,0);g.addColorStop(0,'#0000');g.addColorStop(.4,'#0008');g.addColorStop(1,'#000');c.globalCompositeOperation='destination-in';c.fillStyle=g;c.fillRect(0,0,512,192)}ctx.imageSmoothingQuality='high';ctx.drawImage(P,L-w*.849,-h/2,w,h);ctx.restore()")
r("const w=d*6.4,h=w*.375,","if(k<1&&L<d*1.3)bolaFW(el,t,x0+(x1-x0)*z,y0+(y1-y0)*z,Math.max(d0,d*.75),1-L/(d*1.3));const w=d*6.4,h=w*.375,")
open(F,'w').write(t)
