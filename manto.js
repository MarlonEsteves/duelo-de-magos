// q = parte dos cristais que o lado testado põe no manto; REG = regra
const Q=+process.env.Q,REG=process.env.REG||'',ESP=process.env.ESP;
if(!isNaN(Q)){const on=(X,e,o,O)=>{if(!X.tr)return o;const d=X.def.reduce((a,b)=>a+b,0),a=X.atk.reduce((a,b)=>a+b,0);
 if(ESP){const O=X.opo;return O&&e===O.atk.indexOf(Math.max(...O.atk))&&d/(a+d+1)<Q?'def':'atk'}return d/(a+d+1)<Q?'def':'atk'};
const c0=M.compra;M.compra=function(X,c,op,onde){return c0.call(this,X,c,op,c.ops?on(X,c.ops[op][0],onde):onde)};
const r0=M.recebe;M.recebe=function(X,g,el,onde){const q=on(X,el,onde),r=r0.call(this,X,g,el,q);if(q==='def')this.vigia(X);return r};
const cs=M.compras;M.compras=function(A,B,...r){A.opo=B;B.opo=A;return cs.call(this,A,B,...r)};}
if(REG){const[p1,p2,vol]=REG.split(',').map(Number);M.ABS=0;M.FRAQ=0;
 M.prot=function(X,e){if(e>3)return 0;const m=this.manto(X);if(m<0)return 0;const t=X.def.reduce((a,b)=>a+b,0);return Math.round(t*(e===m?p2:p1))};
 const ex=M.extra;M.extra=function(A){return ex.call(this,A)+(A.sai||0)};
 const ch=M.choque;M.choque=function(v,a,b,A,B,...r){const g=this.venceu(a,b);A.sai=g==='eu'?Math.round((A.gd||0)*vol):0;B.sai=g==='ele'?Math.round((B.gd||0)*vol):0;const q=ch.call(this,v,a,b,A,B,...r);A.sai=B.sai=0;return q};
 const ap0=M.aplica;M.aplica=function(v,a,b,A,B,...r){const g=this.venceu(a,b),pa=A.arma==='perfurante',pb=B.arma==='perfurante',ga=A.gd||0,gb=B.gd||0,q=ap0.call(this,v,a,b,A,B,...r);
  if(g==='eu')A.gd=0;if(g==='ele')B.gd=0;if(b<4&&!pb)A.gd=(A.gd||0)+this.prot(A,b);if(a<4&&!pa)B.gd=(B.gd||0)+this.prot(B,a);return q}}
