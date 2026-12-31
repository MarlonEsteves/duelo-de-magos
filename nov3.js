const M=require('./nov2.js');
for(const n of['bebe','usa','ativa','montaEscudo']){const o=M[n];M[n]=function(X,...a){const v=X.vida,q=o.call(this,X,...a);if(n==='bebe'?X.vida>v:q)X.def1=1;return q}}
const f=M.fimRodada;M.fimRodada=function(X){if(X.cam==='nova'&&X.def1)X.r0--;X.def1=0;const q=f.call(this,X);if(X.cam==='nova'){X.rt=(X.rt||0)+1;M.SS=M.SS||[0,0];M.SS[0]+=X.r0;M.SS[1]+=X.rt}return q};
process.on('exit',()=>console.log(process.env.NM,'conta',(100*M.SS[0]/M.SS[1]).toFixed(0)+'% das rodadas'));module.exports=M;
