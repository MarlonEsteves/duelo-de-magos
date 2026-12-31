const fs=require('fs');for(const[f,ps]of[['/home/user/duelo-de-magos/regras.js',[11,13,15,19]],['/home/user/duelo/regras.js',[11,13,15,17,19,21,23,25,27,29,31,33]]]){let M;try{M=require(f)}catch(e){const w={};new Function('window','module',fs.readFileSync(f,'utf8')+';if(typeof M!=="undefined")window.M=M')(w,{});M=w.M}
for(const p of ps){const r=M.rivalJ?M.rivalJ(p):null;const c=r&&Object.assign({},r);console.log(p,c&&JSON.stringify({l:c.level,v:c.vida||c.max,def:c.def,cour:c.courV||c.cour,vj:M.vidaJ(c.level),k:(M.LUGAR[(M.REIL||[])[0]]||0)}).slice(0,200))}}
let M;{const w={};try{M=require('/home/user/duelo/regras.js')}catch(e){}}
for(const n of[13,18,23]){const j=M.jornadaDe(n);j.cam='feiticeiro';const X=M.veste(j);console.log('jogador nível',n,X.max,'base',M.vidaJ(n));}
for(const p of[11,19,33]){const r=M.rivalJ(p);console.log(p,'nível',M.nivR(p),'max',r.max,'xp',r.xp,r.trj,JSON.stringify(M.RIVJ[p]))}
