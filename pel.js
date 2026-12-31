// gancho para an.js: mede o corpo do animal
const fs2=require('fs');const Q={};const z=(k)=>Q[k]||(Q[k]={n:0,g:0,p:0,bate:0,leva:0});
const CT=process.env.CT;
if(CT){const pp=M.pensa;M.pensa=function(v,X,O,...r){const q=pp.call(this,v,X,O,...r);if(!O.pel||O.fin||X.pel)return q;const c=(O.esp+3)%4;return q.map(m=>m<4&&!this.calado(X,O,c)?c:m)}}
const ap0=M.aplica;M.aplica=function(v,a,b,A,B,...r){const p=[A.pel,B.pel],e=[A.esp,B.esp],arm=[A.arma,B.arma];const q=ap0.call(this,v,a,b,A,B,...r);[['eu',A,'ele'],['ele',B,'eu']].forEach(([k,X,o],i)=>{const reg=n=>{const s=z(n);s.n++;if(q.g)q.g===k?s.g++:s.p++;s.leva+=q[k];s.bate+=q[o]};if(p[i]){reg('animal');reg('an'+e[i]);if(arm[1-i]==='cacador')reg('animal x cacador')}else if(X.cam==='xama')reg('xama 1o corpo');else if(X.cam&&!p[1-i]&&[A,B][1-i].cam!=='xama')reg('outras')});return q};
process.on('exit',()=>fs2.appendFileSync(process.env.PO||'pel_out.jsonl',JSON.stringify(Q)+'\n'));
