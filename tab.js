require('/home/user/tabuleiro/regras.js');const R=Regras,rnd=Math.random,esc=L=>L[Math.floor(rnd()*L.length)];
function melhor(h,i){ // menor dano possível
 const m=new Map();const go=(v,t,f)=>{if(t>40)return[999];const k=v+','+t%i.golpes.length+','+f;if(m.has(k)&&m.get(k)[2]<=t)return m.get(k);let b=[999];for(const a of['atacar','defender']){if(a==='defender'&&f)continue;const L={vida:v,t,forte:f},p=R.preve(h,i,L,a);const r=p.mata?0:p.leva+go(v-p.dano,t+1,a==='defender')[0];if(r<b[0])b=[r,a,t]}m.set(k,b);return b};return go(i.vida,0,false)}
function acaoOtima(h,i,L){let b=[1e9];for(const a of['atacar','defender']){if(a==='defender'&&L.forte)continue;const p=R.preve(h,i,L,a);const r=p.mata?0:p.leva+resta(h,i,L.vida-p.dano,L.t+1,a==='defender',0);if(r<b[0])b=[r,a]}return b[1]}
function resta(h,i,v,t,f,n){if(n>16)return 500;let b=1e9;for(const a of['atacar','defender']){if(a==='defender'&&f)continue;const p=R.preve(h,i,{vida:v,t,forte:f},a);const r=p.mata?0:p.leva+resta2(h,i,v-p.dano,t+1,a==='defender',n+1);if(r<b)b=r}return b}
let C=new Map(),CK='';function resta2(h,i,v,t,f,n){const k0=h.atk+','+h.def+','+i.golpes+','+i.max;if(CK!==k0){CK=k0;C.clear()}const k=v+','+t%i.golpes.length+','+f;if(C.has(k))return C.get(k);const r=resta(h,i,v,t,f,n);C.set(k,r);return r}
function lutar(h,i,modo){const L=R.luta(i);let n=0;while(L.vida>0&&h.vida>0&&n++<80){let a=modo==='otimo'?acaoOtima(h,i,L):modo==='bom'?(()=>{const g=i.golpes[L.t%i.golpes.length],p=R.preve(h,i,L,'atacar');return p.mata||L.forte?'atacar':g>=Math.max(...i.golpes)&&g>h.def?'defender':'atacar'})():modo==='rnd'?esc(['atacar','defender']):'atacar';
 if(h.pocao&&h.vida<=R.preve(h,i,L,a).leva)R.bebe(h);R.age(h,i,L,a)}return h.vida>0}
function joga(sem,cam,lut,com){const h=R.novo(sem);for(;h.f<3;){const M=R.mapa(sem,h.f);while(h.l<R.LINHAS){const l=h.l+1,op=[0,1,2].filter(c=>M[l][c]&&R.alcanca(h,l,c));let c;
 if(cam==='bom'){const nota=c=>{const x=M[l][c],falta=h.max-h.vida;if(x.t==='luta'){const d=melhor(h,x)[0];return d>=h.vida*.7?-99:x.ouro*1-d*.9}if(x.t==='ferreiro')return R.loja(h)[0].v<=h.ouro?20:-5;if(x.t==='fonte')return Math.min(falta,h.max/2)*1.1+3;return 17};c=op.sort((a,b)=>nota(b)-nota(a))[0]}else c=esc(op);
 h.l=l;h.c=c;const x=M[l][c];if(x.t==='luta'){if(!lutar(h,x,lut))return h.f}
 else if(x.t==='ferreiro'){for(let k=0;k<9;k++){const L=R.loja(h).filter(o=>o.v<=h.ouro);if(!L.length||(com==='nada'))break;let o=com==='rnd'?esc(L):com==='esp'?L.find(o=>o.k==='espada'):com==='esc'?L.find(o=>o.k==='escudo'):h.nE<=h.nD*1.3?L.find(o=>o.k==='espada'):L.find(o=>o.k==='escudo');if(!o)break;h.ouro-=o.v;o.f(h)}}
 else if(x.t==='fonte'){const o=R.fonte(h)[cam==='bom'?(h.max-h.vida>8?0:1):rnd()<.7?0:1];o.f(h)}
 else{const k=cam==='bom'?x.ops.sort((a,b)=>'machado armadura luva amuleto bolsa pocoes'.indexOf(a)-'machado armadura luva amuleto bolsa pocoes'.indexOf(b))[0]:esc(x.ops);R.ACHADOS[k][2](h)}
 if(h.l===R.LINHAS)break}
 if(h.f===2)return 3;R.passa(h)}}

// planejador: guarda os melhores estados linha a linha
const dor=(h,i)=>{CK='';return resta2(h,i,i.vida,0,false,0)};
const cl=h=>({...h,itens:[]});
function plano(sem,semMelhorar){let S=[R.novo(sem)];for(let f=0;f<3;f++){const M=R.mapa(sem,f);for(let l=0;l<=R.LINHAS;l++){let N=[];for(const h of S)for(let c=0;c<3;c++){const x=M[l][c];if(!x||!R.alcanca(h,l,c))continue;const b=cl(h);b.l=l;b.c=c;
 if(x.t==='luta'){let d=dor(b,x);while(b.vida<=d&&b.pocao&&b.vida<b.max)R.bebe(b);if(b.vida<=d)continue;b.vida-=d;b.ouro+=x.ouro;N.push(b)}
 else if(x.t==='bau')x.ops.forEach(k=>{const z=cl(b);R.ACHADOS[k][2](z);N.push(z)});
 else if(x.t==='fonte')R.fonte(b).forEach(o=>{const z=cl(b);o.f(z);N.push(z)});
 else{let F=[b];N.push(b);if(!semMelhorar)for(let k=0;k<5;k++){const G=[];for(const z of F)R.loja(z).forEach(o=>{if(o.v<=z.ouro){const y=cl(z);y.ouro-=o.v;o.f(y);G.push(y)}});N.push(...G);F=G}}}
 const u=new Map();for(const h of N){const k=[h.c,h.vida,h.max,h.atk,h.def,h.ouro,h.pocao,h.nP].join();u.set(k,h)}S=[...u.values()].sort((a,b)=>v(b)-v(a)).slice(0,120);if(!S.length)return f}
 if(f===2)return 3;S.forEach(R.passa)}return 3}
const v=h=>h.vida+h.max*.5+h.atk*7+h.def*9+h.ouro*.6+h.pocao*10;
const mostra=(n,F,N)=>{const t=[0,0,0,0];for(let i=0;i<N;i++)t[F('m'+i)]++;console.log(n.padEnd(22),'fase1/2/3/venceu',t.map(x=>(x/N*100).toFixed(0)+'%').join(' '))};
if(process.argv[2]==='sementes'){const L=[],a=+process.argv[3];for(let i=a;i<a+45;i++)if(plano('k'+i)===3)L.push('k'+i);console.log(L.join(' '));process.exit()}
if(process.argv[2]==='plano'){mostra('planeja',s=>plano(s),50);mostra('planeja sem melhorar',s=>plano(s,1),50);process.exit()}
for(const p of[['bom','otimo','mix'],['bom','bom','mix'],['bom','bom','esp'],['bom','bom','nada'],['bom','so','mix'],['rnd','bom','mix'],['rnd','so','rnd'],['rnd','rnd','rnd']])mostra(p.join('/'),s=>joga(s,...p),400)
