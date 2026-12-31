const M=require('./an.js');const S={};let cur=null;const add=(k,o)=>{const z=S[k]=S[k]||{n:0,g:0,um:0,leva:0,mata:0,foge:0,cheio:0,v:0,mx:0};for(const q in o)z[q]+=o[q]};
const mt=M.monstro;M.monstro=function(nv,el,rod,...r){const m=mt.call(this,nv,el,rod,...r);m.v0=m.vida;m.rod=rod;m.nv=nv;m.nh=0;m.lv=0;return m};
const g=M.golpeia;const vistos=new Set();M.golpeia=function(v,e,mo,X,f,c){const r=g.call(this,v,e,mo,X,f,c);if(mo.v0&&f!==mo.dano+6||mo.v0){mo.cand=[r,X,e]}return r};
const gd=M.guarda;
const rc=M.risco;M.risco=function(v,e,X,mo,c){const z=mo.cand;const q=rc.call(this,v,e,X,mo,c);mo.cand=z;if(!mo.dono){mo.dono=X;mo.vx=X.vida}return q};
const pr=M.premio;M.premio=function(mo){if(mo.v0&&mo.vida<=0&&mo.dono){const X=mo.dono,f=mo.rod<=4?'r1-4':mo.rod<=8?'r5-8':'r9+';const o={n:1,g:mo.h,um:+(mo.h<=1),leva:Math.max(0,mo.vx-X.vida)/X.max,v:mo.v0,mx:X.max};add(f,o);add('nv'+mo.nv,o);add(X.arma==='cacador'?'cacador':X.arma?'outro cajado':'sem cajado',o)}return pr.call(this,mo)};
process.on('exit',()=>{for(const k of Object.keys(S).sort()){const z=S[k];console.log(k.padEnd(13),'n',z.n,'| golpes',(z.g/z.n).toFixed(2),'| num golpe só',(100*z.um/z.n|0)+'%','| vida do bicho',(z.v/z.n).toFixed(0),'| tira do mago',(100*z.leva/z.n).toFixed(1)+'%')}});module.exports=M;
