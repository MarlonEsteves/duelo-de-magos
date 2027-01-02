// Arcanista novo: fórmulas pela ordem dos dados, cinco marcas, explosão uma rodada depois, cristais nas fórmulas, cajado do Enigma
const AP=Object.assign({g:0,sc:.5,pr:25,de:1,se:1,di:1,ba:1,es:1,kc:.012,ex:90,ke:1,kt:{druida:.3,xama:1,pir:.25,tem:.5,esp:1},en:[.01,.02,.03,.04],enx:[1.05,1.1,1.15,1.2]},JSON.parse(process.env.AP||'{}'));
const rr=Math.round,AS=globalThis.AS={};const re=(k,n=1)=>{AS[k]=(AS[k]||0)+n};
const forma=t=>{const[a,b,c]=t,s=new Set;if(a===b&&b===c)return null;if(a<=b&&b<=c)s.add('S');if(a>=b&&b>=c)s.add('D');if(b>a&&b>c)s.add('P');if(b<a&&b<c)s.add('V');if(a===c)s.add('E');return s};
const ARC=X=>X.cam==='arcanista',grE=X=>X.arma==='enigma'?Math.min(3,M.classeR(X.nl)):-1;
const tot=X=>X.atk.reduce((a,b)=>a+b,0);
// força do cristal na fórmula: quem sabe jogar junta no elemento certo; quem não sabe espalha
const cr=X=>1+AP.kc*tot(X)*(X.hab==='bom'?1:X.hab==='medio'?.6:.25);
delete M.AFEL.arcanista;
const o={};for(const k of['forca','defCl','temEp','rega','bebeSo','ordSo','golpe','forcaCl','raio','carga','bicho'])o[k]=M[k];
M.ARC=[0,0,0,0];
M.forca=function(X,e){return ARC(X)&&X.jo?this.bcaj(X)+this.eqF(X,e)+rr(AP.g*Math.pow(this.cresc(X),.9)):o.forca.call(this,X,e)};
M.defCl=function(X){const v=o.defCl.call(this,X);return X.rup&&X.cam==='guardiao'?-rr(v*AP.sc):v};
M.forcaCl=function(X){const v=o.forcaCl.call(this,X);return X.dis&&X.cam==='cronomante'?0:v};
M.temEp=function(X){return !X.ban&&o.temEp.call(this,X)};
M.bicho=function(X,...z){return X.ban?false:o.bicho.call(this,X,...z)};
M.golpe=function(v,e,A,B){const d=o.golpe.call(this,v,e,A,B),g=grE(B);return g>=0&&B.fm?.size?Math.max(1,rr(d*(1-AP.en[g]*B.fm.size))):d};
const vira=(X,f)=>{const v=X.vida,r=f();if(X.sec>0){const g=X.vida-v;if(g>0){const d=rr(g*AP.se*(X.cam==='druida'?AP.kt.druida:1)*X.secf);X.vida=Math.max(1,v-d);re('seca',g+d)}}return r};
M.rega=function(X){return vira(X,()=>o.rega.call(this,X))};M.bebeSo=function(X,O){if(X.sec>0&&X.cam!=='alquimista')return;return vira(X,()=>o.bebeSo.call(this,X,O))};
// quanto cada fórmula vale agora contra este oponente
const vale=(k,X,O)=>{switch(k){case'S':return((O.cour||0)+(O.luz||0))*(1+AP.sc)+((O.primo||0)+(O.refl||0))*AP.pr+(O.cam==='guardiao'?4*o.defCl.call(M,O)*(1+AP.sc):0);
case'D':return(O.cam==='druida'?2*(1+AP.se)*M.pcl(O,M.DRUC):0)+(O.vida<O.max*.6?14*(1+AP.se):0)+(O.cam==='alquimista'?20:0);
case'P':return(X.mrc?M.tirM(O,X.mrc)*2:0)+(O.rai?M.forcaRa(O)*O.rai/3*2:0)+(X.met?M.forcaMt(O,X.mef||0)*(X.met<2?2:1.2):0)+O.cargas.length*25+(O.cam==='cronomante'?3*o.forcaCl.call(M,O):0);
case'V':return O.cam==='necromante'&&!O.epm?M.forcaEp(O)*(1+AP.ba)+15:O.cam==='xama'&&!O.fin?60:0;default:return 55*(O.cam==='feiticeiro'?1.3:1)}};
const nota=(F,X,O)=>{let n=0;for(const k of F)n+=vale(k,X,O);const fm=X.fm||new Set,rep=[...F].some(k=>fm.has(k)),nv=[...F].filter(k=>!fm.has(k)).length,pe=AP.ex*M.cresc(X)*.25;return n+(X.arm?0:rep?-pe*fm.size+pe*F.size:pe*nv)};
const PM=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
M.ordSo=function(X,vals,m,s,mo,rnd=Math.random){if(!ARC(X)||mo||vals.length!==3)return o.ordSo.call(this,X,vals,m,s,mo,rnd);const O=X.adv;let b=PM[Math.random()*6|0];if(X.hab==='bom'||X.hab==='medio'&&Math.random()<.5){let z=-1e9;for(const p of PM){const v=p.map(i=>vals[i]),F=forma(v)||new Set(['E']),n=nota(F,X,O)+v[2]*.5;if(n>z){z=n;b=p}}}return{o:b,m:b.map(i=>m[i]),s:s<0?-1:b.indexOf(s)}};
const fere=(O,d,k)=>{d=rr(d);if(d>0&&O.vida>0){re(k,d);M.tira(O,d)}};
const faz=(X,O,F)=>{const U=M.cresc(X),c=cr(X);for(const k of F){re('n'+k);if(O.vida<=0)break;
 if(k==='S'){const q=(O.cour||0)+(O.luz||0),p=(O.primo?1:0)+(O.refl?1:0);O.cour=O.luz=0;O.primo=O.refl=false;O.rup=1;fere(O,q*AP.sc*c+p*AP.pr*U*c,'rup')}
 if(k==='D'){O.sec=2;O.secf=c}
 if(k==='P'){let d=0;if(O.cam==='bruxo'&&X.mrc){d+=M.tirM(O,X.mrc);X.mrc=0}if(O.cam==='tempestario'&&O.rai){d+=M.forcaRa(O)*O.rai/3*AP.kt.tem;O.rai=0}if(O.cam==='piromante'&&X.met){d+=M.forcaMt(O,X.mef||0)*AP.kt.pir;X.met=0;X.mef=0}if(O.cam==='cronomante'){d+=o.forcaCl.call(M,O)*2;O.dis=1}d+=O.cargas.length*12*U;O.cargas=[];fere(O,d*AP.di*c,'dis')}
 if(k==='V'){if(O.cam==='necromante'&&!O.epm){const d=M.forcaEp(O);O.epc=0;O.ban=1;fere(O,d*AP.ba*c,'ban')}else if(O.cam==='xama'&&!O.fin){O.ban=1;fere(O,20*U*AP.kt.xama*c,'ban')}}
 if(k==='E')X.esp1=c}};
const marca=(X,F)=>{X.fm??=new Set;if(X.arm)return;if([...F].some(k=>X.fm.has(k)))X.fm=new Set(F);else F.forEach(k=>X.fm.add(k));if(X.fm.size===5)X.arm=1};
const ini0=globalThis.HK.ini,dep0=globalThis.HK.dep;
globalThis.HK.ini=function(A,B,v0,va,vb,za,zb,rod,fin){ini0.call(this,A,B,v0,va,vb,za,zb,rod,fin);if(fin)return;
 for(const[X,O,v]of[[A,B,va],[B,A,vb]]){if(!ARC(X)&&grE(X)<0)continue;let boom=0;if(X.arm){boom=1;X.arm=0;X.fm=new Set}
  let F=forma(v);if(!F){const todos=['S','D','P','V','E'];F=new Set([ARC(X)&&X.hab==='bom'?todos.sort((a,b)=>nota(new Set([b]),X,O)-nota(new Set([a]),X,O))[0]:todos[Math.random()*5|0]])}
  if(boom){const g=grE(X);re('ex'+(ARC(X)?'A':'O'));re('exR',rod);const d=(AP.ex*M.cresc(X)+AP.ke*tot(X))*(ARC(X)?1:.5)*(g<0?1:AP.enx[g]);re('expl',d);fere(O,d,'xx')}
  if(ARC(X))faz(X,O,F);marca(X,F)}};
globalThis.HK.dep=function(A,B){dep0.call(this,A,B);for(const X of[A,B]){if(X.sec>0)X.sec--;X.rup=X.ban=X.dis=0;X.esp1=0}};
const ap1=M.aplica;M.aplica=function(v,a,b,A,B,...z){const P=[A,B].map(X=>X.esp1&&X.pos==null?{vida:X.vida,cour:X.cour,luz:X.luz,primo:X.primo,refl:X.refl}:null),r=ap1.call(M,v,a,b,A,B,...z);P.forEach((s,i)=>{if(!s)return;const X=[A,B][i],O=[B,A][i],d=Math.max(0,s.vida-X.vida)+Math.max(0,(s.cour||0)-(X.cour||0))+Math.max(0,(s.luz||0)-(X.luz||0)),c=X.esp1;if(d){Object.assign(X,s);r.vive[i?'ele':'eu']=false;if(O.vida>0)fere(O,d*AP.es*(O.cam==='feiticeiro'?AP.kt.esp:1)*c,'esp')}});return r};

M.FCG.enigma=M.FCG.oculto.map(()=>0);if(!M.CAJADOS.includes('enigma'))M.CAJADOS.push('enigma');for(const k of['extraC'])o[k]=M[k];
