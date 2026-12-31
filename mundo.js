/* ---- jogadores simulados: três magos que jogam sozinhos com o passar do tempo, pelas mesmas regras de quem joga ----
 vivem só neste aparelho. Caçam, passam de fase, vendem, compram, cuidam do reino e invadem. Para tirar, basta deixar SIMS vazio */
const SIMS=[['sim-kael','Kael',0,14,2,[[1,2,1,0],[3,1,1,0]],110,14],['sim-livia','Lívia',1,18,5,[[0,3,1,1],[2,2,2,1],[1,2,1,1]],240,28],['sim-otto','Otto',0,22,9,[[3,4,3,3,1],[0,4,3,2,1],[2,3,2,0],[1,2,2,1]],430,44]],PASM=3e5,// o último número é o teto da defesa: um reino fácil, um médio e um difícil
 TETOS=id=>SIMS.find(x=>x[0]===id)[7];
let MU=null,avM=false;
const ehSim=id=>!!MU?.s[id],umD=l=>l[Math.random()*l.length|0],salvaMu=()=>{try{localStorage.setItem('duelo-mundo',JSON.stringify(MU))}catch(e){}},
 copiaM=v=>v==null?null:JSON.parse(JSON.stringify(v)),
 novoSim=([id,nome,r,f,v,gd,mo])=>{const j=M.jornadaDe(f-LIC,FORTES());j.moedas=mo;j.gd=gd.map(([el,v,a,d,f=0])=>({c:'drag',el,f,v,a,d}));j.primos=2;j.bag.refl=2;j.bag.escudo=2;return{nome,r,f,v,j,cai:0,u:['chegou ao reino',Date.now()]}};
function abreMu(){try{MU=JSON.parse(localStorage.getItem('duelo-mundo'))}catch(e){}if(!MU||!MU.s||!MU.d||!(MU.t>0))MU={t:Date.now(),s:{},d:{},ata:Date.now(),ven:0};const n=Date.now();for(const x of SIMS){const s=MU.s[x[0]];if(s?.j)s.j=M.jornada(s.j);else{const o=MU.s[x[0]]=novoSim(x);for(let i=0;i<3;i++)vendeS(x[0],o,n)}}for(const id in MU.s)if(!SIMS.some(x=>x[0]===id))delete MU.s[id];salvaMu()}
// o que um simulado põe à venda: algo que ele tem de sobra, por um preço perto do normal
function vendeS(id,s,t){const j=s.j,ks=[...M.CAJADOS,...M.VENDA].filter(k=>M.qtdV(j,k)>1&&!j.loja.some(x=>x.k===k));if(!ks.length||j.loja.length>=4)return;const k=umD(ks),q=1+(Math.random()*Math.min(3,M.qtdV(j,k)-1)|0);if(M.anuncia(j,`${id}-${t.toString(36)}${(Math.random()*1296|0).toString(36)}`,k,q,Math.max(1,M.vale1(k)*q*(.75+Math.random()*.5))))s.u=[`pôs à venda ${SOL(k)}`,t]}
// a mesma forma do banco da internet: o que é dos simulados sai daqui, o resto vai para o banco de verdade, se houver
function bdM(real){const aqui=p=>!real||/\/sim-/.test(p),le=(c,i)=>{const s=MU.s[i];return!s||c==='saque'?MU.d[c+'/'+i]:c==='rank'?{nome:s.nome,f:s.f,nv:s.j.nj,r:s.r,v:s.v}:c==='reino'?{nome:s.nome,r:s.r,f:s.f,gd:s.j.gd,m:s.j.moedas}:c==='loja'?{nome:s.nome,l:s.j.loja}:null},
 foto=(id,v)=>{v=copiaM(v);return{id,exists:v!=null,data:()=>v??undefined,metadata:{}}};
 return{doc(p){if(!aqui(p))return real.doc(p);const k=p.indexOf('/'),c=p.slice(0,k),i=p.slice(k+1);return{get:async()=>foto(i,le(c,i)),set:async v=>{MU.d[p]=copiaM(v);salvaMu()},delete:async()=>{delete MU.d[p];salvaMu()},acquire:async()=>({acquired:true})}},
  collection(c){let q=real?.collection(c);const o={orderBy(...a){if(q)q=q.orderBy(...a);return o},limit(n){if(q)q=q.limit(n);return o},async get(){const r=q?(await q.get()).docs:[],ids=new Set([...Object.keys(MU.d).filter(k=>k.startsWith(c+'/')).map(k=>k.slice(c.length+1)),...(c==='venda'||c==='saque'?[]:Object.keys(MU.s))]);return{docs:[...r,...[...ids].map(i=>foto(i,le(c,i)))]}}};return o}}}
// força de uma defesa contra quem invade, só para as invasões entre eles e contra o seu reino
const chanceI=(s,gd)=>Math.max(.05,Math.min(.75,.62+(s.f-14)*.03-gd.reduce((a,g)=>a+.05+M.nvG(g)*.012+g.f*.03,0)));
function passoS(id,s,t){const j=s.j,R=Math.random,p=Math.max(0,Math.min(19,s.f-LIC)),kr=Math.min(4,p>>2),diz=x=>{s.u=[x,t]};
 // recebe o que vendeu
 for(const x of[...j.loja]){const k='venda/'+x.i,d=MU.d[k];if(d?.c){M.vendeu(j,x.i);delete MU.d[k];diz(`vendeu ${SOL(x.k)}`)}}
 // foi invadido: perde as moedas e reergue a defesa depois de um tempo
 const sq=MU.d['saque/'+id];if(sq?.por&&!s.cai){j.moedas=Math.max(0,j.moedas-(Math.floor(+sq.g)||0));s.cai=t+(30+R()*60)*6e4;diz('teve o reino invadido')}else if(s.cai&&t>=s.cai){s.cai=0;delete MU.d['saque/'+id];diz('reergueu a defesa')}
 const r=R(),ganha=n=>{for(let i=0;i<n;i++){j.cr[M.REGC[umD([...Array(kr+1).keys()])]]++;const k=umD(M.CAJADOS);j.ped[k]=(j.ped[k]||0)+1}if(R()<.3)M.poeQ(j,umD(['escudo','refl','primo']),1);j.moedas+=4+(R()*9|0)*n};
 if(r<.002&&s.f<FASES.length){const f=FASES[s.f];if(R()<.6){s.f++;ganha(3);j.nj=Math.max(j.nj,M.NVF[Math.min(19,p+1)]);j.xp=Math.max(j.xp,M.xpJ(j.nj));diz(`venceu ${f.t==='caca'?'a caça de '+nomeF(f):nomeF(f)}`)}else diz(`perdeu para ${f.t==='caca'?'as criaturas de '+nomeF(f):nomeF(f)}`)}
 else if(r<.05){ganha(1);diz(`caçou ${REINO[umD([...Array(kr+1).keys()])].do.replace(/^d/,'n')}`)}
 else if(r<.056){s.v++;diz('venceu um duelo no PVP')}
 else if(r<(j.loja.length<2?.2:.09))vendeS(id,s,t);
 else if(r<.24)for(const o in MU.s){const x=o!==id&&!MU.d['saque/'+id]&&MU.s[o].j.loja.find(x=>x.p<=j.moedas*.6&&x.p<=M.vale1(x.k)*x.q*1.1&&!MU.d['venda/'+x.i]);if(x&&R()<.3){j.moedas-=x.p;M.poeQ(j,x.k,x.q);M.vendeu(MU.s[o].j,x.i);diz(`comprou ${SOL(x.k)} de ${MU.s[o].nome}`);break}}
 else if(r<.246){const n=j.gd.length,tot=j.gd.reduce((a,g)=>a+M.nvG(g),0);if(tot>=TETOS(id))return;if(n<4&&tot>n*5&&j.moedas>=M.CUSG[n]+60&&M.chamaG(j,{c:R()<.6?'drag':'fera',el:umD([0,1,2,3])}))diz('chamou uma criatura para a defesa');else{const i=R()*n|0;if(n&&M.evoluiG(j,i))diz('evoluiu uma criatura do reino');else for(const k of['v','a','d'].sort(()=>R()-.5))if(n&&j.cr[k]>2&&M.cristalG(j,i,k)){diz('fortaleceu a defesa do reino');break}}}
 else if(r<.247&&s.f>ultima(1)&&!s.cai){const o=umD(Object.keys(MU.s).filter(o=>o!==id&&MU.s[o].j.gd.length&&!MU.d['saque/'+o]));if(o){const O=MU.s[o];if(R()<chanceI(s,O.j.gd)){const g=M.saque(O.j.moedas);j.moedas+=g;MU.d['saque/'+o]={por:id,nome:s.nome,g,t};diz(`invadiu o reino de ${O.nome}`)}else diz(`tentou invadir o reino de ${O.nome} e perdeu`)}}
 if(j.ja.length>60)j.ja=j.ja.slice(-60)}
// quanto antes o preço convida, mais rápido alguém compra. Muito acima do normal, ninguém quer
const querM=x=>{const r=x.p/(x.q*M.vale1(x.k));return r<=.9?.35:r<=1.1?.2:r<=1.4?.07:r<=1.8?.02:0};
async function avancaM(){if(!MU||avM||!SIMS.length)return;avM=true;try{const ag=Date.now();if(MU.t>ag)MU.t=ag;const n=Math.floor((ag-MU.t)/PASM),u=Math.min(288,n),com=new Map(),eu=CONTA&&H.nome&&H.j;let at=null;
 for(let k=u-1;k>=0;k--){const t=ag-k*PASM;for(const id in MU.s)passoS(id,MU.s[id],t);
  if(eu){for(const x of H.j.loja)if(!com.has(x.i)&&Math.random()<querM(x))com.set(x.i,x);
   if(!at&&abreR()&&H.j.gd.length&&!H.j.inv&&t-MU.ata>20*36e5&&Math.random()<.006){const id=umD(Object.keys(MU.s).filter(i=>MU.s[i].f>ultima(1)&&!MU.s[i].cai));if(id){MU.ata=t;if(Math.random()<chanceI(MU.s[id],H.j.gd))at={id,t};else MU.s[id].u=['tentou invadir o seu reino e perdeu',t]}}}}
 MU.t+=n*PASM;
 // a primeira venda sai logo, para dar para ver como funciona
 if(eu&&!MU.ven&&!com.size){const x=H.j.loja.find(x=>querM(x)>=.2);if(x)com.set(x.i,x)}
 for(const x of com.values()){const id=umD(Object.keys(MU.s).filter(i=>MU.s[i].j.moedas>=x.p));if(!id)continue;const s=MU.s[id],ref=CONTA.db.doc('venda/'+x.i),d=await pega1(ref);if(!d||d.c)continue;await ref.set({v:CONTA.id,c:id,nome:s.nome,p:x.p,t:Date.now()});s.j.moedas-=x.p;M.poeQ(s.j,x.k,x.q);s.u=[`comprou ${SOL(x.k)} de você`,ag];MU.ven++}
 if(at){const s=MU.s[at.id],ref=CONTA.db.doc('saque/'+CONTA.id),d=await pega1(ref);if(d&&!d.por){const g=M.saque(H.j.moedas);await ref.set({por:at.id,nome:s.nome,g,t:at.t});s.j.moedas+=g;s.u=['invadiu o seu reino',at.t]}}
 }catch(e){}salvaMu();avM=false}
const haM=t=>{const m=Math.max(0,Math.round((Date.now()-t)/6e4));return m<2?'agora há pouco':m<60?`há ${m} minutos`:m<120?'há 1 hora':m<2880?`há ${Math.floor(m/60)} horas`:`há ${Math.floor(m/1440)} dias`};
// sem conta na internet: o ranking, a loja e o reino funcionam só neste aparelho, com os simulados
function contaLocal(){if(CONTA||!MU)return;const id=MU.eu||(MU.eu='aqui-'+Math.random().toString(36).slice(2,10));CONTA={id,db:bdM(null)};
 naConta=async()=>{if(!H.nome)return;try{await CONTA.db.doc('rank/'+id).set({nome:H.nome,f:H.f,nv:pegaJ().nj,r:raca==='maga'?1:0,v:vit(H.v)});await poeReino()}catch(e){}};if(H.f>=LIC){pegaJ();recolhe()}naConta();if(app.querySelector('.rank'))ranking()}
setInterval(()=>{if(document.hidden||!app.querySelector('.mapa'))return;H.j&&CONTA?recolhe():avancaM()},45e3);
