const Q=process.env.Q==null?NaN:+process.env.Q,ME=process.env.ME;if(process.env.CF)M.MPO=JSON.parse(process.env.CF);if(process.env.DVN)M.DV=+process.env.DVN;
const som=a=>a.reduce((x,y)=>x+y,0),on=(X,o)=>{if(!X.tr||isNaN(Q))return o;const d=som(X.def),a=som(X.atk);return Q&&d/(a+d+1)<Q?'def':'atk'};
if(ME!=null){const m0=M.manto;M.manto=function(X){return X.tr&&som(X.def)?+ME:m0.call(this,X)}}
const c0=M.compra;M.compra=function(X,c,op,onde){return c0.call(this,X,c,op,c.ops?on(X,onde):onde)};
const r0=M.recebe;M.recebe=function(X,g,el,onde){const q=on(X,onde),r=r0.call(this,X,g,el,q);if(q==='def')this.vigia(X);return r};
let at=0,nn=0;const mm=M.marca;M.marca=function(X){const w=mm.call(this,X);if(w&&X.tr)at++;return w};
process.on('exit',()=>{let l=[0,0,0,0,0],k=0,d=0;for(const X of L)if(X.tr){l[M.nivM(X)]++;k++;d+=som(X.def)/(som(X.def)+som(X.atk)||1)}require('fs').appendFileSync('mv_out.txt',(process.env.NM||'')+' desperta/partida '+(at/k).toFixed(1)+' nível '+l.map(x=>(100*x/k|0)).join('/')+' parte no manto '+(100*d/k|0)+'%\n')});
