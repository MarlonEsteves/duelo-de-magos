// protótipo: Alquimista com poções só dele. POL = poção usada sempre, ou 'mix'
const POL=process.env.POL||'mix',CF=JSON.parse(process.env.CF||'{}'),PX=Object.assign({fo:12,ca:12,es:.5,bA:25,bL:10,bR:3,pc:15,pb:30,vida:.35},CF),TT={n:0,b:0,rod:0};
const eA=X=>X.tr&&X.cam==='alquimista';M.ALQ=[0,0,0,0];
const res=X=>eA(X)?(X.bst?0:POL==='mix'&&!X.jaB||POL==='besta'&&!X.jaB?PX.pb:PX.pc):0;
const cs0=M.compras;M.compras=function(X,...a){const g=Math.min(X.ouro,res(X));X.ouro-=g;const o=cs0.call(this,X,...a);X.ouro+=g;return o};
const ls0=M.lojaSo;M.lojaSo=function(X,...a){const g=Math.min(X.ouro,res(X));X.ouro-=g;const o=ls0.call(this,X,...a);X.ouro+=g;return o};
const pn0=M.pensa;M.pensa=function(v,X,O,...r){if(eA(X)&&!X.fin){TT.rod++;if(!X.bebeu&&!X.bst&&!(X.pocoes.length&&X.vida<X.max*PX.vida)){let k=POL;if(k==='mix')k=!X.jaB?'besta':X.vida<X.max*.5?'ca':'fo';const c=k==='besta'?PX.pb:PX.pc;if(k!=='nada'&&X.ouro>=c&&!(k==='besta'&&X.jaB)){X.ouro-=c;TT.n++;if(k==='besta'){X.jaB=1;X.bst=PX.bR;TT.b++}else{X.px=k;X.bebeu=true;if(k==='es')X.pxe=O.atk.indexOf(Math.max(...O.atk))}}}}return pn0.call(this,v,X,O,...r)};
const ch0=M.choque1;M.choque1=function(v,a,b,A,B,...r){const q=ch0.call(this,v,a,b,A,B,...r);const f=(d,at,df,e)=>{if(d<=0||e>3)return d;if(at.px==='fo')d+=PX.fo;if(at.bst)d+=PX.bA;if(df.bst)d+=PX.bL;if(df.px==='ca')d=Math.max(0,d-PX.ca);if(df.px==='es'&&e===df.pxe)d=Math.ceil(d*PX.es);return d};q.eu=f(q.eu,B,A,b);q.ele=f(q.ele,A,B,a);return q};
const fx0=M.fimRodada;M.fimRodada=function(X,...r){X.px=null;if(X.bst)X.bst--;return fx0.call(this,X,...r)};
process.on('exit',()=>require('fs').appendFileSync('pox_out.txt',(process.env.NM||'')+` poções por rodada ${(TT.n/TT.rod).toFixed(2)}\n`));
