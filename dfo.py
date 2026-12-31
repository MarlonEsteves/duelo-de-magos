s=open('durt.js').read()
def r(a,b):
    global s;assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
r("P.forEach(X=>M.preparaD(X,mo));const v0","S.tt=(S.tt||0)+1;mo.fo=-1;if(FT&&t>=FI&&(t-FI)%FT===0){const fr=Math.round(mo.dano*FF)+6;mo.fo=P.some(X=>X.vida+(X.cour||0)+(X.luz||0)<=fr)?0:FP}mo.md=mo.dano+(mo.fo<0?0:mo.dano*(FF-1)/3);P.forEach(X=>M.preparaD(X,mo));const v0")
r("const f=mo.dano+D();","const f=Math.round(mo.dano*(i===mo.fo?FF:1))+D();")
r("P.forEach((X,k)=>M.apoiaD(X,P[1-k],mo,k));","{const g=mo.dano;mo.dano=Math.round(mo.md);P.forEach((X,k)=>M.apoiaD(X,P[1-k],mo,k));mo.dano=g}")
r("const M=require(R),modo","const[FT,FI,FF,FP]=(process.env.SO||'0,0,1,2').split(',').map(Number);const M=require(R),modo")
r("console.log(\"DR \"","console.log('TURNOS',(S.tt/S.ch).toFixed(2));console.log(\"DR \"")
open('dfo.js','w').write(s)
