const M=require('./clreg.js');require('./sachk.js')(M);const S={n:0,c:0,p:0,b:0,mata:0,zero:0};const ap=M.aplica;const sc=M.sacrifica;let u=null;M.sacrifica=function(X){const c=sc.call(this,X);if(c){u=X;S.n++;S.c+=c;S.p+=c/X.max}return c};
const c0=M.tira;M.tira=c0;const ap2=M.aplica;M.aplica=function(...a){const r=ap2.apply(this,a);if(u){S.b+=(r.sac_ele||r.sac_eu||0);u=null}return r};
process.on('exit',()=>console.log(JSON.stringify({usos:S.n,custo:S.c/S.n,forca:S.f/S.n,ganhoBruto:S.b/S.n,mata:S.mata/S.n,semEfeito:S.zero/S.n})));module.exports=M;
