export E='primo:compra' NM='semvinte ' NOVA=1 RG=$PWD/an.js
export OP='''const lp=M.choque;M.choque=function(v,a,b,A,B,ca=0,cb=0,vb=v){const pa=A.primo,pb=B.primo;A.primo=B.primo=false;const r=lp.call(this,v,a,b,A,B,ca,cb,vb);A.primo=pa;B.primo=pb;for(const[k,X,g]of[["eu",A,"ele"],["ele",B,"eu"]]){const d=r[k];if(X.primo&&d-(r.g===g?25:0)>this.limP(X)){r["p"+k]=d;r[k]=0;if(r.g===g)r.g=null}}return r}'''
timeout 80 node durr.js 9000 1 1 > fila_32.log 2>&1
