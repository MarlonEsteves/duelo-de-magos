# jornada: na história o mago cresce devagar e leva tudo com ele (nível, vida, cajados, escudos, armadura e bolsa). No duelo livre/PVP nada muda.
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
r(" lugar:{},\n",""" lugar:{},
 // j = a jornada guardada; X.jo aponta para ela durante a luta. nj = nível do mago (1 a NJMAX); X.level é só a força de dado e de classe (1 a 6)
 NJMAX:30,VJ0:150,VJL:12,CUSJ:[5,8,12,18],CUSA:[4,6,9,12,16],MELMAX:5,CAIF:.5,
 xpJ(n){return Math.round(24*(n-1)+4.8*(n-1)*(n-1))},
 vidaJ(n){return this.VJ0+this.VJL*(n-1)},
 grau(n){return Math.min(6,1+Math.floor(n/4))},
 jornada(o={}){const m=(k,v)=>({...v,...(o[k]||{})}),i=(k,v=0)=>Number.isFinite(o[k])?o[k]:v;return{xp:i('xp'),nj:i('nj',1),arma:o.arma||null,caj:m('caj',{}),ped:m('ped',{}),pede:m('pede',{}),bag:m('bag',{escudo:0,refl:0,trans:0}),primos:i('primos'),moedas:i('moedas'),pesc:i('pesc'),pocoes:[...(o.pocoes||[])],arm:i('arm'),parm:i('parm'),mel:m('mel',{escudo:1,refl:1,primo:1})}},
 // o mago entra na fase com o que já conquistou
 veste(j){const X=this.mago();X.jo=j;X.vida=X.max=this.vidaJ(j.nj);X.level=this.grau(j.nj);X.xp=j.xp;X.arma=j.arma;X.nl=j.arma?j.caj[j.arma]:0;X.ped=j.ped;X.pede=j.pede;X.bag={refl:0,escudo:0,trans:0,...j.bag,olho:0};X.primos=j.primos;X.pesc=j.pesc;X.pocoes=[...j.pocoes];return X},
 // o que ficou com ele volta para a jornada
 despe(X){const j=X.jo;j.bag={escudo:X.bag.escudo,refl:X.bag.refl,trans:X.bag.trans};j.primos=X.primos;j.pesc=X.pesc;j.pocoes=[...X.pocoes];return j},
 // o ouro que sobra da fase vira moeda: inteiro na vitória, metade na derrota
 sobraJ(X,g){const m=Math.floor(Math.max(0,X.ouro-this.OURO)*(g?1:.5));X.jo.moedas+=m;X.ouro=0;return m},
 // quem já estava no meio da história entra com o que teria conquistado até ali
 jornadaDe(p,fo){const j=this.jornada({nj:this.NVF[Math.min(19,p)],arm:Math.min(5,Math.floor(p/5))});j.xp=this.xpJ(j.nj);for(let a=0;a<p>>1;a++)j.ped[fo[a]]=(j.ped[fo[a]]||0)+5;return j},
 // melhorias entre as fases: cajado com pedaços dele, armadura com pedaços de armadura, escudo gastando escudos iguais
 custoJ(j,k){return this.CUSJ[j.caj[k]||0]??null},
 podeJ(j,k){const c=this.custoJ(j,k);return c!=null&&(j.ped[k]||0)>=c},
 forjaJ(j,k){if(!this.podeJ(j,k))return false;j.ped[k]-=this.custoJ(j,k);j.caj[k]=(j.caj[k]||0)+1;if(!j.arma)j.arma=k;return true},
 usaJ(j,k){if(!j.caj[k])return false;j.arma=k;return true},
 custoA(j){return this.CUSA[j.arm]??null},
 podeA(j){const c=this.custoA(j);return c!=null&&j.parm>=c},
 melhoraA(j){if(!this.podeA(j))return false;j.parm-=this.custoA(j);j.arm++;return true},
 temE(j,k){return k==='primo'?j.primos:j.bag[k]},
 custoE(j,k){return j.mel[k]<this.MELMAX?j.mel[k]+1:null},
 podeE(j,k){const c=this.custoE(j,k);return c!=null&&this.temE(j,k)>=c},
 melhoraE(j,k){if(!this.podeE(j,k))return false;const c=this.custoE(j,k);if(k==='primo')j.primos-=c;else j.bag[k]-=c;j.mel[k]++;return true},
 // quanto cada escudo faz: Couraça e Revide seguram uma fração do golpe; Primordial barra o que passa do limite
 frac(X,k){return .5+.06*((X.jo?.mel[k]||1)-1)},
 limP(X){return this.PRIMO-((X.jo?.mel.primo||1)-1)},
 corE(d,X){return Math.ceil(d*(1-this.frac(X,'escudo'))-1e-9)},
 volE(d,X){return Math.floor(d*this.frac(X,'refl')+1e-9)},
 // força de cada fase, de 0 a 19 (contando só depois da escola). nv = nível que se espera de quem chega ali
 NVF:[1,2,3,4,5,6,7,8,9,10,11,11,12,13,14,14,15,16,17,17],
 fraF(p,c){const v=this.vidaJ(this.NVF[p]);return{vida:Math.round([40,98,175][c]*(1+.062*p)*(p%8===4||p===12?.88:1)),dano:Math.round([10,19,28][c]*v/100*(.8+.024*p)*(p===16||p===12?.85:1))}},
 feraJ(p,c,el){const f=this.fraF(p,c);return{...this.BICHOS[c],el,vida:f.vida,max:f.vida,dano:f.dano,h:0}},
 // o rival daquela fase: nível, vida, cajado e armadura crescem a cada fase
 RIVJ:{1:{f:1},3:{f:1.2},5:{f:1.05},7:{f:1.3,nl:1},9:{f:1.1,nl:1},11:{f:1.25,nl:1},13:{f:1.25,nl:2},15:{f:1.4,nl:2},17:{f:1.35,nl:3},19:{f:1.55,nl:3}},
 rivalJ(p,rnd=Math.random){const d=this.RIVJ[p],n=this.NVF[p]+(p%4===3?1:0),k=this.CAJADOS.filter(q=>q!=='cacador'&&q!=='furia')[Math.floor(rnd()*6)],j=this.jornada({nj:n,arm:Math.floor(p/5)});j.xp=this.xpJ(n);if(d.nl){j.caj[k]=d.nl;j.arma=k}const X=this.veste(j);X.vida=X.max=Math.round(X.max*d.f);return X},
 // o que a fase muda nos monstros: mais vida e mais ataque; cai = cajado de que caem mais pedaços ali
 poeFase(p,cai){this.lugar={...this.lugar,mv:.8+.05*p,md:Math.floor(p*.45),cai}},
""")
# nível
r(" ganhaXp(X,x){"," ganhaXp(X,x){if(X.jo){const j=X.jo;let n=0;X.xp=j.xp+=x;while(j.nj<this.NJMAX&&j.xp>=this.xpJ(j.nj+1)){j.nj++;n++;X.max+=this.VJL;X.vida+=this.VJL;const g=this.grau(j.nj);if(g>X.level){X.level=g;const v=X.cam==='druida'?this.DRU[g-3]||0:0;X.max+=v;X.vida+=v}}return n}")
# armadura
r("+(B.casca||0))-(B.cam==='guardiao'","+(B.casca||0))-(B.jo?.arm||0)-(B.cam==='guardiao'")
r("const g=Math.max(1,f-this.prot(X,m)+this.fraqueza(X,m));","const g=Math.max(1,f-this.prot(X,m)+this.fraqueza(X,m)-(X.jo?.arm||0));")
r("sofre(X,f){let g=Math.max(1,f-(","sofre(X,f){let g=Math.max(1,f-(X.jo?.arm||0)-(")
# escudos aprimorados
r("if(X.primo&&g>this.PRIMO)","if(X.primo&&g>this.limP(X))");r("if(X.escudo){g=Math.ceil(g/2);cort=true}if(X.refl&&g>1){volta=Math.floor(g/2);","if(X.escudo){g=this.corE(g,X);cort=true}if(X.refl&&g>1){volta=this.volE(g,X);")
r("const d=X.escudo?Math.ceil(r[k]/2):r[k];if(X.primo&&d>this.PRIMO)","const d=X.escudo?this.corE(r[k],X):r[k];if(X.primo&&d>this.limP(X))")
r("if(r[k]&&X.escudo){r[k]=Math.ceil(r[k]/2);","if(r[k]&&X.escudo){r[k]=this.corE(r[k],X);")
r("if(A.refl&&r.eu>1){vl=Math.floor(r.eu/2);","if(A.refl&&r.eu>1){vl=this.volE(r.eu,A);");r("if(B.refl&&r.ele>1){ve=Math.floor(r.ele/2);","if(B.refl&&r.ele>1){ve=this.volE(r.ele,B);")
r("X.primo&&d>this.PRIMO?0:d","X.primo&&d>this.limP(X)?0:d")
# monstros da fase
r("vida=Math.round((b.v0+b.v1*rod)*(this.lugar.bruta||1));return{...b,","vida=Math.round((b.v0+b.v1*rod)*(this.lugar.bruta||1)*(this.lugar.mv||1));return{...b,dano:b.dano+(this.lugar.md||0),")
# pedaços: na jornada também cai armadura, e cada fase solta mais do cajado que serve ali
r("espolio(X,so,rnd=Math.random){const caj=this.tira1(","espolio(X,so,rnd=Math.random){const caj=X.jo&&this.lugar.cai&&rnd()<this.CAIF?this.lugar.cai:this.tira1(")
r("if(so)return{caj};const esc=this.tira1(this.CHESC,rnd);","if(so)return{caj};const esc=this.tira1(X.jo?{...this.CHESC,arm:5}:this.CHESC,rnd);if(esc==='arm'){X.jo.parm++;return{caj,esc,pronto:this.podeA(X.jo)}}")
# na jornada o cajado só se monta entre as fases
r("junta(X){return ","junta(X){return X.jo?0:");r("podeSubir(X){return!!X.arma&&","podeSubir(X){return!X.jo&&!!X.arma&&");r("desmonta(X){if(!X.arma)","desmonta(X){if(!X.arma||X.jo)")
r("desmontaSo(X,O){return!!X.arma&&","desmontaSo(X,O){return!X.jo&&!!X.arma&&")
r("podePrat(X,k){return ","podePrat(X,k){if(X.jo&&k==='peca')return false;return ")
r("lojaSo(X,n,rnd=Math.random){let k=0;const falta=()=>","lojaSo(X,n,rnd=Math.random){let k=0;const falta=()=>X.jo?0:")
r("if(X.arma||this.junta(X)>=this.PECAS){const z","if(X.jo||X.arma||this.junta(X)>=this.PECAS){const z")
r("compras(X,...a){const f=","compras(X,...a){const f=X.jo?0:")
r("ganhaCaj(X,k,n){","ganhaCaj(X,k,n){if(X.jo){const j=X.jo;j.caj[k]=Math.min(this.CUSJ.length,(j.caj[k]||0)+1);j.arma=X.arma=k;X.nl=j.caj[k];return}")
r("while(X.rara&&","while(!X.jo&&X.rara&&")
open(F,'w').write(t)
