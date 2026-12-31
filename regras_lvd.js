// Duelo de magos: regras puras. 0 água > 1 fogo > 2 ar > 3 terra > 0 água. Dados e cartas são os mesmos para os dois.
const Magos={NOME:['Água','Fogo','Ar','Terra'],TITULO:['','Aprendiz','Especialista','Mestre','Mago'],EXTRA:2,PECAS:4,NPECAS:16,VPECA:5,CAJADOS:['vampiro','mercenario','perfurante','veneno','cacador'],CACD:1.5,CACX:1,ROUBO:6,VAMP:1/3,VENENO:3,MAXC:3,PESC:2,NESC:16,VIDA:75,OURO:20,RENDA:10,
 RIVAIS:[{nome:'Rival fácil',n:.05},{nome:'Rival médio',n:.45},{nome:'Rival difícil',n:.95}],
 // va/vd: o que o outro já viu em luta (null = nunca viu). pend: cartas compradas cujo elemento ele ainda não sabe
 mago(){return{vida:this.VIDA,max:this.VIDA,atk:[0,0,0,0],def:[0,0,0,0],solto:[0,0,0,0],nv:[0,0,0,0],vn:[0,0,0,0],va:[null,null,null,null],vd:[0,0,0,0],pend:[],ouro:this.OURO,renda:this.RENDA,queima:0,pedra:false,escudo:false,selo:null,seloOn:false,arma:null,pecas:0,pesc:0,xp:0,level:1,cargas:[],pocoes:[],veneno:0,ve:false}},
 // carta: ops=[[elemento,cristais],...], mina=ouro a mais em toda rodada, cura=vida, escudo=metade do dano na rodada, olho=vê a magia do dado mais alto, peca=peça de cajado. pesc=peça de escudo: com 2 se monta um escudo elemental (selo: elimina o maior ataque de um elemento entre os três dados, só nesta rodada; o outro vê que há escudo, não o elemento). Com 4 peças se monta um cajado, só um por vez: vampiro (vencer cura parte do dano), veneno, mercenario (vencer rouba ouro), perfurante (ignora a defesa), cacador (mais dano em monstros e mais experiência por monstro)
 baralho(rnd=Math.random){const c=[];for(let e=0;e<4;e++){for(const[d,p,q,v]of[[1,5,4,20],[2,5,4,20],[3,4,3,15]])c.push({ops:[[e,p],[(e+d)%4,q]],v});c.push({ops:[[e,2]],v:10},{ops:[[e,8]],v:30})}for(let i=0;i<4;i++)c.push({mina:5,v:15},{cura:12,v:10});for(let i=0;i<2;i++)for(let i=0;i<this.NPECAS;i++)c.push({peca:true,v:this.VPECA});for(let i=0;i<this.NESC;i++)c.push({pesc:true,v:this.VPECA});for(let i=0;i<3;i++)c.push({cura:26,v:20},{escudo:true,v:15},{olho:true,v:10});
  for(let i=c.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[c[i],c[j]]=[c[j],c[i]]}return c},
 compra(X,c,op,onde){if(X.ouro<c.v)return false;X.ouro-=c.v;if(c.mina)X.renda+=c.mina;else if(c.cura)X.pocoes.push(c.cura);else if(c.escudo)X.escudo=true;else if(c.olho)X.ve=true;else if(c.peca)X.pecas++;else if(c.pesc)X.pesc++;else{const[e,p]=c.ops[op];X[onde][e]+=p;X.nv[e]=Math.min(4,X.nv[e]+1);X.pend.push(c.ops)}return true},
 // o que o outro supõe de X: o que viu na luta, mais as compras escondidas divididas entre as possibilidades
 visto(X){const a=X.va.map(v=>v||0),d=[...X.vd];for(const o of X.pend)for(const[e,p]of o){a[e]+=p/o.length*.65;d[e]+=p/o.length*.35}return{...X,atk:a,def:d,nv:X.vn,selo:null,temSelo:X.selo!==null}},
 // chance de o escudo elemental do outro (O) segurar cada elemento meu: o palpite é o meu elemento mais forte
 palpite(X,O){if(O.selo===null&&!O.temSelo)return[0,0,0,0];const t=X.atk.indexOf(Math.max(...X.atk));return[0,1,2,3].map(e=>e===t?.7:.1)},
 mostra(X,e,t){X[t==='atk'?'va':'vd'][e]=X[t][e];X.vn[e]=X.nv[e];X.pend=X.pend.filter(o=>!o.some(z=>z[0]===e))},
 valor(X,O,c,rod){if(c.mina)return{v:Math.max(0,(7-rod)*c.mina/3.6),op:0,onde:'atk'};if(!c.ops){const am=5+1.5*Math.max(...O.atk);return{op:0,v:c.pesc?(X.pesc<4?this.ameaca(X,O).v*(X.pesc%2?.6:.4):.1):c.peca?(X.arma?.2:rod>6&&X.pecas<2||rod>8&&X.pecas<3?.4:2.4+X.pecas*.9):c.cura?Math.min(X.max-X.vida,c.cura)*.21*(X.vida<20?1.4:1):c.escudo?Math.min(6,am*.21):X.ve?0:Math.min(5,(4+Math.max(...X.atk))*.28)}}let b={v:-1};c.ops.forEach(([e,p],op)=>{const sobe=[.3,1.6,2.2,3,0][X.nv[e]],a=p+sobe+(X.atk[e]>12?-1.5:0),d=sobe+.35*p+.75*Math.min(p,Math.max(0,O.atk[e]-X.def[e]));if(a>b.v)b={v:a,op,onde:'atk'};if(d>b.v)b={v:d,op,onde:'def'}});return b},
 // compra do computador: vale o preço? A carta serve para os dois, cada um decide por si. prox = preço da próxima, que os dois veem
 quer(X,O,c,rod,n,prox=0,rnd=Math.random){if(X.ouro<c.v)return null;const V=this.visto(O),m=this.valor(X,V,c,rod),x=m.v+(1-n)*(rnd()*7-4.5);if(c.ops&&rnd()>n+.25){m.op=Math.floor(rnd()*c.ops.length);m.onde=rnd()<.5?'atk':'def'}return x>=c.v/4*(X.ouro>=40?.6:prox>c.v&&X.ouro-c.v+X.renda<prox?1.15:.85)?m:null},
 // nível de um elemento = quantas cartas dele comprou. 2: +2 de dano. 3: efeito do elemento. 4: dano cheio mesmo sem vencer
 forca(X,e){return X.atk[e]+(X.nv[e]>1?this.EXTRA:0)},
 // cada level acima do 1 soma LVD em todo dado que o mago lança
 dado(X){return(X.level-1)*this.LVD},
 golpe(v,e,A,B){return Math.max(1,v+this.dado(A)+this.forca(A,e)-(A.arma==='perfurante'?0:B.def[e]))},
 mestre(A,e){return A.nv[e]>=3},
 // ataque carregado: a "magia" 4 pula o ataque e guarda aquele dado (até MAXC) para as próximas lutas. Soltar gasta todos num ataque só: cada um soma o valor do dado mais o aprimoramento do elemento lançado
 bebe(X){if(!X.pocoes.length)return 0;const c=X.pocoes.shift(),g=Math.min(c,X.max-X.vida);X.vida+=g;return g},
 bebeSo(X){let g=0;while(X.pocoes.length&&X.max-X.vida>=X.pocoes[0])g+=this.bebe(X);return g},
 guarda(X,mags,vals){X.cargas=[...X.cargas,...vals.filter((v,i)=>mags[i]===4)].slice(0,this.MAXC)},
 carga(X,e){return e<4?X.cargas.reduce((a,v)=>a+v+this.forca(X,e),0):0},
 gasta(X,e){const c=this.carga(X,e);X.cargas=[];return c},
 // o computador decide se pula um ataque para carregar e em qual solta as cargas (s=-1: guarda). mo=monstro, ou null contra o outro mago
 especial(X,O,vals,mags,mo,rod,n,rnd=Math.random){const m=[...mags],nc=X.cargas.length,c=e=>this.carga(X,e),ord=vals.map((v,i)=>i).sort((a,b)=>vals[a]-vals[b]);let s=-1;
  if(rnd()>n+.35){if(nc<this.MAXC&&rnd()<.25)m[ord[0]]=4;if(nc&&rnd()<.4)s=ord[2];return{m,s}}
  if(mo){const d=vals.map((v,i)=>this.caca(v,m[i],mo.el,X,1,0).dano),t=d.reduce((a,b)=>a+b,0),k=vals.map((v,i)=>nc?this.caca(v,m[i],mo.el,X,1,c(m[i])).dano-d[i]:0),j=k.indexOf(Math.max(...k));
   if(t<mo.vida&&nc&&t+k[j]>=mo.vida)s=j;else if(nc<this.MAXC&&X.vida>30){const w=d.indexOf(Math.min(...d));if(t-d[w]>=mo.vida)m[w]=4}return{m,s}}
  const h=ord[2],V=this.visto(O),mata=O.vida<=c(m[h])+this.golpe(vals[h],m[h],X,V);if(nc&&!(O.selo!==null&&this.palpite(X,O)[m[h]]>.5)&&(mata||nc===this.MAXC||X.vida<20||(!this.temMonstro(rod+1)&&nc>1)))s=h;
  else if(nc<this.MAXC&&X.vida>this.pior(vals[ord[0]],X,O)*2&&vals[ord[0]]-this.bonus(rod)<=2)m[ord[0]]=4;return{m,s}},
 // o pior golpe que X pode levar se pular o dado v: o que já se viu do outro, com as cargas dele
 pior(v,X,O){const V=this.visto(O);return Math.max(...[0,1,2,3].map(e=>this.golpe(v+this.carga(V,e),e,V,X)))},
 // um dado: devolve o dano de cada um e quem teve vantagem
 choque(v,a,b,A,B,ca=0,cb=0){const r=this.choque1(v,a,b,A,B,ca,cb);if(a<4&&B.seloOn&&B.selo===a){r.ele=0;r.bEle=true;if(r.g==='eu')r.g=null}if(b<4&&A.seloOn&&A.selo===b){r.eu=0;r.bEu=true;if(r.g==='ele')r.g=null}return r},
 // em qual dado o escudo de X age: o maior ataque de O com aquele elemento (-1 = nenhum). so = dado em que O solta as cargas
 alvo(X,O,vals,mx,mo,so=-1){let k=-1,m=0;if(X.selo!==null)vals.forEach((v,i)=>{if(mo[i]!==X.selo)return;const d=this.choque1(v,mx[i],mo[i],X,O,0,so===i?this.carga(O,mo[i]):0).eu;if(d>m){m=d;k=i}});return k},
 choque1(v,a,b,A,B,ca=0,cb=0){if(a===4||b===4)return{eu:b===4?0:this.golpe(v+cb,b,B,A),ele:a===4?0:this.golpe(v+ca,a,A,B),g:null};if(b===(a+1)%4)return{eu:0,ele:this.golpe(v+ca,a,A,B),g:'eu'};if(a===(b+1)%4)return{eu:this.golpe(v+cb,b,B,A),ele:0,g:'ele'};
  return{eu:Math.ceil(this.golpe(v+cb,b,B,A)/(B.nv[b]>3?1:2)),ele:Math.ceil(this.golpe(v+ca,a,A,B)/(A.nv[a]>3?1:2)),g:null}},
 aplica(v,a,b,A,B,ca=0,cb=0){const r=this.choque(v,a,b,A,B,ca,cb);
  for(const[k,X]of[['eu',A],['ele',B]])if(r[k]&&X.escudo)r[k]=Math.ceil(r[k]/2);
  for(const[k,X]of[['eu',A],['ele',B]])if(r[k]&&X.pedra){r[k]=Math.ceil(r[k]/2);X.pedra=false;r['pedra_'+k]=true}
  if(r.eu){this.mostra(B,b,'atk');this.mostra(A,b,'def')}if(r.ele){this.mostra(A,a,'atk');this.mostra(B,a,'def')}
  A.vida=Math.max(0,A.vida-r.eu);B.vida=Math.max(0,B.vida-r.ele);
  if(r.g){const q=r.g==='eu'?'ele':'eu',[Z,W]=r.g==='eu'?[A,B]:[B,A];if(Z.arma==='vampiro'&&Z.vida){r.roubo=Math.min(Z.max-Z.vida,Math.ceil(r[q]*this.VAMP));Z.vida+=r.roubo}if(Z.arma==='mercenario'){r.ouro=Math.min(this.ROUBO,W.ouro);W.ouro-=r.ouro;Z.ouro+=r.ouro}if(Z.arma==='veneno'&&W.vida){W.veneno=3;r.veneno=true}}
  if(r.g){const[X,Y,e]=r.g==='eu'?[A,B,a]:[B,A,b];if(this.mestre(X,e)&&Y.vida>0){r.efeito=e;if(e===0){r.cura=Math.min(3,X.max-X.vida);X.vida+=r.cura}if(e===1)Y.queima+=3;if(e===2)X.ve=true;if(e===3)X.pedra=true}}
  return r},
 // tempestade: da rodada 13 em diante todos os dados ganham um bônus crescente, igual para os dois, para a luta sempre acabar
 bonus(rod){return Math.max(0,rod-12)*2},
 // monstros a partir da rodada 5, uma sim, uma não. Uma rodada antes, cada mago escolhe o elemento do monstro que o outro vai enfrentar; o nível, cada um escolhe o seu, na hora da luta
 BICHOS:[{nome:'Lobo',nivel:1,dano:1,ouro:8,xp:1,v0:7,v1:2},{nome:'Orc',nivel:2,dano:3,ouro:20,xp:2,v0:8,v1:4},{nome:'Dragão',nivel:3,dano:4,ouro:32,xp:4,v0:11,v1:6.5}],
 temMonstro(rod){return rod>4&&rod%2===1},
 monstro(k,el,rod,X){const b=this.BICHOS[k],vida=Math.round(b.v0+b.v1*rod);return{...b,xp:b.xp+(X&&X.arma==='cacador'?this.CACX:0),el,vida,max:vida}},
 // sorte dos três golpes (1 a 6), igual para os dois; soma ao dano do monstro
 golpes(rnd=Math.random){return[0,1,2].map(()=>1+Math.floor(rnd()*6))},
 // um dado contra o monstro (m = elemento dele, f = força do golpe). Vencer dobra o dano e corta a ferida; perder corta o dano e dobra a ferida
 caca(v,e,m,X,f,c=0){const r=this.caca1(v,e,m,X,f);if(e<4)r.dano=Math.ceil((r.dano+c)*(X.arma==='cacador'?this.CACD:1));return r},
 // a carga (c) entra inteira, sem dobrar com a vantagem
 caca1(v,e,m,X,f){const g=Math.max(1,f-X.def[m]);if(e===4)return{dano:0,leva:g};const d=v+this.dado(X)+this.forca(X,e);return m===(e+1)%4?{dano:d*2,leva:Math.ceil(g/2)}:e===(m+1)%4?{dano:Math.floor(d/2),leva:g*2}:{dano:d,leva:g}},
 vale(v,e,X,mo){const r=this.caca(v,e,mo.el,X,mo.dano+3.5);return r.dano-(X.vida<15?1.2:.5)*r.leva},
 cacador(vals,X,mo,n,rnd=Math.random){return vals.map(v=>{const w=[0,1,2,3].map(e=>this.vale(v,e,X,mo)+(1-n)*rnd()*9);return w.indexOf(Math.max(...w))})},
 // a luta vai até o monstro cair ou o mago fugir. Derrotou: ouro e experiência inteiros. Fugiu: até metade do ouro, conforme o dano, e nenhuma experiência
 premio(mo){return mo.vida<=0?{ouro:mo.ouro,xp:mo.xp}:{ouro:Math.floor(mo.ouro/2*(1-mo.vida/mo.max)),xp:0}},
 // experiência: a cada 3, um level (até 5). Cada level dá +15 de vida, já curada
 XPL:3,LEVELMAX:5,VIDAL:15,LVD:0,
 ganhaXp(X,x){X.xp+=x;let n=0;while(X.level<this.LEVELMAX&&X.xp>=this.XPL*X.level){X.level++;X.max+=this.VIDAL;X.vida+=this.VIDAL;n++}return n},
 // o computador escolhe o elemento do monstro do outro só pelo que já viu dele
 solta(O,rod,n,rnd=Math.random){const V=this.visto(O),w=[0,1,2,3].map(el=>{const mo=this.monstro(1,el,rod);return Math.max(...[0,1,2,3].map(e=>this.vale(3.5,e,V,mo)))+(1-n)*rnd()*12+rnd()*.1});return w.indexOf(Math.min(...w))},
 // e o nível do próprio monstro, pesando a chance de derrotar contra a ferida
 // quanto ainda custa em vida derrotar o monstro (contas pela média)
 custo(X,mo){const b=this.cacador([3.5],X,mo,1)[0],c=this.caca(3.5,b,mo.el,X,mo.dano+3.5);return c.leva*Math.max(0,Math.ceil((mo.vida-this.carga(X,b))/c.dano)-1)},
 lucro(X,mo){const c=this.custo(X,mo);return c>X.vida*.75?mo.ouro*.15-X.vida*.6:mo.ouro*.4+Math.min(mo.xp,Math.max(0,this.XPL*(this.LEVELMAX-1)-X.xp))*5-c*(X.vida<25?1.8:.9)},
 nivel(X,el,rod,n,rnd=Math.random){const w=[0,1,2].map(k=>this.lucro(X,this.monstro(k,el,rod,X))+(1-n)*rnd()*14);return w.indexOf(Math.max(...w))},
 // acabaram os três dados e o monstro está vivo: o computador continua (true) ou foge. Fugir é sempre decisão do mago, nunca obrigatório
 // o próximo golpe pode matar? (só se este ataque não derrubar o monstro antes)
 risco(v,e,X,mo,c=0){const r=this.caca(v,e,mo.el,X,mo.dano+6,c);return r.dano<mo.vida&&r.leva>=X.vida},
 segue(X,mo,n,rnd=Math.random){return X.vida>1&&this.lucro(X,mo)+(1-n)*(rnd()*16-8)>this.premio(mo).ouro*.4},
 // fim da rodada: queimadura e veneno (3 rodadas)
 fimRodada(X){const q=X.queima,v=X.veneno?this.VENENO:0;X.queima=0;if(v)X.veneno--;X.escudo=false;X.selo=null;X.seloOn=false;X.vida=Math.max(0,X.vida-q-v);return{q,v}},
 // quanto um escudo elemental valeria agora para X, e de qual elemento
 ameaca(X,O){const f=[0,1,2,3].map(e=>Math.max(0,3.5+this.forca(O,e)-X.def[e])),t=f.indexOf(Math.max(...f)),so=O.atk.reduce((a,b)=>a+b,0);return{e:t,v:f[t]*.25*(O.atk[t]+1)/(so+1)+O.cargas.length*.4}},
 montaEscudo(X,e){if(X.pesc<this.PESC||X.selo!==null)return false;X.pesc-=this.PESC;X.selo=e;return true},
 escudaSo(X,O,n,rnd=Math.random){if(X.pesc<this.PESC||X.selo!==null)return false;const a=this.ameaca(X,this.visto(O));return a.v+(1-n)*(rnd()*4-2.5)>(X.pesc>3?1.2:2.2)?this.montaEscudo(X,a.e):false},
 monta(X,tipo){if(X.pecas<this.PECAS)return false;X.pecas-=this.PECAS;X.arma=tipo;return true},
 // o computador escolhe o cajado: perfurante contra quem investiu em defesa
 montaSo(X,O,rnd=Math.random){if(X.arma||X.pecas<this.PECAS)return false;return this.monta(X,this.visto(O).def.reduce((a,b)=>a+b,0)>=9?'perfurante':['vampiro','mercenario','veneno','cacador'][Math.floor(rnd()*(X.level<4?4:3))])},
 // compras do computador entre as cartas da mesa: começa pela que mais vale o preço
 compras(X,O,cs,rod,n,prox){const o=[],Y={...X};cs.map((c,i)=>({c,i,r:this.valor(X,this.visto(O),c,rod).v/c.v})).sort((a,b)=>b.r-a.r).forEach(({c,i})=>{const m=this.quer(Y,O,c,rod,n,prox);if(m){o.push({...m,i});Y.ouro-=c.v}});return o},
 // melhor resposta a uma magia conhecida
 responde(v,b,A,B){let m=-99,e=0;for(let a=0;a<4;a++){const r=this.choque(v,a,b,A,B),x=r.ele-r.eu;if(x>m){m=x;e=a}}return e},
 // escolha do computador, feita sem ver a jogada: mistura equilibrada (n alto) ou o óbvio, o elemento forte (n baixo). Pode repetir elemento. hist: magias já lançadas pelo outro; se ele abusa de uma, tenta responder.
 pensa(vals,A,B,n,hist=[],rnd=Math.random){const u=hist.slice(-6),q=[0,1,2,3].map(e=>u.filter(x=>x===e).length),top=q.indexOf(Math.max(...q)),vicio=u.length>=6&&q[top]>=4;const bon=(X,e)=>this.mestre(X,e)?3:0;
  const W0=this.palpite(A,B),alto=Math.max(...vals);return vals.map(v=>{const W=v===alto?W0:W0.map(x=>x*.2);if(vicio&&rnd()<.4*n)return(top+3)%4;if(rnd()>n){const w=A.atk.map(x=>x+rnd()*4);return w.indexOf(Math.max(...w))}
   const D=[0,1,2,3].map(a=>[0,1,2,3].map(b=>{const r=this.choque(v,a,b,A,B);return r.ele*(1-W[a])-r.eu+(r.g==='eu'?bon(A,a)*(1-W[a]):r.g?-bon(B,b):0)})),L=[0,0,0,0],C=[0,0,0,0],cp=[0,0,0,0],T=500;let i=Math.floor(rnd()*4);
   for(let t=0;t<T;t++){cp[i]++;for(let j=0;j<4;j++)C[j]+=D[i][j];const q=C.indexOf(Math.min(...C));for(let x=0;x<4;x++)L[x]+=D[x][q];i=L.indexOf(Math.max(...L))}
   let r=rnd()*T;for(let x=0;x<4;x++){r-=cp[x];if(r<0)return x}return 0})}};
if(typeof module!=='undefined')module.exports=Magos;
