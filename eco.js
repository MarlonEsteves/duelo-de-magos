// gancho p/ an.js: dá de graça um item (GIFT) nas rodadas RG a quem tem X.tr e conta o ouro
const FE=require('fs'),G=process.env.GIFT||'nada',RGD=(process.env.RGD||'2,5,8').split(',').map(Number),C={};let NJ=0;
const ad=(k,v)=>C[k]=(C[k]||0)+v;
const dar={nada:X=>{},cour:X=>M.poeC(X),primo:X=>X.primos++,refl:X=>X.bag.refl++,selo:X=>X.pesc+=M.PESC,trans:X=>X.bag.trans++,mina:X=>X.renda+=5,peca:X=>X.pecas++,p1:X=>X.pocoes.push(30),p2:X=>X.pocoes.push(60),cri6:X=>{X.atk[X.atk.indexOf(Math.max(...X.atk))]+=6},cri4:X=>{X.atk[X.atk.indexOf(Math.max(...X.atk))]+=4}};
const fr0=M.fimRodada;M.fimRodada=function(X,...r){const q=fr0.call(this,X,...r);X.fr=(X.fr||0)+1;if(X.tr&&RGD.includes(X.fr)){if(G.startsWith('ouro'))X.ouro+=+G.slice(4);else dar[G](X)}return q};
const nomeC=c=>c.mina?'mina':c.cura?'pocao':c.escudo?'cour':c.primo?'primo':c.refl?'refl':c.trans?'trans':c.peca?'peca':c.pesc?'selo':'cristal';
const co0=M.compra;M.compra=function(X,c,...r){const o=X.ouro,q=co0.call(this,X,c,...r);if(q){ad('g_'+nomeC(c),o-X.ouro);ad('n_'+nomeC(c),1)}return q};
const lo0=M.lojaSo;let dl=0;const pe0=M.pega;M.pega=function(X,k,...r){const o=X.ouro,q=pe0.call(this,X,k,...r);if(X.ouro<o){const m=k==='esc'?M.VIT:k;ad('g_'+m,o-X.ouro);ad('n_'+m,1)}return q};
process.on('exit',()=>FE.appendFileSync('eco_out.txt',JSON.stringify({G,C})+'\n'));
