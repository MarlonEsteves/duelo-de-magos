// duelo livre/PVP: quanto cada escudo segura por rodada
const M=require('/home/user/duelo/regras.js');const G=[];let AP=0;{const ap=M.aplica;M.aplica=function(...a){AP=1;const r=ap.apply(this,a);AP=0;return r}}const ck=M.choque;M.choque=function(...a){const r=ck.apply(this,a);if(AP)G.push([a[2],r.eu||0,a[1],r.ele||0,M.__rod]);return r};const b=M.bonus;M.bonus=function(r){M.__rod=r;return b.call(this,r)};
process.on('exit',()=>{const f=[[1,5],[6,10],[11,30]];for(const[a,z]of f){const x=G.filter(g=>g[4]>=a&&g[4]<=z);const R=[];for(let i=0;i+2<x.length;i+=3){R.push(x.slice(i,i+3).map(g=>[g[0],g[1]]));R.push(x.slice(i,i+3).map(g=>[g[2],g[3]]))}
const m=fn=>(R.reduce((s,r)=>s+fn(r),0)/R.length).toFixed(0),h=R.flat().map(g=>g[1]).filter(v=>v>0).sort((p,q)=>p-q);
console.log('duelo rod',a+'-'+z,'golpe metade',h[h.length>>1],'9em10',h[h.length*.9|0],'soma rodada',m(r=>r.reduce((s,g)=>s+g[1],0)),'| segura: metade',m(r=>r.reduce((s,g)=>s+g[1]/2,0)),'primordial20',m(r=>r.reduce((s,g)=>s+(g[1]>20?g[1]:0),0)),'silêncio do melhor elemento',m(r=>{const e={};r.forEach(g=>{if(g[0]<4)e[g[0]]=(e[g[0]]||0)+g[1]});return Math.max(0,...Object.values(e))}))}});
module.exports=M;
