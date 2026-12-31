// mede os golpes que chegam no mago (antes do escudo) e o que o Primordial barra
module.exports=M=>{const T=+process.env.T||0,DA=+process.env.DA||0;if(T){M.PRIMO=T;M.limP=X=>T+(process.env.SOB?(X.bon||0):0)}
let rod=1,L=[],A=null,B=null;const C={},W={},H={};let ui=0;const U={n:0,b:0,p:0,z:0};const mg=M.mago;let par=0;
M.mago=function(...a){const X=mg.apply(this,a);X.uid=ui++;if(par++%2===0)A=X;else B=X;return X};
const bo=M.bonus;M.bonus=function(r){if(r!==rod){rod=r}if(DA&&A&&!A.dei&&r===DA){A.dei=1;A.primos++}return bo.call(this,r)};
const nota=(X,d,c,q)=>{if(d<=0)return;const f=X.jo?'nivel '+String(1+3*Math.floor((X.jo.nj-1)/3)).padStart(2)+(q||''):q||('rodada '+(rod<=4?'01-04':rod<=7?'05-07':rod<=10?'08-10':rod<=13?'11-13':'14+')),k=f+(c?' CARGA':' normal');(H[k]=H[k]||[]).push(d);const fx=q?'dragao':rod<=7?'ate7':rod<=10?'8a10':rod<=13?'11a13':'14+';if(X.escudo&&!X.couraca){(C[fx]=C[fx]||{u:new Set,b:0}).b+=d-M.corE(d,X);C[fx].u.add(X.uid+'-'+rod)}if(X.primo){const w=W[fx]=W[fx]||{u:new Set,b:0,p:0};w.u.add(X.uid+'-'+rod);if(d>M.limP(X))w.b+=d;else w.p+=d;U.n++;if(d>M.limP(X)){U.b+=d;U.z++}else U.p+=d}};
const ch=M.choque;M.choque=function(v,a,b,X,Y,ca=0,cb=0){const r=ch.call(this,v,a,b,X,Y,ca,cb);if(M.__s)return r;const q=M.choque1(v,a,b,X,Y,ca,cb);if(M.__d){nota(X,q.eu,cb);nota(Y,q.ele,ca)}return r};
const ap=M.aplica;M.aplica=function(...a){M.__d=1;const r=ap.apply(this,a);M.__d=0;return r};
const so=M.sofre;M.sofre=function(X,f){nota(X,f,0,' dragao');return so.call(this,X,f)};
let at=0;const av=M.ativa;M.ativa=function(X){const r=av.call(this,X);if(r)at++;return r};
process.on('exit',()=>{const sh=o=>['ate7','8a10','dragao','11a13','14+'].filter(k=>o[k]).map(k=>k+' '+Math.round(o[k].b/o[k].u.size)).join(', ');console.log('T',M.PRIMO,'| Primordial segura por rodada de uso:',sh(W),'| Couraça:',sh(C));if(!process.env.MUDO)for(const k of Object.keys(H).sort()){const l=H[k].sort((a,b)=>a-b),p=x=>l[Math.min(l.length-1,l.length*x|0)];console.log(k.padEnd(26),'n',String(l.length).padStart(6),'meio',p(.5),'alto(9/10)',p(.9),'max',l.at(-1),'| passa de',[10,15,20,25,30,40,50].map(t=>t+':'+Math.round(100*l.filter(x=>x>t).length/l.length)+'%').join(' '))}
console.log('T',M.PRIMO,'ativou',at,'segurou por uso',(U.b/at).toFixed(0),'deixou passar por uso',(U.p/at).toFixed(0),'golpes barrados',(100*U.z/U.n).toFixed(0)+'%')})};
