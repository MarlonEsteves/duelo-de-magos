// Duelo de magos: regras puras. 0 água > 1 fogo > 2 ar > 3 terra > 0 água. Dados e cartas são os mesmos para os dois.
const Magos={IA0:{at:1,foc:0,lc:12,pc:1.5,sob:1,dw:.75,dab:2,pec:2.4,pn:.9,up:2.2,cur:.21,esc:.21,ref:.32,pri:1.4,sel:.6,lim:.85,lr:.6,min:3.6,rs:25,ra:12,cm:2,cv:2,sv:20,xp:5,fe:.9,mon:0,md:0,ler:0,caj:null,cam:null},
 // pesos do rival difícil, achados jogando milhares de partidas
 IAD:{"at":1.511,"foc":0.219,"lc":15.808,"pc":0.962,"sob":0.975,"dw":0.807,"dab":1.688,"pec":0.734,"pn":1.26,"up":3.194,"cur":0.217,"esc":0.23,"ref":0.473,"pri":0.843,"sel":0.518,"lim":0.542,"lr":0.309,"min":4.211,"rs":32.859,"ra":13.965,"cm":0.772,"cv":2.022,"sv":23.246,"xp":5.407,"fe":0.987,"mon":0.673,"md":0.699,"ler":0.8,"caj":{"vampiro":0.63,"mercenario":1.67,"perfurante":1.89,"veneno":0.46,"cacador":1.46,"critico":0.62},"cam":{"feiticeiro":-0.5,"druida":-0.23,"guardiao":1.9,"arcanista":-0.1}},
 w(X){return X.ia||this.IA0},
 NOME:['Água','Fogo','Ar','Terra'],TITULO:['','Aprendiz','Especialista','Mestre','Mago'],EXTRA:2,PECAS:4,VOLTA:2,NPECAS:32,NCRI:2,ABS:1,ABV:3,DW:.75,VPECA:5,CAJADOS:['vampiro','mercenario','perfurante','veneno','cacador','critico'],NLMAX:3,VLOJA:10,VTRANS:20,TROCAC:2,FORJA:[0,20,40],FCAJ:{vampiro:[.75,1,1.5],mercenario:[8,12,16],perfurante:[1,2,3],veneno:[4,6,8],cacador:[1.5,1.75,2],critico:[1.5,2,2.25]},DUELM:[1,2,2],MAXC:3,CINT:1,CLV:1,CURA1:10,CURA2:20,CAMINHOS:['feiticeiro','druida','guardiao','arcanista'],LVCAM:3,FEIA:5,FEIV:10,DRU:3,GUA:2,ARC:6,FEIN:3,NVC:[1,3,4,5],VREFL:20,NREFL:3,PRIMO:10,VPRIMO:10,NPRIMO:3,PESC:2,NESC:20,VIDA:200,OURO:20,RENDA:10,
 RIVAIS:[{nome:'Rival fácil',n:.05},{nome:'Rival médio',n:.45},{nome:'Rival difícil',n:1}],
 // va/vd: o que o outro já viu em luta (null = nunca viu). pend: cartas compradas cujo elemento ele ainda não sabe
 mago(){return{vida:this.VIDA,max:this.VIDA,atk:[0,0,0,0],def:[0,0,0,0],solto:[0,0,0,0],nv:[0,0,0,0],nc:[0,0,0,0],vn:[0,0,0,0],va:[null,null,null,null],vd:[0,0,0,0],pend:[],ouro:this.OURO,renda:this.RENDA,queima:0,pedra:false,escudo:false,primo:false,primos:0,refl:false,bag:{refl:0,escudo:0,olho:0,trans:0},cam:null,selo:null,seloOn:false,arma:null,nl:0,pecas:0,pesc:0,xp:0,level:1,cargas:[],pocoes:[],veneno:0,ve:false}},
 // carta: ops=[[elemento,cristais],...], mina=ouro a mais em toda rodada, cura=vida, escudo=metade do dano na rodada, primo=escudo primordial (bloqueia todo ataque que tiraria mais de PRIMO de vida, só na rodada em que é ativado; compra-se antes e guarda-se em primos; o outro vê que existe, não quando foi ativado), olho=vê a magia do dado mais alto, peca=peça de cajado. pesc=peça de escudo: com 2 se monta um escudo elemental (selo: elimina o maior ataque de um elemento entre os três dados, só nesta rodada; o outro vê que há escudo, não o elemento). Com 4 peças se monta um cajado, só um por vez: vampiro (vencer cura parte do dano), veneno, mercenario (vencer rouba ouro), perfurante (ignora a defesa), cacador (mais dano em monstros), critico = cajado assassino (dado 6 multiplica o dano por CRIT; a carga solta e a tempestade não contam como 6)
 baralho(rnd=Math.random){const c=[];for(let k=0;k<4*this.NCRI;k++){const e=k%4;for(const[d,p,q,v]of[[1,5,4,20],[2,5,4,20],[3,4,3,15]])c.push({ops:[[e,p],[(e+d)%4,q]],v});c.push({ops:[[e,2]],v:10},{ops:[[e,8]],v:30})}for(let i=0;i<4;i++)c.push({mina:5,v:15},{cura:this.CURA1,v:10});for(let i=0;i<2;i++)for(let i=0;i<this.NPECAS;i++)c.push({peca:true,v:this.VPECA});for(let i=0;i<this.NREFL;i++)c.push({refl:true,v:this.VREFL});for(let i=0;i<this.NPRIMO;i++)c.push({primo:true,v:this.VPRIMO});for(let i=0;i<this.NESC;i++)c.push({pesc:true,v:this.VPECA});for(let i=0;i<3;i++)c.push({cura:this.CURA2,v:20},{escudo:true,v:15},{trans:true,v:this.VTRANS});
  for(let i=c.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[c[i],c[j]]=[c[j],c[i]]}return c},
 compra(X,c,op,onde){if(X.ouro<c.v)return false;X.ouro-=c.v;if(c.mina)X.renda+=c.mina;else if(c.cura)X.pocoes.push(c.cura);else if(c.escudo)X.bag.escudo++;else if(c.primo)X.primos++;else if(c.refl)X.bag.refl++;else if(c.olho)X.bag.olho++;else if(c.trans)X.bag.trans++;else if(c.peca)X.pecas++;else if(c.pesc)X.pesc++;else{const[e,p]=c.ops[op];X[onde][e]+=p;X.nc[e]++;X.nv[e]=Math.max(X.nv[e],this.NVC.filter(n=>X.nc[e]>=n).length);X.pend.push(c.ops)}return true},
 // o que o outro supõe de X: o que viu na luta, mais as compras escondidas divididas entre as possibilidades
 visto(X){const a=X.va.map(v=>v||0),d=[...X.vd];const fa=X.atk.indexOf(Math.max(...X.atk)),fm=this.manto(X);for(const o of X.pend){const q=o.find(z=>z[0]===fa&&X.atk[fa]>0),w=o.find(z=>z[0]===fm);if(q){a[fa]+=q[1];continue}if(w){d[fm]+=w[1];continue}for(const[e,p]of o){a[e]+=p/o.length*.65;d[e]+=p/o.length*.35}}return{...X,atk:a,def:d,nv:X.vn,selo:null,temSelo:X.selo!==null,primo:false,primos:this.tem(X),refl:false,escudo:false}},
 // chance de o escudo elemental do outro (O) segurar cada elemento meu: o palpite é o meu elemento mais forte
 palpite(X,O){if(O.selo===null&&!O.temSelo)return[0,0,0,0];const t=X.atk.indexOf(Math.max(...X.atk));return[0,1,2,3].map(e=>e===t?.7:.1)},
 mostra(X,e,t){X[t==='atk'?'va':'vd'][e]=X[t][e];X.vn[e]=X.nv[e];X.pend=X.pend.filter(o=>!o.some(z=>z[0]===e))},
 valor(X,O,c,rod){const w=this.w(X);if(c.mina)return{v:Math.max(0,(7-rod)*c.mina/w.min),op:0,onde:'atk'};if(!c.ops){const am=5+1.5*Math.max(...O.atk);return{op:0,v:c.pesc?(X.pesc<4?this.ameaca(X,O).v*(X.pesc%2?w.sel:w.sel*.67):.1):c.peca?(X.arma?(X.nl<this.NLMAX&&X.pecas<this.PECAS?w.up:.2):rod>6&&X.pecas<2||rod>8&&X.pecas<3?.4:w.pec+X.pecas*w.pn):c.cura?Math.min(X.max-X.vida,c.cura)*w.cur*(X.vida<20?1.4:1):c.escudo?(X.bag.escudo?.3:Math.min(6,am*w.esc)):c.refl?(X.bag.refl?.3:Math.min(8,am*w.ref)):c.primo?(X.primos?.3:Math.min(5,w.pri+O.cargas.length*.9+this.barrado(X,O)*.1)):c.trans?(X.bag.trans?.2:this.presa(X,O)?5.5:Math.max(...X.atk)>9?2.6:.8):X.bag.olho?.3:Math.min(5,(4+Math.max(...X.atk))*.28)}}let b={v:-1};c.ops.forEach(([e,p],op)=>{const mo=X.mon==null?0:(e===(X.mon+3)%4?w.mon*p*.1:0),sobe=w.sob*[.3,1.6,2.2,3,0][X.nv[e]]/Math.max(1,(this.NVC[X.nv[e]]||0)-X.nc[e]),a=w.at*p+sobe+mo+w.foc*X.atk[e]*.1-(X.atk[e]>w.lc?w.pc:0),d=sobe+.35*p+(this.ABS&&(this.manto(X)<0||this.manto(X)===e)&&e===O.atk.indexOf(Math.max(...O.atk))&&O.atk[e]>0?X.def[e]?w.dab*.4:w.dab:0)+(X.mon===e?w.md:0)+w.dw*Math.min(p,Math.max(0,O.atk[e]-X.def[e]));if(a>b.v)b={v:a,op,onde:'atk'};if(d>b.v)b={v:d,op,onde:'def'}});return b},
 // compra do computador: vale o preço? A carta serve para os dois, cada um decide por si. prox = preço da próxima, que os dois veem
 quer(X,O,c,rod,n,prox=0,rnd=Math.random){if(X.ouro<c.v)return null;const V=this.visto(O),m=this.valor(X,V,c,rod),x=m.v+(1-n)*(rnd()*7-4.5);if(c.ops&&rnd()>n+.25){m.op=Math.floor(rnd()*c.ops.length);m.onde=rnd()<.5?'atk':'def'}return x>=c.v/4*(X.ouro>=40?this.w(X).lr:prox>c.v&&X.ouro-c.v+X.renda<prox?this.w(X).lim+.3:this.w(X).lim)?m:null},
 // nível de um elemento: sobe com 1, 3, 4 e 5 cartas dele (NVC). 2: +2 de dano. 3: efeito do elemento. 4: dano cheio mesmo sem vencer
 forca(X,e){return X.atk[e]+(X.nv[e]>1?this.EXTRA:0)},
 // cada level acima do 1 soma LVD em todo dado que o mago lança
 dado(X){return(X.level-1)*this.LVD},
 // força do cajado no nível dele (1 a 3). Mercenário e perfurante também somam dano contra o outro mago
 fc(X,l=X.nl){return this.FCAJ[X.arma][l-1]},
 extra(A){return A.arma==='mercenario'?this.DUELM[A.nl-1]:A.arma==='perfurante'?this.fc(A):0},
 golpe(v,e,A,B){return Math.max(1,v+this.extra(A)+this.dado(A)+this.forca(A,e)-(A.arma==='perfurante'?0:B.def[e])-(B.cam==='guardiao'?this.GUA:0))},
 // golpe de um dado com a carga c somada; bon = bônus da tempestade já incluído em v
 seis(v,A){return A.arma==='critico'&&v-(A.bon||0)===6},
 bate(v,c,e,A,B){return this.golpe(v+c,e,A,B)+(this.seis(v,A)?Math.round(this.golpe(v,e,A,B)*(this.fc(A)-1)):0)},
 // ninguém venceu: metade do golpe; com CINT a carga entra inteira
 // perdeu no elemento: metade do que causaria se ninguém vencesse. No desempate (fin) não causa nada, para haver um vencedor
 fraco(v,c,e,A,B){return A.fin?0:Math.ceil(this.meio(v,c,e,A,B)/2)},
 meio(v,c,e,A,B){const t=this.bate(v,c,e,A,B),s=this.CINT?this.bate(v,0,e,A,B):t;return Math.ceil(s/(A.nv[e]>3?1:2))+t-s},
 // manto: o elemento com mais cristais na defesa (-1 = sem manto). Golpe desse elemento, além de vir mais fraco, vira uma carga de quem veste: guarda o dado, até MAXC. O perfurante passa por ele
 manto(X){const m=Math.max(...X.def);return m>0?X.def.indexOf(m):-1},
 mestre(A,e){return A.nv[e]>=3},
 // ataque carregado: a "magia" 4 pula o ataque e guarda aquele dado (até MAXC) para as próximas lutas. Soltar gasta todos num ataque só: cada um soma o valor do dado mais o aprimoramento do elemento lançado
 bebe(X){if(!X.pocoes.length)return 0;const c=X.pocoes.shift(),g=Math.min(c,X.max-X.vida);X.vida+=g;return g},
 bebeSo(X){let g=0;while(X.pocoes.length&&X.max-X.vida>=X.pocoes[0])g+=this.bebe(X);return g},
 guarda(X,mags,vals){X.cargas=[...X.cargas,...vals.filter((v,i)=>mags[i]===4)].slice(0,this.MAXC)},
 carga(X,e){return e<4?X.cargas.reduce((a,v)=>a+v+this.forca(X,e)+this.CLV*this.dado(X)+(X.cam==='arcanista'?this.ARC:0),0):0},
 gasta(X,e){const c=this.carga(X,e);X.cargas=[];return c},
 // o computador decide se pula um ataque para carregar e em qual solta as cargas (s=-1: guarda). mo=monstro, ou null contra o outro mago
 especial(X,O,vals,mags,mo,rod,n,rnd=Math.random){const m=[...mags],nc=X.cargas.length,c=e=>this.carga(X,e),ord=vals.map((v,i)=>i).sort((a,b)=>vals[a]-vals[b]);let s=-1;
  if(rnd()>n+.35){if(nc<this.MAXC&&rnd()<.25)m[ord[0]]=4;if(nc&&rnd()<.4)s=ord[2];return{m,s}}
  if(mo){const d=vals.map((v,i)=>this.caca(v,m[i],mo.el,X,1,0).dano),t=d.reduce((a,b)=>a+b,0),k=vals.map((v,i)=>nc?this.caca(v,m[i],mo.el,X,1,c(m[i])).dano-d[i]:0),j=k.indexOf(Math.max(...k));
   if(t<mo.vida&&nc&&t+k[j]>=mo.vida)s=j;else if(nc<this.MAXC&&X.vida>30){const w=d.indexOf(Math.min(...d));if(t-d[w]>=mo.vida)m[w]=4}return{m,s}}
  const h=ord[2],V=this.visto(O),mata=O.vida<=this.bate(vals[h],c(m[h]),m[h],X,V);if(nc&&!((O.refl||O.bag.refl)&&rnd()<.4+n*.25)&&!(this.tem(O)&&rnd()<.5)&&!(O.selo!==null&&this.palpite(X,O)[m[h]]>.5)&&(mata||nc===this.MAXC||X.vida<this.w(X).sv||(!this.temMonstro(rod+1)&&nc>1)))s=h;
  else if(nc<this.MAXC&&X.vida>this.pior(vals[ord[0]],X,O)*this.w(X).cv&&vals[ord[0]]-this.bonus(rod)<=this.w(X).cm)m[ord[0]]=4;return{m,s}},
 // o pior golpe que X pode levar se pular o dado v: o que já se viu do outro, com as cargas dele
 pior(v,X,O){const V=this.visto(O);return Math.max(...[0,1,2,3].map(e=>this.bate(v,this.carga(V,e),e,V,X)).map(d=>X.primo&&d>this.PRIMO?0:d))},
 // um dado: devolve o dano de cada um e quem teve vantagem
 choque(v,a,b,A,B,ca=0,cb=0){const r=this.choque1(v,a,b,A,B,ca,cb);if(a<4&&B.seloOn&&B.selo===a){r.ele=0;r.bEle=true;if(r.g==='eu')r.g=null}if(b<4&&A.seloOn&&A.selo===b){r.eu=0;r.bEu=true;if(r.g==='ele')r.g=null}
  for(const[k,X,g]of[['eu',A,'ele'],['ele',B,'eu']]){const d=X.escudo?Math.ceil(r[k]/2):r[k];if(X.primo&&d>this.PRIMO){r['p'+k]=d;r[k]=0;if(r.g===g)r.g=null}}
  return r},
 // escudos primordiais à vista do outro: guardados mais o ativado, sem dizer qual
 tem(X){return X.primos+(X.primo?1:0)},
 ativa(X){if(!X.primos||X.primo)return false;X.primos--;X.primo=true;return true},
 // bag: refletor, barreira e luneta ficam guardados até o mago usar, antes dos dados. O outro vê o que há na bag, não o que foi ativado
 podeUsar(X,k){if(k==='trans')return X.bag.trans>0&&X.atk.some(a=>a>0&&this.custoT(a)<=X.ouro);return k==='primo'?X.primos>0&&!X.primo:X.bag[k]>0&&!X[k==='olho'?'ve':k]},
 custoT(n){return n*this.TROCAC},
 // o elemento forte de X está preso no manto que ele já viu em O
 presa(X,O){const e=X.atk.indexOf(Math.max(...X.atk));return X.atk[e]>=6&&this.manto(O)===e&&O.def[e]>=3},
 transmuta(X,a,b){const n=X.atk[a];if(a===b||n<1||X.bag.trans<1||X.ouro<this.custoT(n))return 0;X.ouro-=this.custoT(n);X.bag.trans--;X.atk[a]=0;X.atk[b]+=n;return n},
 // o computador só usa quando está preso no manto do outro, e vai para o elemento em que já é mais forte
 transSo(X,O,n=1,rnd=Math.random){const V=this.visto(O);if(!X.bag.trans||!this.presa(X,V)||rnd()>.3+n*.7)return null;const a=X.atk.indexOf(Math.max(...X.atk)),b=[0,1,2,3].filter(e=>e!==a).sort((p,q)=>X.atk[q]+X.nv[q]*2-V.def[q]-X.atk[p]-X.nv[p]*2+V.def[p])[0],k=this.transmuta(X,a,b);return k?[a,b,k]:null},
 usa(X,k){if(!this.podeUsar(X,k))return false;if(k==='primo')return this.ativa(X);X.bag[k]--;X[k==='olho'?'ve':k]=true;return true},
 usaSo(X,O,n,rnd=Math.random){const q=O.cargas.length,p=(q>1?.8:q?.45:.2)+(X.vida<30?.4:0);this.usa(X,'olho');if(X.primo)return;if(X.bag.refl&&rnd()<p*(.5+n/2))this.usa(X,'refl');else if(X.bag.escudo&&rnd()<p*(.5+n/2)+.1)this.usa(X,'escudo')},
 // o computador ativa quando o que já viu do outro permite um golpe explosivo carregado
 ativaSo(X,O,n,rnd=Math.random){if(!X.primos||X.primo)return false;const V=this.visto(O),e=V.atk.indexOf(Math.max(...V.atk)),g=O.cargas.length?this.carga(V,e)+4:0;return g>this.PRIMO&&rnd()<.35+n*.3+(O.cargas.length===this.MAXC?.2:0)&&this.ativa(X)},
 // quanto o escudo primordial deve segurar numa rodada, pelo que X já viu de O
 barrado(X,O){const e=O.atk.indexOf(Math.max(...O.atk)),c=this.carga(O,e);let t=0;for(let f=1;f<7;f++){const g=this.golpe(f,e,O,X),h=Math.ceil(g/2);t+=(.3*(g>this.PRIMO?g:0)+.45*(h>this.PRIMO?h:0))/2}return t+(c>this.PRIMO?c*.5:0)},
 // em qual dado o escudo de X age: o maior ataque de O com aquele elemento (-1 = nenhum). so = dado em que O solta as cargas
 alvo(X,O,vals,mx,mo,so=-1){let k=-1,m=0;if(X.selo!==null)vals.forEach((v,i)=>{if(mo[i]!==X.selo)return;const d=this.choque1(v,mx[i],mo[i],X,O,0,so===i?this.carga(O,mo[i]):0).eu;if(d>m){m=d;k=i}});return k},
 choque1(v,a,b,A,B,ca=0,cb=0){if(a===4||b===4)return{eu:b===4?0:this.bate(v,cb,b,B,A),ele:a===4?0:this.bate(v,ca,a,A,B),g:null};if(b===(a+1)%4)return{eu:this.fraco(v,cb,b,B,A),ele:this.bate(v,ca,a,A,B),g:'eu'};if(a===(b+1)%4)return{eu:this.bate(v,cb,b,B,A),ele:this.fraco(v,ca,a,A,B),g:'ele'};
  return{eu:this.meio(v,cb,b,B,A),ele:this.meio(v,ca,a,A,B),g:null}},
 aplica(v,a,b,A,B,ca=0,cb=0){const r=this.choque(v,a,b,A,B,ca,cb);
  for(const[k,X]of[['eu',A],['ele',B]])if(r[k]&&X.escudo){r[k]=Math.ceil(r[k]/2);r['bar_'+k]=true}
  // escudo refletor: metade do golpe volta para quem atacou
  let ve=0,vl=0;if(A.refl&&r.eu>1){vl=Math.floor(r.eu/2);r.eu-=vl}if(B.refl&&r.ele>1){ve=Math.floor(r.ele/2);r.ele-=ve}
  for(const[k,X]of[['eu',A],['ele',B]])if(r[k]&&X.pedra){r[k]=Math.ceil(r[k]/2);X.pedra=false;r['pedra_'+k]=true}
  if(r.eu){this.mostra(B,b,'atk');this.mostra(A,b,'def')}if(r.ele){this.mostra(A,a,'atk');this.mostra(B,a,'def')}
  r.abs={eu:false,ele:false};for(const[k,X,Y,e,cc]of[['eu',A,B,b,ca],['ele',B,A,a,cb]])if(this.ABS&&r[k]>0&&e<4&&this.manto(X)===e&&Y.arma!=='perfurante'&&X.cargas.length<this.MAXC){X.cargas=[...X.cargas,v];r.abs[k]=true}
  A.vida=Math.max(0,A.vida-r.eu-ve);B.vida=Math.max(0,B.vida-r.ele-vl);r.volta={eu:ve,ele:vl};
  if(r.g){const q=r.g==='eu'?'ele':'eu',[Z,W]=r.g==='eu'?[A,B]:[B,A];if(Z.arma==='vampiro'&&Z.vida){r.roubo=Math.min(Z.max-Z.vida,Math.ceil(r[q]*this.fc(Z)));Z.vida+=r.roubo}if(Z.arma==='mercenario'){r.ouro=Math.min(this.fc(Z),W.ouro);W.ouro-=r.ouro;Z.ouro+=r.ouro}if(Z.arma==='veneno'&&W.vida){W.veneno=3;W.vf=this.fc(Z);r.veneno=true}}
  if(r.g){const[X,Y,e]=r.g==='eu'?[A,B,a]:[B,A,b];if(this.mestre(X,e)&&Y.vida>0){r.efeito=e;if(e===0){r.cura=Math.min(3,X.max-X.vida);X.vida+=r.cura}if(e===1)Y.queima+=3;if(e===2)X.ve=true;if(e===3)X.pedra=true}}
  return r},
 // tempestade: da rodada 21 em diante todos os dados ganham um bônus crescente, igual para os dois, para a luta sempre acabar
 bonus(rod){return Math.max(0,rod-20)*2},
 // monstros a partir da rodada 5, uma sim, uma não. Uma rodada antes, cada mago escolhe o elemento do monstro que o outro vai enfrentar; o nível, cada um escolhe o seu, na hora da luta
 // os três têm a mesma força. Todos dão OUROM de ouro e XPM de experiência; cada um soma o seu prêmio (tipo), que cai conforme os ataques usados: até 3, 4 ou 5, 6 ou mais
 OUROM:10,XPM:6,BICHOS:[{nome:'Lobo',nivel:1,tipo:'cri',t:[4,3,1]},{nome:'Orc',nivel:2,tipo:'ouro',t:[45,35,15]},{nome:'Dragão',nivel:3,tipo:'xp',t:[7,4,1]}].map(b=>({...b,dano:2,v0:9,v1:4.3})),
 faixa(h){return h<=3?0:h<=5?1:2},
 temMonstro(rod){return rod>4&&rod%2===1},
 monstro(k,el,rod){const b=this.BICHOS[k],vida=Math.round(b.v0+b.v1*rod);return{...b,el,vida,max:vida,h:0}},
 // sorte dos três golpes (1 a 6), igual para os dois; soma ao dano do monstro
 golpes(rnd=Math.random){return[0,1,2].map(()=>1+Math.floor(rnd()*6))},
 // um dado contra o monstro (m = elemento dele, f = força do golpe). Vencer dobra o dano e corta a ferida; perder corta o dano e dobra a ferida
 caca(v,e,m,X,f,c=0){const r=this.caca1(v,e,m,X,f);if(e<4)r.dano=Math.ceil((r.dano*(X.arma==='critico'&&v===6?this.fc(X):1)+c)*(X.arma==='cacador'?this.fc(X):1));return r},
 // a carga (c) entra inteira, sem dobrar com a vantagem
 caca1(v,e,m,X,f){const g=Math.max(1,f-X.def[m]);if(e===4)return{dano:0,leva:g};const d=v+this.dado(X)+this.forca(X,e);return m===(e+1)%4?{dano:d*2,leva:Math.ceil(g/2)}:e===(m+1)%4?{dano:Math.floor(d/2),leva:g*2}:{dano:d,leva:g}},
 vale(v,e,X,mo){const r=this.caca(v,e,mo.el,X,mo.dano+3.5);return r.dano-(X.vida<15?1.2:.5)*r.leva},
 cacador(vals,X,mo,n,rnd=Math.random){return vals.map(v=>{const w=[0,1,2,3].map(e=>this.vale(v,e,X,mo)+(1-n)*rnd()*9);return w.indexOf(Math.max(...w))})},
 // a luta vai até o monstro cair ou o mago fugir. mo.h = ataques já usados. Fugiu: até metade do ouro básico, conforme o dano
 premio(mo){const g={ouro:this.OUROM,xp:this.XPM,cri:0};if(mo.vida>0)return{ouro:Math.floor(g.ouro/2*(1-mo.vida/mo.max)),xp:0,cri:0};g[mo.tipo]+=mo.t[this.faixa(mo.h)];return g},
 // os cristais são do elemento do monstro. onde = 'solto' (quem joga distribui) ou 'atk' (computador)
 recebe(X,g,el,onde){X.ouro+=g.ouro;if(g.cri){X[onde][el]+=g.cri;X.pend.push([[el,g.cri]])}return this.ganhaXp(X,g.xp)},
 // experiência: a cada XPL, um level (até 5). Cada level dá +20 de vida e +1 em cada dado lançado, já curada
 XPL:12,LEVELMAX:5,VIDAL:20,LVD:1,
 ganhaXp(X,x){X.xp+=x;let n=0;while(X.level<this.LEVELMAX&&X.xp>=this.XPL*X.level){X.level++;X.max+=this.VIDAL;X.vida+=this.VIDAL;n++}return n},
 // o computador escolhe o elemento do monstro do outro só pelo que já viu dele
 solta(O,rod,n,rnd=Math.random){const V=this.visto(O),w=[0,1,2,3].map(el=>{const mo=this.monstro(1,el,rod);return Math.max(...[0,1,2,3].map(e=>this.vale(3.5,e,V,mo)))+(V.atk[el]>0&&V.atk[el]===Math.max(...V.atk)?3*n:0)+(1-n)*rnd()*12+rnd()*.1});return w.indexOf(Math.min(...w))},
 // e qual dos três prêmios buscar, pelo que falta a ele e por quantos ataques vai precisar
 // quanto ainda custa em vida derrotar o monstro (contas pela média)
 custo(X,mo){const b=this.cacador([3.5],X,mo,1)[0],c=this.caca(3.5,b,mo.el,X,mo.dano+3.5);return c.leva*Math.max(0,Math.ceil((mo.vida-this.carga(X,b))/c.dano)-1)},
 lucro(X,mo){const c=this.custo(X,mo);if(c>X.vida*.75)return 1.5-X.vida*.6;const b=this.cacador([3.5],X,mo,1)[0],d=this.caca(3.5,b,mo.el,X,mo.dano+3.5).dano,p=mo.t[this.faixa(mo.h+Math.max(1,Math.ceil((mo.vida-this.carga(X,b))/d)))],falta=Math.max(0,this.XPL*(this.LEVELMAX-1)-X.xp),xp=this.w(X).xp*.5,bom=mo.tipo==='ouro'?p*.37*(X.ouro>60?.7:1.05):mo.tipo==='cri'?p*4.2*(X.atk[mo.el]===Math.max(...X.atk)?1.3:X.atk[(mo.el+1)%4]>0?.9:1):Math.min(p,Math.max(0,falta-this.XPM))*xp;return 4+Math.min(this.XPM,falta)*xp+bom-c*(X.vida<25?1.8:this.w(X).fe)},
 nivel(X,el,rod,n,rnd=Math.random){const w=[0,1,2].map(k=>this.lucro(X,this.monstro(k,el,rod))+(1-n)*rnd()*14);return w.indexOf(Math.max(...w))},
 // acabaram os três dados e o monstro está vivo: o computador continua (true) ou foge. Fugir é sempre decisão do mago, nunca obrigatório
 // o próximo golpe pode matar? (só se este ataque não derrubar o monstro antes)
 risco(v,e,X,mo,c=0){const r=this.caca(v,e,mo.el,X,mo.dano+6,c);return r.dano<mo.vida&&r.leva>=X.vida},
 segue(X,mo,n,rnd=Math.random){return X.vida>1&&this.lucro(X,mo)+(1-n)*(rnd()*16-8)>this.premio(mo).ouro*.4},
 // fim da rodada: queimadura e veneno (3 rodadas)
 // caminhos: ao chegar ao level LVCAM cada mago escolhe um, uma vez só, e o outro vê qual (menos o elemento do feiticeiro)
 // desempate: um dado só, sem proteções da rodada, para sempre haver um vencedor
 desempate(A,B){for(const X of[A,B]){X.fin=true;X.vida=1;X.escudo=X.primo=X.refl=X.seloOn=false;X.selo=null}},
 podeCam(X){return!X.cam&&X.level>=this.LVCAM},
 segueCam(X,cam,e){X.cam=cam;if(cam==='feiticeiro'){X.max-=this.FEIV;X.vida=Math.max(1,Math.min(X.max,X.vida-this.FEIV));X.atk[e]+=this.FEIA;X.nv[e]=Math.max(X.nv[e],this.FEIN);X.pend.push([[0,this.FEIA],[1,this.FEIA],[2,this.FEIA],[3,this.FEIA]])}},
 camSo(X,O,n,rnd=Math.random){const w={feiticeiro:X.vida<30?0:1,druida:X.vida<X.max-15?1.2:.8,guardiao:1,arcanista:X.cargas.length>1?1.4:.7},k=Object.keys(w),q=this.w(X).cam;if(q)for(const x of k)w[x]=w[x]>0?Math.exp(q[x]*2):0;let t=rnd()*k.reduce((a,c)=>a+w[c],0),c=k[0];for(const x of k){c=x;t-=w[x];if(t<0)break}this.segueCam(X,c,X.atk.indexOf(Math.max(...X.atk)));return c},
 fimRodada(X){const q=X.queima,v=X.veneno?X.vf:0;X.queima=0;if(v)X.veneno--;X.escudo=false;X.primo=false;X.refl=false;X.selo=null;X.seloOn=false;X.vida=Math.max(0,X.vida-q-v);const d=X.cam==='druida'&&X.vida?Math.min(this.DRU,X.max-X.vida):0;X.vida+=d;return{q,v,d}},
 // quanto um escudo elemental valeria agora para X, e de qual elemento
 ameaca(X,O){const f=[0,1,2,3].map(e=>Math.max(0,3.5+this.dado(O)+this.forca(O,e)-X.def[e])),t=f.indexOf(Math.max(...f)),so=O.atk.reduce((a,b)=>a+b,0);return{e:t,v:f[t]*.25*(O.atk[t]+1)/(so+1)+O.cargas.length*.4}},
 montaEscudo(X,e){if(X.pesc<this.PESC||X.selo!==null)return false;X.pesc-=this.PESC;X.selo=e;return true},
 escudaSo(X,O,n,rnd=Math.random){if(X.pesc<this.PESC||X.selo!==null)return false;const a=this.ameaca(X,this.visto(O));return a.v+(1-n)*(rnd()*4-2.5)>(X.pesc>3?1.2:2.2)?this.montaEscudo(X,a.e):false},
 // desmontar devolve VOLTA peças por nível, a metade. Montar outro por cima também, porque o antigo é desmontado
 volta(X){return X.arma?this.VOLTA*X.nl:0},
 desmonta(X){if(!X.arma)return false;X.pecas+=this.volta(X);X.arma=null;X.nl=0;return true},
 // peças ficam sempre à venda na loja por VLOJA, quantas o mago quiser. Mais PECAS peças e o ouro da forja sobem o cajado um nível, até NLMAX
 loja(X){if(X.ouro<this.VLOJA)return false;X.ouro-=this.VLOJA;X.pecas++;return true},
 forja(X){return this.FORJA[X.nl]},
 podeSubir(X){return!!X.arma&&X.nl<this.NLMAX&&X.pecas>=this.PECAS&&X.ouro>=this.forja(X)},
 sobe(X){if(!this.podeSubir(X))return false;X.ouro-=this.forja(X);X.pecas-=this.PECAS;X.nl++;return true},
 // o computador compra peças com o ouro que sobra, guardando uma reserva
 lojaSo(X,n,rnd=Math.random){let k=0;const falta=()=>X.arma?X.nl<this.NLMAX?this.PECAS-X.pecas:0:this.PECAS-X.pecas,res=X.arma?this.w(X).rs:this.w(X).ra;while(falta()>0&&X.ouro-this.VLOJA>=res&&rnd()<.4+n*.6){this.loja(X);k++}return k},
 // o computador só desmonta se já puder montar outro na hora e a defesa que viu pedir o perfurante
 desmontaSo(X,O){return!!X.arma&&X.arma!=='perfurante'&&X.pecas+this.volta(X)>=this.PECAS&&this.visto(O).def.reduce((a,b)=>a+b,0)>=9&&this.desmonta(X)},
 monta(X,tipo){if(X.arma===tipo)return this.sobe(X);if(X.pecas<this.PECAS)return false;this.desmonta(X);X.pecas-=this.PECAS;X.arma=tipo;X.nl=1;return true},
 // o computador escolhe o cajado: perfurante contra quem investiu em defesa
 montaSo(X,O,rnd=Math.random){if(X.arma||X.pecas<this.PECAS)return false;const q=this.w(X).caj;if(q){const V=this.visto(O),d=V.def.reduce((a,b)=>a+b,0),z={...q,perfurante:q.perfurante+d*.12,cacador:X.level<4?q.cacador:-9},k=Object.keys(z).sort((a,b)=>z[b]-z[a])[0];return this.monta(X,k)}return this.monta(X,this.visto(O).def.reduce((a,b)=>a+b,0)>=9?'perfurante':['vampiro','mercenario','veneno','critico','cacador'][Math.floor(rnd()*(X.level<4?5:4))])},
 // compras do computador entre as cartas da mesa: começa pela que mais vale o preço
 compras(X,O,cs,rod,n,prox){const o=[],Y={...X};cs.map((c,i)=>({c,i,r:this.valor(X,this.visto(O),c,rod).v/c.v})).sort((a,b)=>b.r-a.r).forEach(({c,i})=>{const m=this.quer(Y,O,c,rod,n,prox);if(m){o.push({...m,i});Y.ouro-=c.v}});return o},
 // melhor resposta a uma magia conhecida
 responde(v,b,A,B){let m=-99,e=0;for(let a=0;a<4;a++){const r=this.choque(v,a,b,A,B),x=r.ele-r.eu;if(x>m){m=x;e=a}}return e},
 // escolha do computador, feita sem ver a jogada: mistura equilibrada (n alto) ou o óbvio, o elemento forte (n baixo). Pode repetir elemento. hist: magias já lançadas pelo outro; se ele abusa de uma, tenta responder.
 pensa(vals,A,B,n,hist=[],rnd=Math.random){const u=hist.slice(-6),q=[0,1,2,3].map(e=>u.filter(x=>x===e).length),top=q.indexOf(Math.max(...q)),vicio=u.length>=6&&q[top]>=4;const bon=(X,e)=>this.mestre(X,e)?3:0;
  const ler=this.w(A).ler,hb=ler&&hist.length>3?(()=>{const c=[.6,.6,.6,.6];hist.slice(-15).forEach((e,i,l)=>c[e]+=.5+.5*(i+1)/l.length);const s=c.reduce((a,b)=>a+b);return c.map(x=>x/s)})():null;const W0=this.palpite(A,B),alto=Math.max(...vals);return vals.map(v=>{const W=v===alto?W0:W0.map(x=>x*.2);if(vicio&&rnd()<.4*n)return(top+3)%4;if(rnd()>n){const w=A.atk.map(x=>x+rnd()*4);return w.indexOf(Math.max(...w))}
   const mA=B.arma==='perfurante'||A.cargas.length>=this.MAXC?-1:this.manto(A),mB=A.arma==='perfurante'||B.cargas.length>=this.MAXC?-1:this.manto(B);const D=[0,1,2,3].map(a=>[0,1,2,3].map(b=>{const r=this.choque(v,a,b,A,B);return (r.eu&&b===mA?this.ABV:0)-(r.ele&&a===mB?this.ABV:0)+r.ele*(1-W[a])-r.eu+(r.g==='eu'?bon(A,a)*(1-W[a]):r.g?-bon(B,b):0)})),L=[0,0,0,0],C=[0,0,0,0],cp=[0,0,0,0],cq=[0,0,0,0],T=500;let i=Math.floor(rnd()*4);
   for(let t=0;t<T;t++){cp[i]++;for(let j=0;j<4;j++)C[j]+=D[i][j];const q=C.indexOf(Math.min(...C));cq[q]++;for(let x=0;x<4;x++)L[x]+=D[x][q];i=L.indexOf(Math.max(...L))}
   if(hb){const fuga=hb.reduce((a,x,j)=>a+Math.abs(x-cq[j]/T),0)/2;if(rnd()<ler*Math.min(1,fuga*2)*Math.min(1,hist.length/9)){const y=D.map(l=>l.reduce((a,x,j)=>a+x*(hb[j]*.7+cq[j]/T*.3),0));return y.indexOf(Math.max(...y))}}
   let r=rnd()*T;for(let x=0;x<4;x++){r-=cp[x];if(r<0)return x}return 0})}};
if(typeof module!=='undefined')module.exports=Magos;
