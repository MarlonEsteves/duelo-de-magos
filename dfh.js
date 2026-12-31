// duração da partida conforme o modo de voltar do dragão: node drag_dur.js N n modo
const fs=require('fs'),R=process.env.RG||'/home/user/duelo/regras.js';let s=fs.readFileSync('balr.js','utf8').split('\nconst ni=')[0].replace(/^\/\/.*\n/,'');
const trc=(a,b)=>{if(!s.includes(a))throw a;s=s.replace(a,b)};
trc("if(M.temMonstro(rod)){","if(rod===M.RDRAG){dragao(A,B,na,nb)}else if(M.temMonstro(rod)){");trc("if(M.temMonstro(rod+1)){","if(M.temMonstro(rod+1)&&rod+1!==M.RDRAG){");
trc("M.bebeSo(A);M.bebeSo(B);let za","M.bebeSo(A,B);M.bebeSo(B,A);let za");trc("M.recebe(X,g,mo.el0??mo.el,'atk');","M.recebe(X,g,mo.el,'atk');if(mo.vida<=0)cai(X);");
const M=require(R);if(process.env.SF)M.SOPF=+process.env.SF;if(process.env.DV)M.DRDV=JSON.parse(process.env.DV);if(process.env.SF)M.SOPF=+process.env.SF;const modo=process.argv[4],D=()=>1+(Math.random()*6|0),S={ch:0,ven:0,va:0,vd:0,min:0,cedo:0};
const m={exports:{}};
let KJ={},NP=0;function cai(X){NP++;if(process.env.SEM)return;M.espolio(X)}
function dragao(A,B,na,nb){S.ch++;S.arm=(S.arm||0)+(!!A.arma+!!B.arma)/2;S.nl=(S.nl||0)+(A.nl+B.nl)/2;const P=[A,B],n=[na,nb],mo=M.dragao(M.sorteia(),A,B),a0=P.map(X=>X.vida),mx=P.map(X=>X.max);
 P.forEach(X=>M.entra(X));if(modo==='A')P.forEach((X,k)=>X.vida=a0[k]);let ok=true;
 f:for(let t=0;t<40;t++){S.tt=(S.tt||0)+1;P.forEach(X=>M.preparaD(X,mo));const v0=[D(),D(),D()],vs=P.map(X=>M.dz(X,v0)),z=P.map((X,k)=>M.magiasD(X,P[1-k],vs[k],mo,11,n[k]));P.forEach((X,k)=>M.apoiaD(X,P[1-k],mo,k));
  let i=0;for(;i<3;i++){for(const k of[0,1]){const X=P[k],e=z[k].m[i];X.pos=i;{const q=(M.caiMt?M.caiMt(X,mo,k):0)+(M.raio?M.raio(X,vs[k][i]):0);if(q)M.fereDragao(mo,X,k,q)}const c=z[k].s===i?M.gasta(X,e):0;if(e===4){M.junta?.(X);continue}M.suga(X,M.fereDragao(mo,X,k,M.caca(vs[k][i],e,9.5,X,1,c).dano));M.cresceMt?.(X,mo,e===1,k);if(mo.vida<=0)break f}
   if(M.puxaD(mo,P,i))continue;S.sf=(S.sf||0)+(mo.ar||0);const f=M.soltaD(mo)+D();P.forEach((X,k)=>{const r=M.sofre(X,f);mo.st.tomou[k]+=Math.min(r.leva,X.vida);X.cour-=r.cou;M.tira(X,r.leva);if(r.bl)M.quebra?.(X);if(r.volta)M.fereDragao(mo,X,k,r.volta)});if(!A.vida||!B.vida){ok=false;break f}if(mo.vida<=0)break f}
  P.forEach((X,k)=>{M.guarda(X,z[k].m,vs[k]);X.salvo=X.primo=X.refl=false});if(mo.vida>0)M.regaD(P,mo)}
 const fim=P.map(X=>X.vida);const kd=[A.cam,B.cam];for(const c of new Set(kd)){const z=(S.dc??={})[c]??=[0,0];z[1]++;z[0]+=+ok}{const b=(A.cam==="druida")+(B.cam==="druida"),z=(S.dn??={})[b]??=[0,0];z[1]++;z[0]+=+ok}if(ok){S.ven++;M.pagaDragao(A,B,mo)}else M.perdeDragao(A,B,mo);
 if(modo!=='0'&&!process.env.NOVA)P.forEach((X,k)=>{const up=X.max-mx[k];let q=modo==='A'?fim[k]:modo==='B'?a0[k]-(mx[k]-fim[k]):a0[k]*fim[k]/mx[k];X.vida=Math.max(1,Math.round(Math.max(q,modo==='P'?a0[k]*.2:0)+up))});
 P.forEach((X,k)=>{S.va+=a0[k]/mx[k]/2;S.vd+=X.vida/X.max/2;S.min+=(X.vida<=.1*X.max)/2})}
{const g=M.fimRodada;M.fimRodada=function(X){const c=X.cam==="clerigo",a=c?X.luz:0,v=g.call(this,X);if(c){S.cr=(S.cr||0)+1;S.cl=(S.cl||0)+(X.luz>0);S.cm=(S.cm||0)+X.luz}return v};const q=M.gastaL;M.gastaL=function(X,d){const n=q.call(this,X,d);S.cg=(S.cg||0)+n;return n}}
new Function('require','process','module','dragao','cai',s)(p=>p.includes('reg')||p.startsWith('/')?M:require(p),process,m,dragao,cai);
if(process.env.BO)M.bonus=eval(process.env.BO);const CU=+(process.env.CU||1);if(CU<1){const bb=M.bebe;M.bebe=function(X){const v=X.vida,g=bb.call(this,X);if(!X.bon||g<=0)return g;const h=Math.ceil(g*CU);X.vida=v+h;return h}}process.on('exit',()=>console.log('DRAGAO vence',(100*S.ven/S.ch).toFixed(0)+'% de',S.ch,'quase morto',(100*S.min/S.ch).toFixed(0)+'%'));
const N=+process.argv[2],n=+process.argv[3],b=n>.9?M.IAD:M.IA0,rs=[];let w=0;for(let i=0;i<N;i++){const r=m.exports(1,b,n,process.env.NB?M.IA0:b,+(process.env.NB||n));rs.push(r[1]);w+=r[0]}
rs.sort((a,b)=>a-b);const p=x=>(100*x/S.ch).toFixed(0)+'%';
console.log('acaba na 11:'+(100*rs.filter(x=>x===11).length/N|0)+'% até 12:'+(100*rs.filter(x=>x<=12).length/N|0)+'%',process.env.BO,'cura',CU,'até15',(100*rs.filter(x=>x<=16).length/N|0)+'% ate16',(100*rs.filter(x=>x<=15).length/N|0)+'%',modo,'n',n,'| média',(rs.reduce((a,b)=>a+b)/N).toFixed(1),'metade até',rs[N>>1],'9 em 10 até',rs[N*.9|0],'maior',rs[N-1],'| chega ao dragão',(100*S.ch/N|0)+'%','vence',p(S.ven),'vida antes',p(S.va),'depois',p(S.vd),'quase morto',p(S.min),'com cajado',p(S.arm),'nivel',(S.nl/S.ch).toFixed(2),'monstros/partida',(NP/N/2).toFixed(1),'| lado1',(w/N|0)+'%');
console.log("TURNOS",(S.tt/S.ch).toFixed(2),"sopros",(S.sf/S.ch).toFixed(2),"por druidas",Object.entries(S.dn).map(([k,[a,b]])=>`${k}: ${(100*a/b).toFixed(0)}% de ${b}`).join(" | "));console.log("DR "+JSON.stringify(S.dc))
console.log("LUZ",(S.cl/S.cr).toFixed(2),(S.cm/S.cr).toFixed(1),"segura/rodada",(S.cg/S.cr).toFixed(1))
