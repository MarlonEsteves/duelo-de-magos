// gancho: mede a luta com o monstro no duelo
const F3=require('fs'),Z={n:0,cai:0,h:0,leva:0,vm:0,tot:0},VE=process.env.V||'atual';
if(process.env.FIXO){const m0=M.monstro;M.monstro=function(...a){const m=m0.apply(this,a);m.muda=false;m.dono=true;return m};M.entrega=function(mo){return mo.vida>0&&mo.dono?{ouro:this.OUROM,xp:0,cri:this.CRIM}:null}}
if(process.env.K)M.MVK=+process.env.K;if(process.env.D)M.MD0=+process.env.D;if(process.env.D1)M.MDR1=+process.env.D1;
const gg0=M.golpeia;M.golpeia=function(v,e,mo,X,f,c){const r=gg0.call(this,v,e,mo,X,f,c);if(r.dano<mo.vida)mo.lv=(mo.lv||0)+r.leva+(r.cou||0);X.mv=X.vida;mo.mx=X.max;return r};
const en0=M.entrega;M.entrega=function(mo){Z.n++;if(mo.vida<=0)Z.cai++;Z.h+=mo.h;Z.leva+=(mo.lv||0)/(mo.mx||1);return en0.call(this,mo)};
process.on('exit',()=>F3.appendFileSync('mon_out.txt',`${VE.padEnd(14)} monstros ${Z.n} derruba ${(100*Z.cai/Z.n).toFixed(0)}% golpes ${(Z.h/Z.n).toFixed(1)} perde ${(100*Z.leva/Z.n).toFixed(1)}% da vida\n`));
