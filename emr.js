// K=nada | dado (cada dado perdido no dano dá força fixa) | rod (só o saldo da rodada). V=parte devolvida, T=teto por rodada
const M=require('./clr.js'),K=process.env.K||'nada',V=+process.env.V||1,T=+process.env.T||999;
const L=[];const mg=M.mago;M.mago=function(...a){const X=mg.apply(this,a);L.push(X);return X};
let R=null;const s={dv:0,da:0,ro:0,r1:0,r2:0,rv:0,rp:0,rt:0,sol:0,par:new Set()};
const ca=M.carga;M.carga=function(X,e){const c=ca.call(this,X,e);return e<4?c+(X.tro||0):c};
const ga=M.gasta;M.gasta=function(X,e){const t=e<4?X.tro||0:0,r=ga.call(this,X,e);if(t){s.sol+=t;X.tro=0}return r};
const ap=M.aplica;M.aplica=function(v,a,b,A,B,c1,c2,vb){const r=ap.apply(this,arguments);if(R&&(R.A!==A||R.B!==B)){fecha(R);R=null}if(!R)R={A,B,g:[0,0],d:[0,0],p:[0,0],x:[0,0]};s.par.add(A);const de=r.eu+(r.cou_eu||0),dl=r.ele+(r.cou_ele||0);R.d[0]+=de;R.d[1]+=dl;s.da++;if(r.g){s.dv++;const k=r.g==='eu'?0:1,d=k?dl-de:de-dl;R.g[k]++;if(d>0){R.p[k]++;R.x[k]+=d}}return r};
function fecha(r){s.ro++;const p=r.p[0]+r.p[1];if(p)s.r1++;if(p>1)s.r2++;s.nd=(s.nd||0)+p;if(r.g[0]!==r.g[1]){s.rv++;const k=r.g[0]>r.g[1]?0:1,d=r.d[k]-r.d[1-k];if(d>0){s.rp++;s.rt+=d}}
 [r.A,r.B].forEach((Z,k)=>{let q=0;if(K==='dado')q=r.x[k];if(K==='rod'&&r.g[k]>r.g[1-k])q=Math.max(0,r.d[k]-r.d[1-k]);q=Math.min(T,Math.round(q*V));if(q)Z.tro=Math.min(T*2,(Z.tro||0)+q)})}
const fr=M.fimRodada;M.fimRodada=function(X){if(R&&X===R.A){const r=R;R=null;fecha(r)}return fr.apply(this,arguments)};
process.on('exit',()=>{const f=X=>{const t=X.atk.reduce((a,b)=>a+b,0);return t?Math.max(...X.atk)/t:0};let n=0,w=0;for(let i=0;i+1<L.length;i+=2){const A=L[i],B=L[i+1];if(!(A.vida>0)===!(B.vida>0))continue;const d=f(A)-f(B);if(Math.abs(d)<.12)continue;n++;w+=(d>0)===(A.vida>0)}const G=s.par.size;
 console.log(K,V,T,'| partidas',G,'rodadas de duelo/partida',(s.ro/G).toFixed(1),'dados que perderam no dano/partida',(s.nd/G).toFixed(1),'| rodadas com 1+:',(100*s.r1/s.ro).toFixed(0)+'%','com 2+:',(100*s.r2/s.ro).toFixed(0)+'%','| venceu mais elementos e tomou mais na rodada:',(100*s.rp/s.rv).toFixed(0)+'% (dif '+(s.rt/s.rp).toFixed(0)+')','| solto/partida',(s.sol/G).toFixed(0),'| mais focado vence',(100*w/n).toFixed(1)+'% de '+n)});module.exports=M;
