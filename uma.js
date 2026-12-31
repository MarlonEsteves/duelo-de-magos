const M=require('/home/user/duelo/regras.js'),d=()=>1+(Math.random()*6|0);
// planos: ordem de compra [tipo,elemento]; cura quando abaixo de X
const a=e=>['atk',e],f=e=>['def',e];
const B={esp_agua:[...Array(9).fill(a(0)),...Array(9).fill(f(1))],esp_fogo:[...Array(5).fill(a(1)),f(3),f(3),f(3),f(1),f(1),f(1),...Array(9).fill(a(1))],esp_ar:[...Array(5).fill(a(2)),f(3),f(3),f(1),f(1),...Array(9).fill(a(2))],esp_terra:[...Array(5).fill(a(3)),f(3),f(3),f(1),f(1),...Array(9).fill(a(3))],tudo_fogo:Array(30).fill(a(1)),equilibrio:[0,1,2,3,0,1,2,3,0,1,2,3,0,1,2,3].map(a),so_defesa:[f(1),f(3),f(0),f(2),f(3),f(3),f(1),f(1),f(3),f(0),f(1),f(2),f(1),f(3),f(0)],dois:[a(0),a(2),a(0),a(2),a(0),a(2),a(0),a(2),a(0),a(2),f(1),f(1),f(3),f(1)],nada:[]};
// quem lê o rival: espera o óbvio (elemento forte no dado alto) e responde
const le=(v,E,V)=>{const q=M.pensa(v,V,E,0,()=>.5);let b,m=-99;for(const p of M.perms(v.length)){let s=Math.random()*.1;v.forEach((x,i)=>{const r=M.choque(x,p[i],q[i],E,V);s+=r.ele-r.eu+(r.g==='eu'&&M.mestre(E,p[i])?3:0)});if(s>m){m=s;b=p}}return b};
Object.assign(M,JSON.parse(process.argv[3]||'{}'));

// cada luta isolada, com todos os cristais ganhos até ali e vida cheia (é o que se tem ao tentar de novo)
function uma(b,L,n){const E=M.mago({vida:M.VIDA,atk:[0,0,0,0],def:[0,0,0,0]});const tot=M.INICIO+M.PREMIO.slice(0,L).reduce((a,b)=>a+b,0);for(let p=0;p<tot;p++){const[t,e]=B[b][p%B[b].length];E[t][e]++}const V=M.mago(M.RIVAIS[L]);let fin=false;
 for(;;){const v=Array.from({length:fin?1:3},d),ps=M.perms(v.length),x=n==='acaso'?ps[Math.random()*ps.length|0]:n==='le'&&Math.random()<.7?le(v,E,V):M.pensa(v,E,V,n==='obvio'?0:1),y=M.pensa(v,V,E,M.RIVAIS[L].n);for(let i=0;i<v.length&&E.vida&&V.vida;i++)M.aplica(v[i],x[i],y[i],E,V);if(E.vida&&V.vida)for(const X of[E,V]){X.vida=Math.max(0,X.vida-X.queima);X.queima=0}if(!E.vida&&!V.vida){E.vida=V.vida=1;fin=true;continue}if(!E.vida)return 0;if(!V.vida)return 1}}
delete B.nada;const N=+process.argv[2]||300;for(const b in B)console.log(b.padEnd(11),['le','bem','obvio','acaso'].map(n=>n+' '+[0,1,2].map(L=>{let w=0;for(let i=0;i<N;i++)w+=uma(b,L,n);return(100*w/N).toFixed(0).padStart(3)}).join('/')).join(' | '));
