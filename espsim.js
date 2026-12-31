// P=chance de cobrir, V=vida do espectro (fração da vida máxima), VO=volta mais forte, FO=força ao voltar
const P=+process.env.P||0,V=+process.env.V||9,VO=.25,FO=1.5;
const VF=X=>process.env.HF?+process.env.HF:Math.round(X.max*V);module.exports=M=>{if(process.env.AT)M.NEC=Array(4).fill(+process.env.AT);if(!P)return;const S=M.S_={rod:0,cob:0,mor:0,vol:0,d:0};
const ap=M.aplica,ti=M.tira,pc=M.pcl;
M.pcl=function(X,l){const n=pc.call(this,X,l);return l!==this.NEC?n:X.xpm_?0:n+10*(X.xpf_||0)};
M.tira=function(X,d){if(X.xpr_&&d>0&&!X.fin){if(X.xpm_)return ti.call(this,X,d);X.xpv_-=d;S.d+=d;if(X.xpv_<=0){S.mor++;X.xpv_=0;if(Math.random()<VO){X.xpf_=(X.xpf_||0)+1;S["v"+X.xpf_]=(S["v"+X.xpf_]||0)+1;X.xpv_=VF(X);S.vol++}else X.xpm_=1}return false}return ti.call(this,X,d)};
M.aplica=function(v,a,b,A,B,...z){for(const X of[A,B])if(X.cam==='necromante'){if(X.xpv_==null)X.xpv_=VF(X);S.mx=(S.mx||0)+X.max;S.nn=(S.nn||0)+1;if(X.pos==null){S.rod++;X.xpr_=!X.xpm_&&Math.random()<P?1:0;S.cob+=X.xpr_}}
const r=ap.call(this,v,a,b,A,B,...z);for(const X of[A,B])if(X.pos===2)X.xpr_=0;return r};
process.on('exit',()=>console.log('ESP',JSON.stringify(S)))};
