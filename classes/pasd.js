// passivas e ultimates em teste. C.p passivas, C.u ultimates
const C=Object.assign({p:1,u:1,eco:.35,choq:5,lanca:.67,dre:70,dev:.18,dr:1.35,ds:.1,cs:.45,an:1.25,pg:1.2,gr:1,dg:1,alm:60,mat:85,sen:.4,met:22,rai:28,aur:3,sha:25,sg:1,tg:1,CF:[5,8,12,18],CD:[7,11,16,24]},{v0:300},JSON.parse(process.env.C||'{}')),rr=Math.round;
const V0=X=>X.v00??=(X.cam==='xama'?X.max/M.XAV:X.max),G=X=>X.jo?Math.max(1,V0(X)/C.v0):1,g=(X,n)=>rr(n*G(X)),T0=(X,n)=>n*(C.tg?G(X):1);
const SS=globalThis.SS={};const reg=(X,k,n=1)=>{const s=SS[X.cam]??={n:0,pa:0,paR:0,ul:0,ulR:0,ud:0,sh:0,qb:0,ex:0,pd:0};s[k]+=n};
const o={};for(const k of['aplica','rega','bebeSo','golpe','defCl','forcaCl','podeCair','viraAn','tira','choque1','contaB','sacrifica','fimRodada'])o[k]=M[k];
// dano direto: passa pela luz e pela Couraça
const fere=(X,O,d,puro)=>{d=rr(d);if(d<=0||!O.vida)return 0;if(!puro){const l=M.gastaL(O,d);d-=l;const c=Math.min(O.cour||0,d);O.cour-=c;d-=c}const v=O.vida;M.tira(O,d);return v-O.vida};
M.tira=function(X,d){if(C.p&&X.pa&&X.cam==='necromante'&&!X.tro&&!X.epA&&!X.fin&&X.vida>0&&d>=X.vida&&M.temEp(X)&&X.epv>0){X.tro=1;X.vida=Math.min(X.max,X.epv);X.epm=1;X.epc=0;reg(X,'pd');return false}return o.tira.call(M,X,d)};
M.rega=function(X){if(X.cc>0)return 0;const v=X.vida;let q=o.rega.call(M,X);if(X.bra&&q>0){const m=q>>1;X.vida-=m;q-=m}X.hc=(X.hc||0)+Math.max(0,q);if(X.pa&&X.cam==='druida'&&X.vida>0&&!X.bra){const s=M.pcl(X,M.DRUC)-q;if(s>0){const a=Math.max(0,Math.min(s,g(X,60)-(X.cour||0)));X.cour=(X.cour||0)+a;reg(X,'pd',a)}}return q};
M.golpe=function(v,e,A,B){if(B.cam==='guardiao'&&B.pa&&B.mem===e)B.gd=1;const z=o.golpe.call(M,v,e,A,B);B.gd=0;return z};
M.defCl=function(X){const v=o.defCl.call(M,X);return X.gd?v*2:v+(X.cca||0)};M.forcaCl=function(X){return o.forcaCl.call(M,X)+(X.cfo||0)};
M.podeCair=function(X){return X.cam==='xama'&&(!X.pel||!!X.pf)&&!X.fin};M.viraAn=function(X){X.pf=0;X.vir=1;return o.viraAn.call(M,X)};
M.choque1=function(v,a,b,A,B,ca=0,cb=0,vb=v){const r=o.choque1.call(M,v,a,b,A,B,ca,cb,vb);if(r.g==='eu'&&A.ceg||r.g==='ele'&&B.ceg)return{eu:M.meio(vb,cb,b,B,A),ele:M.meio(v,ca,a,A,B),g:null};return r};
M.contaB=function(X){X.nbt=(X.nbt||0)+1;return o.contaB.call(M,X)};
M.sacrifica=function(X){const c=o.sacrifica.call(M,X);if(c){X.sg0=c;X.sgt=(X.sgt||0)+c}return c};
const sobe=X=>{for(const p of X.cal||[])p.l=Math.min(3,p.l+1)},toma=(X,p)=>{X.cal.splice(X.cal.indexOf(p),1);if(p.k==='fo')X.cfo=(X.cfo||0)+rr(C.CF[p.l]*(1+(G(X)-1)*C.pg));else X.cca=(X.cca||0)+rr(C.CD[p.l]*(1+(G(X)-1)*C.pg));X.nbt=(X.nbt||0)+1;if(p.l===3)reg(X,'ex')};
M.bebeSo=function(X,O){const v=X.vida;if(X.cam==='alquimista'&&X.pa&&C.p){X.cal??=[];sobe(X);for(const p of[...X.cal])if(p.k==='ca'?p.l>2||X.vida<X.max*.4||O?.cargas.length>1:p.l>2||O&&O.vida<X.max*.25)toma(X,p);const cap=X.jo?.nj>=30?3:2;for(const k of['fo','ca'])if(X.cal.length<cap&&X.elx[k]>0&&!X.cal.some(p=>p.k===k)){X.elx[k]--;X.cal.push({k,l:0})}}
 if(X.cc>0){if(X.cam==='alquimista')M.bebeElxSo(X,O);return 0}const q=o.bebeSo.call(M,X,O);if(X.bra&&q>1)X.vida-=q>>1;return q};
const ult=(X,O,i)=>{if(!C.u||X.ul||X.fin||!O.vida||(X.jo?.nj||0)<19)return 0;let ok=0,kill=d=>d>=O.vida;switch(X.cam){
case'feiticeiro':ok=(X.sgt||0)>=T0(X,120);if(ok)X.ud=fere(X,O,X.sgt*C.lanca);break;
case'druida':ok=(X.hc||0)>=T0(X,150)&&X.vida<X.max*.75;if(ok){O.pre=1;const d=fere(X,O,g(X,C.dre));if(!(X.cc>0))X.vida=Math.min(X.max,X.vida+d);X.ud=d}break;
case'guardiao':{const d=(X.seg||0)*C.dev;ok=(X.seg||0)>=T0(X,150)&&(kill(d)||X.vida<X.max*.45||E.rod>=9);if(ok)X.ud=fere(X,O,d)}break;
case'arcanista':ok=(X.vit||0)>=4;if(ok)X.con=1;break;
case'xama':ok=(X.qe?.size||0)>=4&&(kill(g(X,C.mat))||E.rod>=4);if(ok)X.ud=fere(X,O,g(X,C.mat));break;
case'alquimista':ok=(X.nbt||0)>=6&&X.cal?.length>1;if(ok){for(const p of[...X.cal]){p.l=3;toma(X,p)}}break;
case'necromante':ok=(X.epg||0)>=T0(X,100);if(ok){X.ud=fere(X,O,g(X,C.alm)+M.forcaEp(X));O.cc=3}break;
case'cronomante':ok=E.rod>=6;if(ok)O.par=1;break;
case'bruxo':ok=(X.mkt||0)>=8;if(ok)O.sen=3,O.senG=1;break;
case'piromante':ok=(X.mtt||0)>=2;if(ok)X.ceu=1;break;
case'clerigo':ok=(X.lzt||0)>=T0(X,120)&&(X.luz||0)>=20;if(ok){X.ud=fere(X,O,X.luz*C.aur);X.luz=0;X.veneno=0;X.mrc=0;X.queima=0;X.met=0}break;
case'tempestario':ok=(X.tmt||0)>=2;if(ok)X.olh=1;break}
if(ok){X.ul=1;reg(X,'ul');reg(X,'ulR',E.rod);if(X.ud)reg(X,'ud',X.ud)}return ok};
const E=globalThis.EHK={rod:0};
globalThis.HK={ini(A,B,v0,va,vb,za,zb,rod,fin){E.rod=rod;if(fin)return;A.O=null;
 if(C.p&&v0.length===3&&new Set(v0.map(x=>x%2)).size===1)for(const X of[A,B])if(!X.pa){X.pa=1;reg(X,'pa');reg(X,'paR',rod)}
 for(const[X,O]of[[A,B],[B,A]]){X.vt=0;if(X.ecd&&X.pa&&X.cam==='cronomante'){reg(X,'pd',fere(X,O,X.ecd*C.eco))}X.ecd=0}
 if(!A.vida||!B.vida)return;ult(A,B);ult(B,A);
 if(A.con){A.con=0;va.fill(6)}if(B.con){B.con=0;vb.fill(6)}},
fim(A,B){for(const X of[A,B]){X.cfo=X.cca=0;X.par=0;X.olh=0;X.ceu=0}},dep(A,B){for(const X of[A,B]){if(X.cc>0)X.cc--;if(X.sen>0)X.sen--;X.bra=X.brn;X.brn=0}}};
let I=0;M.aplica=function(v,a,b,A,B,ca=0,cb=0,vb=v){const P=[[A,B,'ele',a],[B,A,'eu',b]],i=A.pos==null?0:A.pos+1,rl=[a,b];
 if(A.par||A.pre){a=4;ca=0;if(A.pre)A.pre=0}if(B.par||B.pre){b=4;cb=0;if(B.pre)B.pre=0}
 for(const[X,O,k,e]of P){X.ui=[a,b][X===A?0:1];if(X.cam==='arcanista'&&X.pa&&i===2&&X.vt===2&&X.ui<4){const s=X.cargas;X.cargas=[4];const c=M.carga(X,X.ui);X.cargas=s;if(X===A)ca+=c;else cb+=c;reg(X,'pd',c)}
  if(X.cam==='xama'&&X.ui<4){(X.qe??=new Set()).add(X.ui);if(X.pa&&!X.pel){X.pel=1;X.pf=1;X.vir=0;X.esp=X.ue??X.ui}X.ue=X.ui}}
 const l0=[A.luz||0,B.luz||0],r0=[A.rai||0,B.rai||0],m0=[A.mrc||0,B.mrc||0],cg=[A.ceg,B.ceg];
 // defesa da classe usada, para a ultimate do Guardião
 for(const[X,O,k]of P)if(X.cam==='guardiao'){const e=O.ui;if(e<4)X.seg=(X.seg||0)+M.defCl(X)*(X.pa&&X.mem===e?2:1)}
 if(A.olh&&i===0){A.vsv=1}if(B.olh&&i===0){B.vsv=1}
 const vA=A.vida,vB=B.vida;const r=o.aplica.call(M,v,a,b,A,B,ca,cb,vb);
 for(const[X,O,k]of P){const q=k==='ele'?'eu':'ele',x=X===A?0:1,y=1-x,bat=r[k]||0,tom=r[q]||0;
  if(X.vsv){X.vsv=0;if(X.vida>0&&tom)X.vida=Math.min(X.max,X.vida+tom)}
  if(X.pf){X.pf=0;if(!X.vir)X.pel=0}else if(X.vir&&X.pel){X.vir=0;X.esp=M.escolheAn(X,O)}
  if(X.ceg&&X.ui<4)X.ceg=0;
  if(r.g===q){X.vit=(X.vit||0)+1;X.vt++;if(X.cc>0&&X.vida>0){const h=(r.roubo||0)+(r.cura||0);if(h)X.vida=Math.max(1,X.vida-h)}if(X.sg0&&X.pa&&X.vida>0&&!(X.cc>0)){const h=rr(X.sg0/3);X.vida=Math.min(X.max,X.vida+h);reg(X,'pd',h)}}X.sg0=0;
  if(tom>0&&O.ui<4)X.mem=O.ui;if(bat>0)X.ecd=bat;
  if(X.cam==='clerigo'){const u=Math.max(0,l0[x]-(X.luz||0));X.lzt=(X.lzt||0)+u;if(X.pa&&l0[x]>0&&!X.luz){O.ceg=1;reg(X,'pd')}}
  if(r['nec_'+k])X.epg=(X.epg||0)+r['nec_'+k];if(r['tem_'+k])X.tmt=(X.tmt||0)+1;
  if(r['mrc_'+k])X.mkt=(X.mkt||0)+1;if(r['mal_'+k]){X.mkt=(X.mkt||0)+1;if(X.pa&&O.vida){O.mrc=1;reg(X,'pd')}}
  if(r['met_'+k]){X.mtt=(X.mtt||0)+1;if(X.pa){O.brn=1;reg(X,'pd')}}
  if(!X.vida)continue;
  if(X.cam==='tempestario'&&X.pa&&r0[x]&&tom>0)reg(X,'pd',fere(X,O,g(X,C.choq)*r0[x],1));
  if(X.olh)reg(X,'ud',fere(X,O,g(X,C.rai),1));if(X.ceu)reg(X,'ud',fere(X,O,g(X,C.met),1));
  if(O.sen>0&&tom>0)reg(X,'ud',fere(X,O,tom*C.sen,1));
  if(X.cal?.length&&tom-bat>=(C.sg?g(X,C.sha):C.sha)){const p=X.cal.reduce((m,p)=>p.l>m.l?p:m);reg(X,'sh');if(--p.l<0){X.cal.splice(X.cal.indexOf(p),1);reg(X,'qb')}}}
 return r};

// poderes fixos que passam a crescer com o level: marcas e espectro; cura do druida
if(C.gr){const t=M.tirM,f=M.forcaEp,c=M.comecaEp,h=M.feriEp;M.tirM=function(X,n){return rr(t.call(M,X,n)*G(X))};M.forcaEp=function(X){return rr(f.call(M,X)*G(X))};M.comecaEp=function(X,r){if(X.jo&&X.cam==='necromante'&&!X.epI){X.epI=1;X.epv=g(X,100)}return c.call(M,X,r)};M.feriEp=function(X,d){const z=h.call(M,X,d);if(z===2)X.epv=g(X,100);return z}}
if(C.dg){const p=M.pcl;M.pcl=function(X,l){const v=p.call(M,X,l);return !X.jo?v:l===M.DRUC?rr(v*C.dr*(1+(G(X)-1)*C.ds)):l===M.CLC?rr(v*(1+(G(X)-1)*C.cs)):v};const k=M.curaL;M.curaL=function(X){const q=M.CLX;if(X.jo)M.CLX=rr(q*(1+(G(X)-1)*C.cs));const z=k.call(M,X);M.CLX=q;return z};const a=M.vidaAn;M.vidaAn=function(X){return rr(a.call(M,X)*C.an)}}
// o computador aprende a apostar no sacrifício quando a passiva está ativa
{const q=M.sacSo;M.sacSo=function(X,O,v,m,n,R){const k=q.call(M,X,O,v,m,n,R);if(k>=0||X.cam!=='feiticeiro'||!X.pa||!M.podeSac(X)||X.vida<X.max*.45||Math.random()>.45)return k;let b=-1;v.forEach((w,i)=>{if(m[i]<4&&(b<0||w>v[b]))b=i});return b}}

// calibragem: um multiplicador por classe no poder principal dela, em três pontos do jogo (level 14, 23 e 30)
const KK=JSON.parse(process.env.KK||'{}'),KN=[325,500,605],km=X=>{const k=KK[X.cam];if(!k||!X.jo)return 1;const n=V0(X);if(n<=KN[0])return k[0];if(n>=KN[2])return k[2];return n<KN[1]?k[0]+(k[1]-k[0])*(n-KN[0])/(KN[1]-KN[0]):k[1]+(k[2]-k[1])*(n-KN[1])/(KN[2]-KN[1])};
{const pcl=M.pcl,vid=M.vidaAn,ep=M.forcaEp,ce=M.comecaEp,fe=M.feriEp,ti=M.tirM,mt=M.forcaMt,ra=M.forcaRa,fc=M.forcaCl,dc=M.defCl;
M.pcl=function(X,l){const v=pcl.call(M,X,l);return X.cam==='alquimista'||X.cam==='cronomante'?v:rr(v*km(X))};M.vidaAn=function(X){return rr(vid.call(M,X)*km(X))};M.forcaEp=function(X){return rr(ep.call(M,X)*km(X))};
M.comecaEp=function(X,r){const q=X.epI,z=ce.call(M,X,r);if(X.epI&&!q)X.epv=rr(X.epv*km(X));return z};M.feriEp=function(X,d){const z=fe.call(M,X,d);if(z===2)X.epv=rr(X.epv*km(X));return z};
M.tirM=function(X,n){return rr(ti.call(M,X,n)*km(X))};M.forcaMt=function(X,n){return rr(mt.call(M,X,n)*km(X))};M.forcaRa=function(X){return rr(ra.call(M,X)*km(X))};
M.forcaCl=function(X){const v=fc.call(M,X);return X.cam==='alquimista'||X.cam==='cronomante'?rr(v*km(X)):v};M.defCl=function(X){const v=dc.call(M,X);return X.cam==='alquimista'&&v>0?rr(v*km(X)):v}}
