// quem vence no elemento e mesmo assim perde no dano: quanto acontece e o que cada bônus muda
const M=require('./clr.js'),K=process.env.K||'nada',V=+process.env.V||0,T={},Q=[0,0,0,0];const nv=()=>({t:0,g:0,p:0,d:0});
const ap=M.aplica;M.aplica=function(v,a,b,A,B,ca,cb,vb){const n=[A.vida,B.vida],r=ap.apply(this,arguments);
 const de=r.eu+(r.cou_eu||0),dl=r.ele+(r.cou_ele||0),fz=(A.rodE=(A.rodE||0)+1)<=15?'1-5':A.rodE<=30?'6-10':'11+',z=T[fz]=T[fz]||nv();z.t++;if(!r.g)return r;z.g++;
 const Z=r.g==='eu'?A:B,W=r.g==='eu'?B:A,to=r.g==='eu'?de:dl,da=r.g==='eu'?dl:de;if(to>da){z.p++;z.d+=to-da;
  if(Z.vida>0){if(K==='ouro')Z.ouro+=V;if(K==='carga'&&Z.cargas.length<M.MAXC)Z.cargas=[...Z.cargas,r.g==='eu'?v:vb];
  if(K==='corta'){const k=r.g==='eu'?r.eu:r.ele;Z.vida=Math.min(Z.max,Z.vida+Math.min(Math.round(k*V),n[r.g==='eu'?0:1]-Z.vida))}
  if(K==='empate'){const k=r.g==='eu'?r.eu:r.ele;Z.vida=Math.min(Z.max,Z.vida+Math.max(0,Math.min(k,Math.round((to-da)*V))))}}}
 return r};
process.on('exit',()=>{for(const k in T){const z=T[k];console.log(K,V,'rod',k,'dados c/ vencedor',(100*z.g/z.t).toFixed(0)+'%','vence e perde no dano',(100*z.p/z.g).toFixed(0)+'% dessas','diferença média',(z.d/z.p).toFixed(0))}});module.exports=M;
