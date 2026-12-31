const Q=+process.env.Q,ME=process.env.ME,[DVN,FF,FA,FT,FR]=JSON.parse(process.env.CF);
const LIM=[4,10,18,30],soma=a=>a.reduce((x,y)=>x+y,0),nivM=X=>LIM.filter(n=>soma(X.def)>=n).length;
M.ABS=0;M.FRAQ=0;M.DM=0;M.MCG=0;M.DV=DVN;
const on=(X,e,o)=>{if(!X.tr)return o;const d=soma(X.def),a=soma(X.atk);return Q&&d/(a+d+1)<Q?'def':'atk'};
const man=X=>X.tr&&ME?+ME:M.manto(X);
const c0=M.compra;M.compra=function(X,c,op,onde){return c0.call(this,X,c,op,c.ops?on(X,0,onde):onde)};
const r0=M.recebe;M.recebe=function(X,g,el,onde){const q=on(X,el,onde),r=r0.call(this,X,g,el,q);if(q==='def')this.vigia(X);return r};
const ch=M.choque;M.choque=function(v,a,b,A,B,...r){const q=ch.call(this,v,a,b,A,B,...r);if(A.zdu>0&&q.eu)q.eu=Math.ceil(q.eu*(1-A.zdf));if(B.zdu>0&&q.ele)q.ele=Math.ceil(q.ele*(1-B.zdf));return q};
const N={n:0,at:0,h:0,l:0,z:0,pf:0};
const ap0=M.aplica;M.aplica=function(v,a,b,A,B,...r){const q=ap0.call(this,v,a,b,A,B,...r);
 for(const[X,O,d,dd]of[[A,B,q.eu,q.ele],[B,A,q.ele,q.eu]]){if(d>0&&X.zdu>0)X.zdu--;
  if(X.zdup&&dd>0&&O.vida>0){this.tira(O,Math.round(dd*X.zdup));X.zdup=0}}
 for(const[X,O,d]of[[A,B,q.eu],[B,A,q.ele]]){if(X.tr){N.l++;if(!(d>0))N.z++;else if(O.arma==='perfurante')N.pf++;else if(!nivM(X))N.n++;else N.h++}if(!(d>0)||!X.vida)continue;const n=nivM(X),m=man(X);if(!n||m<0)continue;X.zmc=(X.zmc||0)+1;if(X.zmc<3)continue;X.zmc=0;if(X.tr)N.at++;
  if(m===1&&O.vida>0)this.tira(O,FF[n-1]);if(m===0)X.vida=Math.min(X.max,X.vida+FA[n-1]);if(m===3){X.zdu=3;X.zdf=FT[n-1]}if(m===2)X.zdup=FR[n-1]}
 return q};
process.on('exit',()=>{let l=[0,0,0,0,0],k=0;for(const X of L)if(X.tr){l[nivM(X)]++;k++}require('fs').appendFileSync('mv_out.txt',(process.env.NM||'')+' ativa/partida '+(N.at/k).toFixed(1)+' lances '+[N.l,N.z,N.pf,N.n,N.h].map(x=>(x/k).toFixed(1)).join('/')+' nível final '+l.map(x=>(100*x/k|0)).join('/')+'\n')});

const PP=JSON.parse(process.env.PP||'[0.3,0.4,0.5,0.6]');const ap1=M.aplica;M.aplica=function(v,a,b,A,B,...r){const q=ap1.call(this,v,a,b,A,B,...r);
 for(const[X,O,k]of[[A,B,'eu'],[B,A,'ele']]){if(O.arma!=='perfurante'||!X.vida)continue;const f=PP[Math.max(0,Math.min(3,O.nl-1))],c=Math.round((q['cou_'+k]||0)*f),p=Math.round((q['p'+k]||0)*f),w=Math.round((q.volta?.[k==='eu'?'ele':'eu']||0)*f);if(c)X.cour+=c;if(w&&O.vida)O.vida=Math.min(O.max,O.vida+w);const t=c+p+w;if(t)this.tira(X,t)}return q};
process.on('exit',()=>{let s=0,p=0;for(const X of L){if(X.arma)s++;if(X.arma==='perfurante')p++}require('fs').appendFileSync('mv_out.txt','   Perfurante no fim '+(100*p/s|0)+'%\n')});
