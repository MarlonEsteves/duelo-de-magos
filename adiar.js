const src=require('fs').readFileSync('sim.js','utf8').split('const S=')[0].replace(/^require.*\n?/,'');require('/home/user/padaria/motor.js');const M=Motor;eval(src.replace('const M=Motor;','')+';globalThis.boa=boa');
// nas situações de risco: 0=resolver, 2=ignorar. mesma partida, muda só isso
const P=['O forno está','A primeira vistoria','Uma cliente recl','Goteira','O vizinho'];let g=[0,0,0],n=400,vit=0;
for(let i=0;i<n;i++){const v=[0,1,2].map(o=>{const s=M.novo('Z'+i);while(s.dia<=30&&!s.quebrou){const d=boa(s,i%2,'meio');if(P.some(p=>s.rot[s.dia-1].t.startsWith(p)))d.o=o;M.joga(s,d)}return M.valor(s)});v.forEach((x,k)=>g[k]+=x/n);if(v[0]>v[2])vit++}
console.log('resolve / meio termo / ignora:',g.map(Math.round),'resolver vence ignorar em',(vit/n*100).toFixed(1)+'%');
