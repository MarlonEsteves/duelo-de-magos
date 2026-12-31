from clrun import *
import sys
def S(cap): return "{const c1=M.choque1;let q=0;const ap=M.aplica;M.aplica=function(v,a,b,A,B,...r){const o=[A,B].map(X=>X.veneno?X.vf:0),x=ap.call(this,v,a,b,A,B,...r);[A,B].forEach((X,i)=>{const Z=i?A:B;if(x&&x.veneno&&(x.g==='eu')===(i===1)&&Z.arma==='veneno')X.vf=Math.min(o[i]+this.fc(Z),this.fc(Z)*%d)});return x}};"%cap
R="M.ARC=[9,13,18,23];"
V={'acumula ate 3x':S(3),'acumula ate 5x':S(5),'acumula 3x + 10/14/18':S(3)+'M.FCAJ.veneno=[10,14,18,24]','acumula 3x + carga+':S(3)+R}
h=sys.argv[1]
roda([(n+' +caj',P+';'+o,h) for n,o in V.items()]+[(n,o,h) for n,o in list(V.items())[3:]]+[('hoje','',h)],2400)
