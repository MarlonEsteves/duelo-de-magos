// cada cajado forçado em um lado contra a cabeça normal: node balcaj.js N n
const fs=require('fs');let s=fs.readFileSync('bal.js','utf8').split('\nconst ni=')[0].replace("M.recebe(X,g,mo.el,'atk');","M.recebe(X,g,mo.el,'atk');if(mo.vida<=0)M.espolio(X);");const m={exports:{}};new Function('require','process','module',s.replace(/^\/\/.*\n/,''))(p=>p.includes('reg')||p.startsWith('/')?require(process.env.RG):require(p),process,m);
const M=require(process.env.RG),N=+process.argv[2],n=+process.argv[3],B=n>.9?M.IAD:M.IA0,o=[];
const mt=M.montaSo;M.montaSo=function(X,O,r){return X.ia?.so&&!X.arma&&this.jun(X,X.ia.so)>=this.PECAS?this.monta(X,X.ia.so):X.ia?.so&&!X.arma?false:mt.call(this,X,O,r)};
for(const k of(process.argv[4]||M.CAJADOS.join()).split(','))o.push(k+' '+m.exports(N,{...B,so:k},n,B,n,process.argv[5])[0].toFixed(1));console.log(n,o.join(' | '),(process.uptime()|0)+'s');
