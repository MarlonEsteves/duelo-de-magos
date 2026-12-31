// classes novas em teste: C=bruxo|xama|alq|crono, P=parâmetros; AP=1 enfrenta aprendiz
const M=require('./an.js'),C=process.env.C,P=eval('('+(process.env.P||'{}')+')'),N='nova';
M.CAJCL[N]=P.caj||'oculto';M.AFEL[N]=2;M.AFEL=new Proxy(M.AFEL,{});
const cs=M.camSo;M.camSo=function(X,...a){if(!X.tr)return cs.call(this,X,...a);const e=X.atk.indexOf(Math.max(...X.atk));this.AFEL[N]=e;this.segueCam(X,N,e);X.r0=0;return N};
const pc=M.podeCam;M.podeCam=function(X){return process.env.AP&&!X.tr?false:pc.call(this,X)};
const nivel=(X,l)=>Array.isArray(l)?l[Math.min(3,Math.max(0,X.level-3))]:l,U=Math.random;
const ex=M.extra;M.extra=function(A){let b=ex.call(this,A);if(A.cam===N){if(C==='alq'&&A.buf)b+=nivel(A,P.b);if(C==='crono')b+=Math.min(P.max||99,P.k*A.r0)}return b};
if(C==='alq'){const bb=M.bebe;M.bebe=function(X,...a){const v=X.vida,r=bb.call(this,X,...a);if(X.vida>v&&X.cam===N)X.buf=1;return r}}
const fr=M.fimRodada;M.fimRodada=function(X){if(X.cam===N)X.r0++;return fr.call(this,X)};
const d10=(v,i)=>P.quais.includes(i)?Math.max(1,Math.ceil((v-1+U())*10/6))*(P.m||1):v;
const ap=M.aplica;M.aplica=function(v,a,b,A,B,ca,cb,vb=v){const i=A.pos==null?0:A.pos+1;let va=v;if(C==='bruxo'){if(A.cam===N&&a<4)va=d10(v,i);if(B.cam===N&&b<4)vb=d10(vb,i)}
 const q=ap.call(this,va,a,b,A,B,ca,cb,vb);for(const[X,O,e,k,w]of[[A,B,a,b,'ele'],[B,A,b,a,'eu']]){if(X.cam!==N)continue;if(e<4&&X.buf)X.buf=0;
 if(C==='bruxo'&&P.mal&&k<4&&k===X.amal&&O.vida>0&&!O.jaM){O.jaM=1;this.tira(O,nivel(X,P.mal))}
 if(C==='xama'&&i===2&&O.vida>0&&X.vida>0)this.tira(O,nivel(X,P.e))}
 if(i===2)for(const X of[A,B]){X.jaM=0}
 if(i===0||1)for(const[X,O]of[[A,B],[B,A]])if(X.cam===N&&i===2)X.amal=O.atk.indexOf(Math.max(...O.atk));return q};
module.exports=M;
