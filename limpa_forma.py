import re
a=open('atelie.js').read()
def corta(x,y,n=''):
    global a
    i=a.index(x);j=a.index(y,i);a=a[:i]+n+a[j:]
def r(x,y):
    global a
    assert a.count(x)==1,(x[:60],a.count(x));a=a.replace(x,y)
corta(",CHAO=/^(mg3",";\nfunction desce");corta("function desce","async function figura");a=a.replace(";\nasync function figura",";\nasync function figura")
corta(",R=.05*h,chao=",",cp=new Float32Array(T)")
corta("  const dn=new Float32Array(n1)","  // desenho no pano")
r("fim(fi)-h*.03","b[fi]-h*.03")
corta("if(forma!=='reto'){gt.beginPath()","\n  if(V.cost&&")
r("(forma==='ponta'?fim(i):Math.min(fim(i),b[i]-(chao&&forma==='ondas'?(maxd*.62):0)))-u*2.2","b[i]-u*2.2")
# aro azul da luz antiga em volta da bota pega a cor da bota
r("if(!add.length)break;for(const i of add)L[i]=1}}","if(!add.length)break;for(const i of add)L[i]=1}\n  const bt=[];for(let i=0;i<T;i++)if(!L[i]&&d[i*4+3]&&d[i*4+2]>d[i*4]+22&&i>T*.8){const x=i%w,r=Math.round(3*e);for(const k of[1,r])if((x>=k&&L[i-k]===4)||(x<w-k&&L[i+k]===4)||(i>=k*w&&L[i-k*w]===4)||(i<T-k*w&&L[i+k*w]===4)){bt.push(i);break}}for(const i of bt)L[i]=4}")
assert 'forma' not in a[a.index('async function figura'):a.index('// estandarte')],re.findall('.{40}forma.{40}',a[a.index('async function figura'):a.index('// estandarte')])
open('atelie.js','w').write(a)
