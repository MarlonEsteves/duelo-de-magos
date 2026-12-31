F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
r("VERP=30","VERP=31")
# o lobo: chamas só nas patas, ficando para trás; ele para antes do alvo e as garras saem no alvo, nunca em cima dele
r("async function boteA(","""const patasL=(x,y,h,v,n)=>{for(let i=0;i<n;i++)P.push({k:'f',x:x-v*h*R(.02,.3),y:y+h*R(.36,.44),vx:-v*R(1,3.4),vy:R(-1.3,-.2),g:-.03,w:h*R(.03,.055),t:0,n:R(12,22)});if(Math.random()<.5)brasa(x-v*h*.2,y+h*.4,1,5);vai()};
async function boteA(""")
r("D=.74*q,dx=","lb=e===1,D=lb?(q<1?.3:.46):.74*q,dx=")
r("if(Math.random()<.7)CORPOE[e](x0-dx*.1*z*s,y0,ha*.8);","if(lb)patasL(x0-dx*.1*z*s,y0,ha,v,1);else if(Math.random()<.7)CORPOE[e](x0-dx*.1*z*s,y0,ha*.8);")
r("CORPOE[e](x0+dx*s*(-.1+1.1*z),y0+(dy*z-26*a)*s,ha*(meu?.8-.25*z:.8));","lb?patasL(x0+dx*s*(-.1+1.1*z),y0+(dy*z-26*a)*s,ha*(meu?1-.2*z:1),v,3):CORPOE[e](x0+dx*s*(-.1+1.1*z),y0+(dy*z-26*a)*s,ha*(meu?.8-.25*z:.8));")
r("const gx=x0+(x2-x0)*q,gy=y0+(y2-y0)*q;if(e)garras(e,gx,gy,ht*.95*f,v);GOLPEE[e](gx,gy,ht*.8,f);","const gx=lb?x2+v*ht*.05:x0+(x2-x0)*q,gy=lb?y2:y0+(y2-y0)*q,gt=lb?ht*Math.min(.72,.62*f)*(q<1?.75:1):ht*.95*f;if(e)garras(e,gx,gy,gt,v);if(lb){brasa(gx,gy,q<1?16:34,26);vai()}else GOLPEE[e](gx,gy,ht*.8,f);")
r("if(q<1)await vo;else await T(90)}","if(q<1)await vo;else await T(lb?200:90)}")
r("anima(46,(p,k)=>{const g=1-k,al=","anima(e===1?32:46,(p,k)=>{const g=1-k,al=")
# antes de se transformar ele ainda é o mago: ataca com o cajado
r("if(E[de]?.pel&&e===E[de].esp&&e<4)return","if(E[de]?.pel&&E['pv'+de]&&!E['qd'+de]&&e===E[de].esp&&e<4)return")
open(F,'w').write(t)
