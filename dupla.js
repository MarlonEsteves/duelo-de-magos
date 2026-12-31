require('/home/user/tabuleiro/regras.js');const R=Regras,rnd=Math.random,esc=L=>L[Math.floor(rnd()*L.length)];const V=Object.keys(R.VOC),PARES=[];V.forEach((a,i)=>V.slice(i+1).forEach(b=>PARES.push([a,b])));
const ops=(G,i)=>!R.vivo(G,i)?[null]:G.her[i].rec?['atacar']:['atacar','hab'];
const clone=G=>JSON.parse(JSON.stringify(G));
function leve(G){return{...G,her:G.her.map(h=>({...h})),luta:{...G.luta},plano:[null,null],voto:[0,0],pronto:[0,0],levou:[0,0]}}
const nota=G=>G.tela!=='luta'?1e4+G.her[0].vida+G.her[1].vida:G.tela==='derrota'?-1e5:G.her.reduce((s,h)=>s+(h.vida>0?h.vida+25:0),0)-G.luta.vida*.55;
function olha(G,d){if(G.tela==='derrota')return-1e5;if(G.tela!=='luta'||!d)return nota(G)+d;let b=-1e9;for(const a of ops(G,0))for(const c of ops(G,1)){const z=leve(G);z.plano=[a,c];const r=pass(z);b=Math.max(b,olha(r,d-1))}return b}
function pass(z){const p=z.plano;z.plano=[null,null];if(p[0]&&p[1]){R.age(z,0,{t:'plano',a:p[0]});R.age(z,1,{t:'plano',a:p[1]})}else R.age(z,p[0]?0:1,{t:'plano',a:p[0]||p[1]});return z}
function joga(sem,par,m){const G=R.novo(sem,par.map(voc=>({voc,nome:voc})));const ordem='cavaleiro arqueiro druida mago'.split(' ');G.frente=ordem.indexOf(par[0])<ordem.indexOf(par[1])?0:1;let g=0;
 while(!['derrota','vitoria'].includes(G.tela)&&g++<900){
 if(G.tela==='mapa'){const o=[0,1,2].filter(c=>R.alcanca(G,G.l+1,c));let c=esc(o);if(m.cam){const v=c=>{const x=R.casa(G,G.l+1,c),f=G.her.reduce((s,h)=>s+h.max-h.vida,0),pr=f/(G.her[0].max+G.her[1].max);return x.t==='luta'?(pr>.55?-10:x.ouro*(1-pr)-x.vida*.15):x.t==='ferreiro'?Math.min(30,G.ouro*.6):x.t==='fonte'?f*.7:19};c=o.sort((a,b)=>v(b)-v(a))[0]}R.age(G,0,{t:'voto',c});R.age(G,1,{t:'voto',c})}
 else if(G.tela==='luta'){for(const i of[0,1])if(m.luta!=='nada'&&R.vivo(G,i)&&G.pocao&&G.her[i].vida<=G.her[i].max*.35)R.age(G,i,{t:'pocao'});let P;if(m.luta==='bom'){let b=-1e9;for(const a of ops(G,0))for(const c of ops(G,1)){const z=leve(G);z.plano=[a,c];const s=olha(pass(z),3);if(s>b){b=s;P=[a,c]}}}else P=[0,1].map(i=>m.luta==='rnd'?esc(ops(G,i)):R.vivo(G,i)?'atacar':null);G.plano=P;pass(G)}
 else if(G.tela==='ferreiro'){if(m.comp)for(let k=0;k<12;k++){const q=[];for(const i of[0,1])R.loja(G,i).slice(0,m.comp==='rnd'?3:2).forEach((o,j)=>{if(o.v<=G.ouro)q.push([o.v+(j?2:0)+rnd()*.1,i,j])});if(!q.length)break;const s=m.comp==='rnd'?esc(q):q.sort((a,b)=>a[0]-b[0])[0];R.age(G,s[1],{t:'compra',k:s[2]})}R.age(G,0,{t:'pronto'});R.age(G,1,{t:'pronto'})}
 else if(G.tela==='fonte')for(const i of[0,1])R.age(G,i,{t:'fonte',k:G.her[i].max-G.her[i].vida>7?0:1});
 else if(G.tela==='bau'){const k=rnd()<.5?0:1;R.age(G,0,{t:'bau',k});R.age(G,1,{t:'bau',k:1-k})}
 else R.age(G,0,{t:'fase'})}
 return G.tela==='vitoria'?3:G.f}
const mostra=(n,F,N)=>{const t=[0,0,0,0];for(let i=0;i<N;i++)t[F(i)]++;console.log(n.padEnd(24),'parou 1/2/3 | venceu',t.map(x=>(x/N*100).toFixed(0)+'%').join(' '))};
module.exports={joga,PARES};
if(require.main===module){const B={cam:1,luta:'bom',comp:'mix'};for(const p of PARES)mostra(p.join('+'),i=>joga('m'+i,p,B),60);const q=i=>PARES[i%6];mostra('sem melhorar',i=>joga('m'+i,q(i),{...B,comp:0}),90);mostra('so atacar',i=>joga('m'+i,q(i),{...B,luta:'so'}),300);mostra('tudo ao acaso',i=>joga('m'+i,q(i),{luta:'rnd',comp:'rnd'}),300)}
