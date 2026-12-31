// duelo entre duas cabeças: node ia.js N 'jsonA' nA 'jsonB' nB [jeito de A]
const M=require(process.env.RG||'./regf.js');const d=()=>1+(Math.random()*6|0),rn=n=>Math.random()*n|0;
function luta(a,na,b,nb,jeito){const A=M.mago(),B=M.mago(),P=[[A,na],[B,nb]];A.ia=a;B.ia=b;A.hv=[];B.hv=[];let k=M.baralho(),rod=0,fin=false,pr=[0,0];
 for(;;){rod++;if(rod>60)return[.5,rod];if(!fin){
  if(M.temMonstro(rod)){const L=[];for(const q of[0,1]){const[X,n]=P[q],mo=M.monstro(M.nivel(X,pr[q],rod,n),pr[q],rod);for(let w=0;;w++){M.bebeSo(X);const{v,gs}=L[w]||(L[w]={v:[d(),d(),d()],gs:M.golpes()}),v2=M.dz(X,v),p=M.cacador(v2,X,mo,n),zz=M.especial(X,P[1-q][0],v2,p,mo,rod,n),z=M.ordSo(X,v2,zz.m,zz.s,mo),vv=z.o.map(i=>v2[i]);let i=0,fg=0;for(;i<3;i++){X.pos=i;if(M.risco(vv[i],z.m[i],X,mo,z.s===i?M.carga(X,z.m[i]):0)){fg=1;break}const e=z.m[i],r=M.golpeia(vv[i],e,mo,X,mo.dano+gs[i],z.s===i?M.gasta(X,e):0);if(r.dano&&e<4)M.mostra(X,e,'atk');mo.vida-=r.dano;mo.h++;if(mo.vida<=0)break;X.cour-=r.cou;X.vida=Math.max(1,X.vida-r.leva)}M.guarda(X,mo.vida>0?z.m.slice(0,i):z.m,vv);M.rega?.(X);if(mo.vida<=0||fg||!M.segue(X,mo,n))break}const g=M.premio(mo);M.recebe(X,g,mo.el0??mo.el,'atk');{const gg=M.entrega(mo),Y=P[1-q][0];if(gg)M.recebe(Y,gg,mo.el0,'atk')}ES[X===A?0:1][mo.nivel-1]++;X.mon=null}}
  for(const q of[0,1])if(M.podeCam(P[q][0]))M.camSo(P[q][0],P[1-q][0],P[q][1]);
  if(rod>1)for(const X of[A,B])X.ouro+=X.renda;
  if(M.temMonstro(rod+1)){pr=[M.solta(A,rod+1,nb),M.solta(B,rod+1,na)];A.mon=pr[0];B.mon=pr[1]}
  if(k.length<4)k=[...M.baralho(),...k];const cs=[k.pop(),k.pop()],px=Math.min(k.at(-1).v,k.at(-2).v),c=[M.compras(A,B,cs,rod,na,px),M.compras(B,A,cs,rod,nb,px)];
  for(const q of[0,1])for(const m of c[q])M.compra(P[q][0],cs[m.i],m.op,m.onde);
  for(const q of[0,1]){const[X,n]=P[q],O=P[1-q][0];M.lojaSo(X,n);M.desmontaSo(X,O);if(!M.montaSo(X,O))M.sobe(X);M.escudaSo(X,O,n);M.ativaSo(X,O,n);M.usaSo(X,O,n);M.transSo(X,O,n)}}
  const bo=A.bon=B.bon=M.bonus(rod),v0=Array.from({length:fin?1:3},()=>d()),v=M.dz(A,v0).map(x=>x+bo),w=M.dz(B,v0).map(x=>x+bo),f=A.atk.indexOf(Math.max(...A.atk));
  let x=jeito==='forte'?v.map(()=>Math.random()<.7?f:rn(4)):M.pensa(v,A,M.visto(B),na,B.hv),y=M.pensa(w,B,M.visto(A),nb,A.hv);A.ve=B.ve=false;
  M.bebeSo(A);M.bebeSo(B);let za={m:x,s:-1},zb={m:y,s:-1};if(!fin){za=M.especial(A,B,v,x,null,rod,na);zb=M.especial(B,A,w,y,null,rod,nb)}let va=v,vb=w;if(!fin){za=M.ordSo(A,v,za.m,za.s);va=za.o.map(i=>v[i]);zb=M.ordSo(B,w,zb.m,zb.s);vb=zb.o.map(i=>w[i])}A.hv.push(...za.m.filter(e=>e<4));B.hv.push(...zb.m.filter(e=>e<4));
  for(let i=0;i<v.length&&A.vida&&B.vida;i++){const ca=za.s===i?M.gasta(A,za.m[i]):0,cb=zb.s===i?M.gasta(B,zb.m[i]):0;M.aplica(va[i],za.m[i],zb.m[i],A,B,ca,cb,vb[i])}M.guarda(A,za.m,va);M.guarda(B,zb.m,vb);if(A.vida&&B.vida){M.fimRodada(A);M.fimRodada(B)}
  if(!A.vida&&!B.vida){M.desempate(A,B);fin=true;continue}if(!A.vida||!B.vida)return[A.vida?1:0,rod]}}
const ES=[[0,0,0],[0,0,0]];module.exports=(N,a,na,b,nb,j)=>{let w=0,R=0;for(let i=0;i<N;i++){const r=luta(a,na,b,nb,j);w+=r[0];R+=r[1]}return[100*w/N,R/N]};
const ni=M.nivel;M.nivel=function(X,...r){const f=X.ia?.fx;return f==null?ni.call(this,X,...r):f===3?(Math.random()*3|0):f};if(process.env.T3)JSON.parse(process.env.T3).forEach((t,i)=>M.BICHOS[i].t=t);
const N=+process.argv[2],n=+(process.argv[3]||1),o=[],B=n>.9?M.IAD:M.IA0;for(const k of[0,1,2,null]){ES[0]=[0,0,0];o.push(module.exports(N,{...B,fx:k},n,{...B,fx:3},n)[0].toFixed(1))}console.log(process.env.T3||'',n,o.join(' / '),'escolhas da cabeça',ES[0].map(x=>(100*x/ES[0].reduce((a,b)=>a+b)|0)).join(' '),(process.uptime()|0)+'s')
