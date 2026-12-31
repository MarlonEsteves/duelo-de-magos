const M=require('./ldreg.js');process.removeAllListeners('exit');if(process.env.OP)eval(process.env.OP);
let g=null,par=0;const L=[],fim=()=>{if(g&&g.rod>1)L.push(g)};const mg=M.mago;M.mago=function(...a){const X=mg.apply(this,a);if(par++%2===0){fim();g={rod:0,P:[X],v:{}}}else g.P.push(X);return X};
const bo=M.bonus;M.bonus=function(r){if(g&&r>g.rod){g.rod=r;g.v[r]=g.P.map(X=>X.vida)}return bo.call(this,r)};
process.on('exit',()=>{fim();const N=L.length,p=f=>(100*L.filter(f).length/N).toFixed(0)+'%',vira=L.filter(x=>x.v[12]&&x.P[0].vida!==x.P[1].vida),vr=vira.filter(x=>(x.v[12][0]-x.v[12][1])*(x.P[0].vida-x.P[1].vida)<0).length;const c={};L.forEach(x=>x.P.forEach(X=>{if(X.cam){c[X.cam]=c[X.cam]||[0,0];c[X.cam][1]++;if(X.vida>0)c[X.cam][0]++}}));
console.log('RES',(process.env.NOME||'hoje').padEnd(34),'hab',process.argv[3],'media',(L.reduce((a,x)=>a+x.rod,0)/N).toFixed(1),'passa de 15:',p(x=>x.rod>15),'passa de 18:',p(x=>x.rod>18),'ate 11:',p(x=>x.rod<12),'virada',(100*vr/vira.length).toFixed(0)+'%',Object.keys(c).sort().map(k=>k.slice(0,4)+' '+(100*c[k][0]/c[k][1]).toFixed(0)).join(' '))});
module.exports=M;
