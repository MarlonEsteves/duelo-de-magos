// duração da partida conforme o modo de voltar do dragão: node drag_dur.js N n modo
const fs=require('fs'),R=process.env.RG||'/home/user/duelo/regras.js';let s=fs.readFileSync('bal.js','utf8').split('\nconst ni=')[0].replace(/^\/\/.*\n/,'');
const trc=(a,b)=>{if(!s.includes(a))throw a;s=s.replace(a,b)};
trc("if(M.temMonstro(rod)){","if(rod===M.RDRAG){dragao(A,B,na,nb)}else if(M.temMonstro(rod)){");trc("if(M.temMonstro(rod+1)){","if(M.temMonstro(rod+1)&&rod+1!==M.RDRAG){");
const M=require(R),modo=process.argv[4],D=()=>1+(Math.random()*6|0),S={ch:0,ven:0,va:0,vd:0,min:0,cedo:0};
const m={exports:{}};
function dragao(A,B,na,nb){S.ch++;const P=[A,B],n=[na,nb],mo=M.dragao(M.sorteia(),A,B),a0=P.map(X=>X.vida),mx=P.map(X=>X.max);
 P.forEach(X=>M.entra(X));if(modo==='A')P.forEach((X,k)=>X.vida=a0[k]);let ok=true;
 f:for(let t=0;t<40;t++){P.forEach(X=>M.preparaD(X,mo));const v=[D(),D(),D()],z=P.map((X,k)=>M.magiasD(X,P[1-k],v,mo,11,n[k]));P.forEach((X,k)=>M.apoiaD(X,P[1-k],mo,k));
  let i=0;for(;i<3;i++){for(const k of[0,1]){const X=P[k],e=z[k].m[i],c=z[k].s===i?M.gasta(X,e):0;if(e===4){M.junta?.(X);continue}M.suga(X,M.fereDragao(mo,X,k,M.caca(v[i],e,9.5,X,1,c).dano));if(mo.vida<=0)break f}
   const f=mo.dano+D();P.forEach((X,k)=>{const r=M.sofre(X,f);mo.st.tomou[k]+=Math.min(r.leva,X.vida);M.tira(X,r.leva);if(r.volta)M.fereDragao(mo,X,k,r.volta)});if(!A.vida||!B.vida){ok=false;break f}if(mo.vida<=0)break f}
  P.forEach((X,k)=>{M.guarda(X,z[k].m,v);X.salvo=X.primo=X.refl=X.escudo=false})}
 const fim=P.map(X=>X.vida);if(ok){S.ven++;M.pagaDragao(A,B,mo)}else M.perdeDragao(A,B);
 if(modo!=='0'&&!process.env.NOVA)P.forEach((X,k)=>{const up=X.max-mx[k];let q=modo==='A'?fim[k]:modo==='B'?a0[k]-(mx[k]-fim[k]):a0[k]*fim[k]/mx[k];X.vida=Math.max(1,Math.round(Math.max(q,modo==='P'?a0[k]*.2:0)+up))});
 P.forEach((X,k)=>{S.va+=a0[k]/mx[k]/2;S.vd+=X.vida/X.max/2;S.min+=(X.vida<=.1*X.max)/2})}
new Function('require','process','module','dragao',s)(p=>p.includes('reg')||p.startsWith('/')?M:require(p),process,m,dragao);
if(process.env.BO)M.bonus=eval(process.env.BO);const Z={n:0,golpes:0,bruto:0,leva:0,zero:0,primo:0,cura:0,ouro:0};const ap=M.aplica;M.aplica=function(v,a,b,A,B,...r){const x=A.vida+B.vida,p=A.primo+B.primo;const o=ap.call(this,v,a,b,A,B,...r);if(A.bon>8){Z.golpes++;Z.bruto+=v;const d=x-A.vida-B.vida;Z.leva+=d;Z.zero+=d<=0;Z.primo+=p>(A.primo+B.primo)}return o};const bb=M.bebeSo;M.bebeSo=function(X){const g=bb.call(this,X);if(X.bon>8)Z.cura+=g||0;return g};process.on('exit',()=>console.log(JSON.stringify(Z)));const N=+process.argv[2],n=+process.argv[3],b=n>.9?M.IAD:M.IA0,rs=[];let w=0;for(let i=0;i<N;i++){const r=m.exports(1,b,n,b,n);rs.push(r[1]);w+=r[0]}
rs.sort((a,b)=>a-b);const p=x=>(100*x/S.ch).toFixed(0)+'%';
console.log(process.env.BO,'até15',(100*rs.filter(x=>x<=15).length/N|0)+'%',modo,'n',n,'| média',(rs.reduce((a,b)=>a+b)/N).toFixed(1),'metade até',rs[N>>1],'9 em 10 até',rs[N*.9|0],'maior',rs[N-1],'| chega ao dragão',(100*S.ch/N|0)+'%','vence',p(S.ven),'vida antes',p(S.va),'depois',p(S.vd),'quase morto',p(S.min),'| lado1',(w/N|0)+'%');
