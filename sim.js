require('/home/user/padaria/motor.js');const M=Motor;
function boa(s,rumo,ev){const d={o:2,c:0,x:0,b:[0,0,0]};
 if(s.rot[s.dia-1]===M.RUMO)d.o=rumo;else if(ev==='pago')d.o=0;else if(ev==='meio')d.o=1;else if(ev==='rnd')d.o=Math.floor(Math.random()*3);
 const dem=M.procura(s),cap=M.capacidade(s);const per=s.rumo==='art'?80:100;
 if(s.dia<26&&dem-cap>per*.8&&s.equipe.length*per<s.fornos*400)d.c=1; if(dem<cap-per*1.3&&s.equipe.length>1&&s.dia<24)d.x=1;
 const need=Math.min(dem,cap)*Math.min(3,31-s.dia)-M.estoque(s);
 if(M.estoque(s)<Math.min(dem,cap)*1.6&&need>0){if(need>450)d.b[1]=Math.max(1,Math.round(need/600));else d.b[0]=Math.ceil(need/200)}
 return d}
const S={parado:()=>({}),aleatorio:()=>({o:Math.random()*3|0,c:Math.random()<.1?1:0,x:Math.random()<.07?1:0,b:[Math.random()<.3?1:0,Math.random()<.25?1:0,Math.random()<.08?1:0]})};
for(const[n,r]of[['art',0],['vol',1],['neutro',2]])for(const e of['pago','meio','nada','rnd'])S[n+'/'+e]=s=>boa(s,r,e);
for(const k in S){const v=[];let q=0;for(let i=0;i<1500;i++){const s=M.novo('S'+i);while(s.dia<=30&&!s.quebrou)M.joga(s,S[k](s));if(s.quebrou)q++;v.push(M.valor(s));if(!Number.isFinite(v.at(-1)))throw k}
v.sort((a,b)=>a-b);console.log(k.padEnd(14),'p10',v[150],'med',v[750],'p90',v[1350],'quebra',(q/15).toFixed(1)+'%')}
// valor medio de cada opcao trocando so ela
for(const e of [M.RUMO,...M.SIT]){const m=[0,1,2].map(o=>{let t=0,n=0;for(let i=0;i<400;i++){const s=M.novo('S'+i);if(!s.rot.includes(e))continue;while(s.dia<=30&&!s.quebrou){const d=boa(s,i%3,'meio');if(s.rot[s.dia-1]===e)d.o=o;M.joga(s,d)}t+=M.valor(s);n++}return t/n});const z=Math.min(...m);console.log(m.map(x=>String(Math.round(x-z)).padStart(5)).join(' '),e.t)}
