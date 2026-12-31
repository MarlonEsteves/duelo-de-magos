const M=require('./mo.js');const P=eval('('+process.env.MP+')');const a=M.monstro;M.monstro=function(nv,el,rod,...r){const m=a.call(this,nv,el,rod,...r);m.vida=m.max=m.v0=Math.round(m.vida*(P.k+P.kr*rod));m.dano+=Math.round(P.d+P.dr*rod);return m};
if(P.muda){const g=M.golpeia;M.golpeia=function(v,e,mo,X,f,c){const r=g.call(this,v,e,mo,X,f,c);if(mo.v0&&mo.pred!==1)mo.el=Math.random()*4|0;return r};const rk=M.risco;M.risco=function(v,e,X,mo,c){mo.pred=1;const q=rk.call(this,v,e,X,mo,c);mo.pred=0;return q}}
if(P.cac)M.FCAJ.cacador=P.cac;module.exports=M;
