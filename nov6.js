const M=require('./nov2.js'),P=eval('('+process.env.P+')'),nv=(X,l)=>l[Math.min(3,Math.max(0,X.level-3))];
const e=M.extra;M.extra=function(A){return e.call(this,A)+(A.cam==='nova'?(P.lobo?nv(A,P.lobo):0)+(P.aguia&&A.pos===0?nv(A,P.aguia):0):0)};
if(P.urso){const c=M.choque;M.choque=function(v,a,b,A,B,...r){const q=c.call(this,v,a,b,A,B,...r);for(const[k,X]of[['eu',A],['ele',B]])if(X.cam==='nova'&&q[k])q[k]=Math.max(1,q[k]-nv(X,P.urso));return q};const s=M.sofre;M.sofre=function(X,f){return s.call(this,X,X.cam==='nova'?Math.max(1,f-nv(X,P.urso)):f)}}
if(P.cobra){const o=M.rega;M.rega=function(X){if(X.cam!=='nova'||X.vida<=0)return o.call(this,X);const v=X.vida;X.vida=Math.min(X.max,v+nv(X,P.cobra));return X.vida-v}}
module.exports=M;
