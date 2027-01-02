// Duelo de magos: regras puras. 0 água > 1 fogo > 2 ar > 3 terra > 0 água. Dados e cartas são os mesmos para os dois.
const Magos={IA0:{at:1,foc:0,lc:12,pc:1.5,sob:1,dw:.75,dab:2,pec:2.4,pn:.9,up:2.2,cur:.21,esc:.21,ref:.32,pri:1.4,sel:.6,lim:.85,lr:.6,min:3.6,rs:25,ra:12,cm:2,cv:2,sv:20,xp:5,fe:.9,mon:0,md:0,ler:0,caj:null,cam:null},
 // pesos do rival difícil, achados jogando milhares de partidas
 IAD:{"at":1.511,"foc":0.219,"lc":15.808,"pc":0.962,"sob":0.975,"dw":0.807,"dab":1.688,"pec":0.734,"pn":1.26,"up":3.194,"cur":0.217,"esc":0.23,"ref":0.473,"pri":0.843,"sel":0.518,"lim":0.542,"lr":0.309,"min":4.211,"rs":32.859,"ra":13.965,"cm":0.772,"cv":2.022,"sv":23.246,"xp":5.407,"fe":0.987,"mon":0.673,"md":0.699,"ler":0.8,"caj":{"vampiro":0.63,"mercenario":1.67,"perfurante":1.89,"veneno":0.46,"cacador":1.46,"critico":0.62,"oculto":1.5},"cam":{"feiticeiro":-0.5,"druida":-0.23,"guardiao":1.9,"arcanista":-0.1}},
 // o computador joga conforme a classe: q = parte dos cristais que vai para o manto
 PERFIL:{feiticeiro:.12,druida:.35,guardiao:.55,arcanista:.3,xama:.3,alquimista:.4,necromante:.35,cronomante:.5,bruxo:.25,piromante:.25,clerigo:.35,tempestario:.25},
 w(X){return X.ia||this.IA0},
 // para onde vão os cristais da carta: enche o manto até a parte da classe, o resto no elemento mais forte
 reparte(X,O,c,m,n,rnd=Math.random){const q=this.PERFIL[X.cam];if(q==null||!c.ops||rnd()>n)return m;const mt=this.manto(X),A=this.visto(O).atk,al=mt>=0?mt:A.indexOf(Math.max(...A)),s=l=>l.reduce((x,y)=>x+y,0),d=s(X.def),k=c.ops.findIndex(p=>p[0]===al);
  return k>=0&&d<=q*(d+s(X.atk)+4)?{...m,op:k,onde:'def'}:{...m,onde:'atk',op:c.ops.map(([e,p],i)=>[X.atk[e]+this.cri(X,e,p)+(this.af(X)===e?2:0),i]).sort((x,y)=>y[0]-x[0])[0][1]}},
 // cristais que uma carta dá a este mago: o elemento da classe vale mais
 cri(X,e,p){return p+this.NVCRI[X.nv[e]]+(X.cam&&this.af(X)===e?this.AFIN:0)},
 NOME:['Água','Fogo','Ar','Terra'],TITULO:['','Aprendiz','Especialista','Mestre','Mago'],BON:[0,0,3,5,8],DOM:[.5,.5,.7,.9,1],VCRI:10,NCRL:2,CAJCL:{feiticeiro:'critico',druida:'furia',guardiao:'vampiro',arcanista:'veneno',xama:'furia',alquimista:'mercenario',necromante:'vampiro',cronomante:'perfurante',bruxo:'oculto',piromante:'perfurante',clerigo:'vampiro',tempestario:'critico'},NCL:2,PRAT:['peca','esc','p1','p2'],VIT:'primo',VITS:[['primo','primo','refl','refl','escudo','escudo','escudo','pesc','pesc','pesc'],['trans','trans','trans','trans','primo','primo','primo','refl','refl','refl'],['primo','primo','primo','primo','refl','refl','refl','refl','trans','trans']],BCAJ:[0,3,6,9,13],NVCRI:[0,0,1,1,2],PECAS:4,VOLTA:2,NPECAS:5,NCRI:2,NOFERTA:3,FRAQ:0,DM:0,DG:0,DV:3,MCG:0,MCGX:.6,ABS:0,ABV:3,DW:.75,VPECA:5,CAJADOS:['vampiro','mercenario','perfurante','veneno','cacador','critico','furia','oculto'],NLMAX:3,VLOJA:10,VTRANS:20,TROCAC:0,FORJA:[0,20,40],FCAJ:{doma:[.45,.6,.75,.9],vampiro:[.4,.5,.7,.95],mercenario:[1,2,3,4],perfurante:[0,0,0,1],veneno:[7,10,13,17],cacador:[1.6,1.8,2,2.2],critico:[1.6,2.1,2.5,3.2],furia:[10,8,6,5],oculto:[4,6,8,11]},DUELM:[1,2,2,3],MAXC:3,CINT:1,CLV:1,CURA1:30,CURA2:60,CAMB:['feiticeiro','druida','guardiao','arcanista'],CAMINHOS:['feiticeiro','druida','guardiao','arcanista','xama','alquimista','necromante','cronomante','bruxo','piromante','clerigo','tempestario'],LVCAM:3,CCLA:4,XPD:4,XPN:[0,16,38,70,108,150],AFIN:1,AFEL:{feiticeiro:1,druida:0,guardiao:3,arcanista:2,alquimista:3,necromante:1,cronomante:0,bruxo:2,piromante:1,clerigo:0,tempestario:2},RAF:90,RAV:2,RAX:3,CLC:[24,27,30,33],CLX:60,MTB:70,MTC:20,MTX:3,MTR:2,FEIA:[17,21,25,29],FEIV:20,DRU:[0,0,0,0],RENA:.03,SACV:.2,SACK:.5,SACP:.3,VEMAX:3,GUA:[12,14,17,20],ARC3:[42,50,58,66],DRUC:[23,26,29,33],VELC:10,XAV:.7,ANV:.9,CACA:1.2,EPVD:100,EPAT:20,EPMA:10,EPCH:.25,EPVO:.25,MRV:15,MRX:6,CRO0:4,CROK:3,CROM:30,ALQ:[15,20,25,30],ALQC:1,PRIMR:[0,.01,.02,.03,.04,.06,.07,.08,.09,.1,.12,.13,.15,.16,.18,.25],CAMR:{11:'xama',13:'alquimista',15:'druida',17:'guardiao',19:'necromante',21:'feiticeiro',23:'arcanista',25:'cronomante',27:'piromante',29:'tempestario',31:'clerigo',33:'bruxo'},CAMA:['xama','alquimista','necromante','cronomante','bruxo'],VIV:[.75,.85],CAMC:{3:'feiticeiro',5:'druida',7:'guardiao',9:'arcanista'},ARC:[6,9,13,17],NVC:[1,2,3,5],VREFL:30,NREFL:6,PRIMO:20,PRIMOJ:[20,19,18,17,16,15,14,14,13,13,12,12,11,11,10,8],VPESC:15,VPRIMO:20,VCOUR:20,NPRIMO:6,PESC:2,NESC:4,VIDA:400,OURO:40,RENDA:20,
 RIVAIS:[{nome:'Rival fácil',n:.05},{nome:'Rival médio',n:.45},{nome:'Rival difícil',n:1}],
 // va/vd: o que o outro já viu em luta (null = nunca viu). pend: cartas compradas cujo elemento ele ainda não sabe
 mago(){return{vida:this.VIDA,max:this.VIDA,atk:[0,0,0,0],def:[0,0,0,0],solto:[0,0,0,0],nv:[0,0,0,0],nc:[0,0,0,0],vn:[0,0,0,0],va:[null,null,null,null],vd:[0,0,0,0],pend:[],ouro:this.OURO,renda:this.RENDA,queima:0,pedra:false,elx:{fo:0,ca:0,es:0,mu:0},sang:0,sgr:0,en:0,enk:'',esg:0,esk:'',rr:[],rp:[],rs:[],grr:0,grp:0,grs:0,esca:0,mm:0,mt:0,mtf:0,ma:0,nfo:0,nca:0,esm:0,nb:0,elv:null,bst:0,jaB:false,esp:1,pel:0,r0:0,buf:0,mrc:0,est:0,luz:0,rai:0,met:0,mef:0,epv:100,epf:0,epm:0,epc:0,epq:[],cour:0,primo:false,primos:0,refl:false,bag:{refl:0,escudo:0,olho:0,trans:0},cam:null,selo:null,arma:null,nl:0,pecas:0,pesc:0,ped:{},pede:{},xp:0,level:1,cargas:[],pocoes:[],veneno:0,ve:false}},
 // carta: ops=[[elemento,cristais],...], mina=ouro a mais em toda rodada, cura=vida, escudo=metade do dano na rodada, primo=escudo primordial (bloqueia todo ataque que tiraria mais de PRIMO de vida, só na rodada em que é ativado; compra-se antes e guarda-se em primos; o outro vê que existe, não quando foi ativado), olho=vê a magia do dado mais alto, peca=peça de cajado. pesc=peça de escudo: com 2 se monta um escudo elemental (selo: elimina o maior ataque de um elemento entre os três dados, só nesta rodada; o outro vê que há escudo, não o elemento). Com 4 peças se monta um cajado, só um por vez: vampiro (vencer cura parte do dano), veneno, mercenario (vencer rouba ouro), perfurante (ignora a defesa), cacador (mais dano em monstros), critico = cajado assassino (dado 6 multiplica o dano por CRIT; a carga solta e a tempestade não contam como 6)
 baralho(rnd=Math.random){const c=[];for(let k=0;k<4*this.NCRI;k++){const e=k%4;for(const[d,p,q,v]of[[1,4,3,20],[2,4,3,20],[3,3,2,15]])c.push({ops:[[e,p],[(e+d)%4,q]],v});c.push({ops:[[e,2]],v:10},{ops:[[e,6]],v:30})}for(let i=0;i<5;i++)c.push({mina:5,v:15});for(let i=0;i<this.NPECAS;i++)c.push({peca:true,v:this.VPECA});for(let i=0;i<this.NREFL;i++)c.push({refl:true,v:this.VREFL});for(let i=0;i<this.NPRIMO;i++)c.push({primo:true,v:this.VPRIMO});for(let i=0;i<this.NESC;i++)c.push({pesc:true,v:this.VPESC});for(let i=0;i<5;i++)c.push({escudo:true,v:this.VCOUR},{trans:true,v:this.VTRANS});
  for(let i=c.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[c[i],c[j]]=[c[j],c[i]]}return c},
 // o que cada carta é. A oferta tem NOFERTA cartas e nunca repete tipo, a não ser cristais de elementos diferentes
 tipo(c){return c.ops?'cri'+c.ops.map(o=>o[0]).join(''):Object.keys(c).find(k=>k!=='v')},
 oferta(k,rnd=Math.random,rod=1){const vs=this.VITS[rod<6?0:rod<this.RDRAG?1:2];this.VIT=rod===6||rod===8?'trans':vs[Math.floor(rnd()*vs.length)];const o=[],cheio=c=>{const e=!!c.ops;return o.filter(x=>!!x.ops===e).length>=2};for(let i=0;i<this.NOFERTA;i++){let j=k.length-1;while(j>0&&(o.some(x=>this.tipo(x)===this.tipo(k[j]))||this.tipo(k[j])===this.VIT||cheio(k[j])))j--;o.push(k.splice(j,1)[0])}return o},
 compra(X,c,op,onde){if(X.ouro<c.v)return false;X.ouro-=c.v;if(c.mina)X.renda+=c.mina;else if(c.cura)X.pocoes.push(c.cura);else if(c.escudo)this.poeC(X);else if(c.primo)X.primos++;else if(c.refl)X.bag.refl++;else if(c.olho)X.bag.olho++;else if(c.trans)X.bag.trans++;else if(c.peca)X.pecas++;else if(c.pesc)X.pesc++;else{const[e,q]=c.ops[op],p=this.cri(X,e,q);X[onde][e]+=p;if(onde==='def')this.vigia(X);X.nc[e]++;X.nv[e]=Math.max(X.nv[e],this.NVC.filter(n=>X.nc[e]>=n).length);X.pend.push(c.ops)}return true},
 // o que o outro supõe de X: o que viu na luta, mais as compras escondidas divididas entre as possibilidades
 visto(X){return X.arma==='oculto'?this.chuta(X,this.visto0(X)):this.visto0(X)},
 chuta(X,V){const k=(X.oc=X.oc??Math.floor(Math.random()*4),X.oc+X.pend.length+X.nc.reduce((a,b)=>a+b,0)+Math.round(X.vida))%4,g=l=>l.map((_,e)=>l[(e+k)%4]);return{...V,atk:g(V.atk),def:g(V.def),nv:g(V.nv)}},
 visto0(X){const a=X.va.map(v=>v||0),d=[...X.vd];const fa=X.atk.indexOf(Math.max(...X.atk)),fm=this.manto(X);for(const o of X.pend){const q=o.find(z=>z[0]===fa&&X.atk[fa]>0),w=o.find(z=>z[0]===fm);if(q){a[fa]+=q[1];continue}if(w){d[fm]+=w[1];continue}for(const[e,p]of o){a[e]+=p/o.length*.65;d[e]+=p/o.length*.35}}return{...X,atk:a,def:d,nv:X.vn,primo:false,primos:this.tem(X),refl:false}},
 // o Selo do outro (O) cala um elemento de X nesta rodada
 calado(X,O,e){return e<4&&(X.pel&&!X.fin?e!==X.esp:O.selo!=null&&O.selo===e)},preso(X,l){return X.pel&&!X.fin?l.map(e=>e<4?X.esp:e):l},
 mostra(X,e,t){X[t==='atk'?'va':'vd'][e]=X[t][e];X.vn[e]=X.nv[e];X.pend=X.pend.filter(o=>!o.some(z=>z[0]===e))},
 valor(X,O,c,rod){const w=this.w(X);if(c.mina)return{v:Math.max(0,(7-rod)*c.mina/w.min),op:0,onde:'atk'};if(!c.ops){const am=5+1.5*Math.max(...O.atk);return{op:0,v:c.pesc?(X.pesc<4?this.ameaca(X,O).v*(X.pesc%2?w.sel:w.sel*.67):.1):c.peca?(X.arma?(X.nl<this.NLMAX&&X.pecas<this.PECAS?w.up:.2):rod>6&&X.pecas<2||rod>8&&X.pecas<3?.4:w.pec+X.pecas*w.pn):c.cura?Math.min(X.max-X.vida,c.cura)*w.cur*(X.vida<20?1.4:1):c.escudo?(Math.min(6,am*w.esc)*Math.max(.05,1-(X.cour||0)/this.courM(X))):c.refl?(X.bag.refl?.3:Math.min(8,am*w.ref)):c.primo?(X.primos?.3:Math.min(5,w.pri+O.cargas.length*.9+this.barrado(X,O)*.1)):c.trans?(X.bag.trans?.2:this.presa(X,O)?5.5:Math.max(...X.atk)>9?2.6:.8):X.bag.olho?.3:Math.min(5,(4+Math.max(...X.atk))*.28)}}let b={v:-1};c.ops.forEach(([e,p0],op)=>{const p=this.cri(X,e,p0),mo=X.mon==null?0:(e===(X.mon+3)%4?w.mon*p*.1:0),sobe=w.sob*[.3,1.6,2.2,3,0][X.nv[e]]/Math.max(1,(this.NVC[X.nv[e]]||0)-X.nc[e]),a=w.at*p+sobe+mo+w.foc*X.atk[e]*.1-(X.atk[e]>w.lc?w.pc:0),d=sobe+(1.1+this.DV*.1)*p+(this.ABS&&(this.manto(X)<0||this.manto(X)===e)&&e===O.atk.indexOf(Math.max(...O.atk))&&O.atk[e]>0?X.def[e]?w.dab*.4:w.dab:0)+(X.mon===e?w.md:0)+w.dw*Math.min(p,Math.max(0,O.atk[e]-X.def[e]));if(a>b.v)b={v:a,op,onde:'atk'};if(d>b.v)b={v:d,op,onde:'def'}});return b},
 // compra do computador: vale o preço? A carta serve para os dois, cada um decide por si. prox = preço da próxima, que os dois veem
 quer(X,O,c,rod,n,prox=0,rnd=Math.random){if(X.ouro<c.v)return null;const V=this.visto(O),m=this.valor(X,V,c,rod),x=m.v+(1-n)*(rnd()*7-4.5);if(c.ops&&rnd()>n+.25){m.op=Math.floor(rnd()*c.ops.length);m.onde=rnd()<.5?'atk':'def'}return x>=c.v/4*(X.ouro>=40?this.w(X).lr:prox>c.v&&X.ouro-c.v+X.renda<prox?this.w(X).lim+.3:this.w(X).lim)?m:null},
 // nível de um elemento: sobe com 1, 3, 4 e 5 cartas dele (NVC). 2: +2 de dano. 3: efeito do elemento. 4: dano cheio mesmo sem vencer
 fe(X,e){return X.cam==='alquimista'&&e<4?X.atk.indexOf(Math.max(...X.atk)):e},iguala(X){if(X.cam!=='alquimista')return X;const k=this.fe(X,0);return{...X,atk:X.atk.map(()=>X.atk[k]),nv:X.nv.map(()=>X.nv[k])}},
 forca(X,e){e=this.fe(X,e);return X.atk[e]+this.BON[X.nv[e]]+this.bcaj(X)+this.eqF(X,e)},eqF(X,e){return(X.eqa||0)+(X.eqe?.[this.fe(X,e)]||0)},
 // cada level acima do 1 soma LVD em todo dado que o mago lança
 dado(X){return(X.level-1)*this.LVD},
 // força do cajado no nível dele (1 a 3). Mercenário e perfurante também somam dano contra o outro mago
 fcQ(X,k){return X.arma===k&&X.eqf?.[k]||0},fc(X,l=X.nl){return(X.jo?this.FCG:this.FCAJ)[X.arma][l-1]},
 // fúria: quanto menor a vida, maior o dano
 furia(A){return A.arma==='furia'?Math.floor((1-A.vida/A.max)*100/this.fc(A)*(this.lugar.furia||1)+1e-9):0},
 custoSac(X){return Math.round(X.max*this.SACV/5)*5},
 forcaSac(X){return Math.round(this.custoSac(X)*this.SACK)},
 tirM(X,n){return this.masC(X,n*this.MRV)},
 // Tempestário: rai = raios guardados. Todo dado 1 ou 2 dele guarda um, seja qual for a jogada; no terceiro a tempestade cai na hora. Nenhum escudo segura. Devolve a força da queda
 forcaRa(X){return this.masC(X,this.RAF)},
 raio(X,v){if(X.cam!=='tempestario'||X.vida<=0||v>this.RAV)return 0;X.rai=(X.rai||0)+1;if(X.rai<this.RAX)return 0;X.rai=0;return this.forcaRa(X)},
 // meteoro do Piromante, guardado em quem vai levar (T): met = rodadas até cair, mef = golpes de Fogo que o deixaram maior. c = '0' ou '1' no dragão, um para cada mago
 forcaMt(X,n){return this.masC(X,this.MTB+this.MTC*n)},
 // nenhum escudo segura a queda, e ela também não gasta nem quebra o escudo
 // no primeiro dado da rodada: chama o meteoro, conta a rodada ou ele cai. Devolve a força da queda; ao cair, o próximo já foi chamado
 caiMt(X,T,c=''){if(X.cam!=='piromante'||X.pos)return 0;const a='met'+c,b='mef'+c;if(!T[a]){T[a]=this.MTR;T[b]=0;return 0}if(--T[a])return 0;const f=this.forcaMt(X,T[b]);T[a]=this.MTR;T[b]=0;return f},
 cresceMt(X,T,sim,c=''){if(X.cam!=='piromante'||!sim||!T['met'+c])return 0;return T['mef'+c]<this.MTX?++T['mef'+c]:0},
 // criatura: se ela cair antes, o meteoro segue no céu e passa para a próxima
 herdaMt(X,mo){if(X.cam==='piromante'&&X.mtk&&!mo.met){[mo.met,mo.mef]=X.mtk;X.mtk=null}},
 marcaB(X,T,acertou,est,c='mrc'){if(X.cam!=='bruxo')return 0;const n=Math.min(this.MRX,(T[c]||0)+(acertou?1:0));T[c]=est?0:n;return est&&n?this.tirM(X,n):0},
 marcasB(X,T,acertou,c='mrc'){return Math.min(this.MRX,(T[c]||0)+(acertou?1:0))},
 // quando o computador estoura: se derruba, se juntou o limite, ou se ele já está com menos de metade da vida. Sempre no último golpe da rodada
 estSo(X,T,mags,c='mrc'){if(X.cam!=='bruxo')return-1;const at=[0,1,2].filter(i=>mags[i]<4),u=at.at(-1);if(u==null)return-1;const n=Math.min(this.MRX,(T[c]||0)+at.length);return n&&(this.tirM(X,n)>=T.vida||n>=5||X.vida<X.max*.5)?u:-1},
 podeSac(X){return X.cam==='feiticeiro'&&X.vida>this.custoSac(X)},
 sacrifica(X){if(X.cam==='bruxo'){X.est=1;return 0}if(!this.podeSac(X))return 0;const c=this.custoSac(X);X.sacF=this.forcaSac(X);X.vida-=c;return c},
 // em qual dado o computador se sacrifica: o maior que ele usou para atacar (-1 = nenhum)
 sacSo(X,O,vals,mags,n,rnd=Math.random){if(X.cam==='bruxo')return this.estSo(X,O,mags);if(!this.podeSac(X))return-1;let k=-1;vals.forEach((v,i)=>{if(mags[i]<4&&(k<0||v>vals[k]))k=i});if(k<0)return-1;const c=this.custoSac(X),f=this.forcaSac(X),mata=f+vals[k]>=O.vida;return!O.primo&&!O.refl&&!O.escudo&&(mata||(X.vida-c>O.vida*1.2&&rnd()<.25+n*.25))?k:-1},
 af(X){return X.cam==='xama'?X.pel?X.esp:undefined:this.AFEL[X.cam]},
 // dado de cada mago: o do Bruxo tem dez lados
 dz(X,l){return[...l]},topo(){return 6},
 // o que a classe tira de cada golpe que leva
 defCl(X){return X.cam==='guardiao'?this.pcl(X,this.GUA):this.alq(X)?this.masC(X,this.XCA*(X.nca||0))-(X.bst?this.XML:0):0},
 // ---- Xamã: tem menos vida, mas duas. Quando cai, volta no corpo de um animal (pel) e fica preso ao elemento dele (esp)
 // dom do animal. Lobo: perder no elemento não enfraquece o golpe dele, e ainda soma 10. Urso: perder no elemento não o fere mais. Águia: desvia do primeiro golpe da rodada. Anaconda: quem ganha dela no elemento fica preso, e o golpe seguinte dele sai mais fraco
 APERTO:.5,ACUADO:10,venceu(a,b){return a>3||b>3?null:b===(a+1)%4?'eu':a===(b+1)%4?'ele':null},bicho(X,e){return!!X.pel&&!X.fin&&X.esp===e},
 dom(r,A,B){for(const[k,q,X]of[['eu','ele',A],['ele','eu',B]]){if(!X.pel||X.fin)continue;const per=r.g===q;if(per&&X.esp===1){r[q]=r.cheio=Math.max(r[q],r.cheio+this.ACUADO);r['dom_'+k]='bateu com tudo'}if(per&&X.esp===3){r[k]=Math.max(0,r[k]-this.VEL);r['dom_'+k]='segurou '+this.VEL}if(X.esp===2&&X.pos===0&&r[k]>0){r[k]=0;r['desv_'+k]=1}if(X.esp===0&&X.aperta&&r[k]>0){r[k]=Math.ceil(r[k]*(1-this.APERTO));r['ape_'+k]=1}}return r},
 vidaAn(X){return this.masC(X,Math.round(X.max/this.XAV*this.ANV))},
 podeCair(X){return X.cam==='xama'&&!X.pel&&!X.fin},
 viraAn(X){const m=this.vidaAn(X);X.esp=X.atk.indexOf(Math.max(...X.atk));X.pel=1;X.max=X.vida=m;X.veneno=X.queima=0},
 // animal do computador: o elemento mais forte dele, a não ser que perca para o do outro e haja um bom que vença
 escolheAn(X,O){const f=X.atk.indexOf(Math.max(...X.atk)),a=this.visto(O).atk,m=Math.max(...a),g=m>0?a.indexOf(m):-1,k=(g+3)%4;return g>=0&&f===(g+1)%4?(X.atk[k]>=X.atk[f]*.6?k:X.atk[g]>=X.atk[f]*.6?g:f):f},
 // o Caçador bate mais no corpo do animal
 noAnimal(d,X,O){return O.pel&&!O.fin&&X.arma==='cacador'&&d>0?Math.round(d*Math.min(this.CACA,this.fc(X))):d},
 classeSo(X,O,n=1,rnd=Math.random){
},
 classeMo(X){},
 extra(A){return this.sgF(A)+this.forcaCl(A)+this.extraC(A)},
 extraC(A){return A.arma==='furia'?this.furia(A):A.arma==='mercenario'?this.duelM(A)+(this.lugar.rouba||0):A.arma==='perfurante'||A.arma==='oculto'?this.fc(A):A.arma==='cacador'?this.lugar.fera||0:0},
 // fraqueza: manto de Fogo segura Fogo, mas sofre mais com Água (o elemento que vence o dele)
 fraqueza(X,e){const m=e<4?this.manto(X):-1;return m>=0&&m===(e+1)%4?Math.ceil(X.def[m]*this.FRAQ):0},
 // escama vira cristal solto do elemento escolhido
 ESV:2,usaEsca(X,e,n=1){n=Math.min(n,X.esca);if(!(n>0))return 0;X.esca-=n;X.solto[e]+=n*this.ESV;return n},
 // quanto o manto segura de um golpe de elemento e
 prot(X,e){const m=this.manto(X);if(m<0||e>3)return 0;return m===(e+1)%4?0:Math.max(Math.round(X.def[e]*this.DM),Math.floor(X.def[m]*(e===m?this.DM:this.DG)))},
 vigia(X){const n=this.DV*X.def.reduce((a,b)=>a+b,0),d=n-(X.vb||0);X.vb=n;X.max+=d;X.vida=Math.max(1,X.vida+d);return d},
 // manto contra cargas: cada cristal na defesa, de qualquer elemento, corta MCG da parte carregada, até MCGX
 corta(c,A,B){return c?Math.floor(c*Math.min(this.MCGX,this.MCG*B.def.reduce((a,b)=>a+b,0))+1e-9):0},
 golpe(v,e,A,B){return Math.max(1,v+this.extra(A)+this.dado(A)+this.forca(A,e)-(A.arma==='perfurante'?0:this.prot(B,e)-this.fraqueza(B,e)+(B.casca||0))-this.defCl(B))},
 // golpe de um dado com a carga c somada; bon = bônus da tempestade já incluído em v
 seis(v,A){return A.arma==='critico'&&v-(A.bon||0)===this.topo(A)},
 // lugar: seis = o 6 sai mais; roubo = o Mercenário rouba mais; calor = os dois perdem vida no fim da rodada
 lugar:{},
 // j = a jornada guardada; X.jo aponta para ela durante a luta. nj = nível do mago (1 a NJMAX); X.level é só a força de dado e de classe (1 a 6)
 NJMAX:30,VJ0:150,VJL:12,CUSJ:[5,8,12,18],MELMAX:5,CAIF:.5,
 xpJ(n){return Math.round(24*(n-1)+4.8*(n-1)*(n-1))},
 vidaJ(n){return this.VJ0+this.VJL*(n-1)},
 grau(n){return Math.min(6,1+Math.floor(n/4))},
 // conta antiga: cada nível vira o grau de mesma força, e armadura (montada, pedaços e níveis) vira cópia de Couraça
 passa(o){if(o.rg===2)return o;const s=(l,n)=>l.slice(0,n).reduce((a,b)=>a+b,0),z=v=>Math.max(0,Math.floor(+v||0)),b=o.bag||{},e=o.pede||{},m=o.mel||{},c=(k,l)=>l[Math.min(5,z(m[k])||1)-1],n=s([4,6,9,12,16],z(o.arm))+z(o.parm)+z(b.escudo)+z(e.escudo)+s([2,3,4,5],(z(m.escudo)||1)-1),[g,q]=this.sobeG(0,n);
  return{...o,rg:2,caj:Object.fromEntries(Object.entries(o.caj||{}).map(([k,v])=>[k,this.grauV(z(v))])),bag:{...b,escudo:q,refl:z(b.refl)+z(e.refl)},primos:z(o.primos)+z(e.primo),pede:{},mel:{escudo:g,refl:c('refl',[1,6,11,14,16]),primo:c('primo',[1,3,6,11,15]),pesc:1}}},
 jornada(o={}){o=this.passa(o);const m=(k,v)=>({...v,...(o[k]||{})}),i=(k,v=0)=>Number.isFinite(o[k])?o[k]:v;return{xp:i('xp'),nj:i('nj',1),arma:o.arma||null,caj:m('caj',{}),ped:m('ped',{}),pede:m('pede',{}),bag:m('bag',{escudo:0,refl:0,trans:0}),primos:i('primos'),moedas:i('moedas'),pesc:i('pesc'),pocoes:[...(o.pocoes||[])],elx:m('elx',{fo:0,ca:0,es:0,mu:0}),sang:i('sang'),esca:i('esca'),rr:[...(o.rr||[])],rp:[...(o.rp||[])],rs:[...(o.rs||[])],rac:Math.max(0,Math.floor(i('rac'))),lv:this.limpaB(o.lv),gu:this.limpaU(o.gu),lc:this.limpaN(o.lc,this.CAMINHOS),lcm:o.lcm?1:0,ce:[0,1,2,3].map(e=>Math.max(0,Math.floor(+o.ce?.[e])||0)),mi:this.limpaM(o.mi),rg:2,cx:this.limpaX(o.cx),...(o.pt>=0&&o.pt<6?{pt:Math.floor(o.pt)}:{}),...(o.ptv>=0?{ptv:Math.floor(o.ptv)}:{}),pb:o.pb||o.cam?1:0,mel:m('mel',{escudo:0,refl:1,primo:1,pesc:1}),t:i('t'),cam:this.CAMINHOS.includes(o.cam)?o.cam:null,tc:o.tc?1:0,gd:this.limpaD(o.gd),...(c=>({cos:c,cu:this.limpaCu(o.cu,c)}))(this.limpaCo(o.cos)),bi:o.bi===4||o.bi===8?o.bi:o.nj>0||o.xp>0?8:this.BAGI,dom:Array.isArray(o.dom)?o.dom.slice(0,this.DOMX).map(g=>({...this.limpaG(g),c:'fera'})):[],loja:Array.isArray(o.loja)?o.loja.slice(0,this.LOJAMAX):[],ja:Array.isArray(o.ja)?o.ja.slice(-60):[],inv:o.inv||null,fui:m('fui',{}),cr:m('cr',{v:0,d:0,a:0,g:0,b:0}),ch:{l:{},dia:0,nd:0,...(o.ch&&o.ch.l?o.ch:{})},...this.limpaQ(o)}},
 limpaU(o){const z={};for(const k in o||{})if(o[k]&&(this.EQP[k]||this.FCG[k]))z[k]=1;return z},
 guardaU(j,k){const s=this.EQP[k]?.s;if(s){if(!j.eq[k])return false;if(j.us[s]===k)delete j.us[s]}else{if(!j.caj[k])return false;if(j.arma===k)j.arma=null}j.gu[k]=1;return true},pegaU(j,k){if(!j.gu[k])return false;delete j.gu[k];return true},emUso(j,k){return this.EQP[k]?j.us[this.EQP[k].s]===k:j.arma===k},
 limpaQ(o){const eq={},eqp={},us={};for(const k in this.EQP){const a=Object.keys(this.EQV0).find(x=>this.EQV0[x]===k),v=z=>Math.floor(+(o[z]?.[k]??o[z]?.[a]))||0,g=Math.min(16,v('eq')),n=v('eqp');if(g>0)eq[k]=g;if(n>0)eqp[k]=n}for(const s of this.EQS){const u=o.us?.[s],k=this.EQV0[u]||u;if(eq[k]&&this.EQP[k].s===s)us[s]=k}return{eq,eqp,us}},
 // cosméticos: só aparência. t = lugar (d dados, b bag, h cabeça), r = raridade (0 comum, 1 raro, 2 super raro). j.cos = quantos tem de cada; j.cu = o que está em uso ('-' na cabeça = sem chapéu)
 COS:Object.fromEntries([...['marmore','jade','osso','rosa'].map(k=>['d_'+k,{t:'d',r:0}]),...['ambar','flores','borboleta','dragaozinho'].map(k=>['d_'+k,{t:'d',r:1}]),...['estrelas','gelo'].map(k=>['d_'+k,{t:'d',r:2}]),...['verde','pele','raposa','vermelha'].map(k=>['b_'+k,{t:'b',r:0}]),...['azul','borboleta','rosas','coruja'].map(k=>['b_'+k,{t:'b',r:1}]),...['escama','branca','fada','filhote'].map(k=>['b_'+k,{t:'b',r:2}]),['h_flores',{t:'h',r:0}],...['estrelas','ameixa','tiara','dragao'].map(k=>['h_'+k,{t:'h',r:1}]),...['coroa','galhada','gelo','obsidiana'].map(k=>['h_'+k,{t:'h',r:2}])]),
 COSP:{d:[120,450,1400],b:[200,600,1800],h:[150,500,1600]},precoK(k){const c=this.COS[k];return c?this.COSP[c.t][c.r]:0},
 limpaCo(o){const z={};for(const k in this.COS){const n=Math.min(99,Math.floor(+o?.[k])||0);if(n>0)z[k]=n}return z},
 limpaCu(o,co){const z={};for(const s of'dbh'){const k=o?.[s];if(k==='-'&&s==='h')z.h='-';else if(co[k]&&this.COS[k]?.t===s)z[s]=k}return z},
 compraK(j,k){const p=this.precoK(k);if(!p||j.cos[k]||!(j.moedas>=p))return false;j.moedas-=p;j.cos[k]=1;return true},
 usaK(j,s,k){if(k&&!(k==='-'&&s==='h')&&!(j.cos[k]&&this.COS[k]?.t===s))return false;if(k)j.cu[s]=k;else delete j.cu[s];if(s==='b')this.aparaB(j);return true},
 // lugares na bag: quem começa agora tem 4, quem já jogava continua com 8, e a bag em uso pode dar mais. Nunca menos do que a pessoa já tinha
 BAGC:[6,8,10],BAGI:4,bagM(j){const c=this.COS[j?.cu?.b];return Math.max(j?.bi||8,c?this.BAGC[c.r]:0)},
 aparaB(j){if(!j.lv)return;let s=this.bagM(j);const z={};for(const k of this.BAGK){const n=Math.min(s,this.levaB(j,k));if(n>0){z[k]=n;s-=n}}j.lv=z},
 // bag: o que vai para a luta, até BAGM unidades. O resto espera no depósito. Os totais ficam nos campos de sempre; lv diz quanto de cada vai junto
 BAGM:10,BAGK:['p1','p2','sang','refl','primo','pesc','trans','fo','ca','es','mu'],
 limpaN(o,ks){const z={};for(const k of ks){const n=Math.floor(+o?.[k])||0;if(n>0)z[k]=n}return z},
 limpaB(o){if(!o||typeof o!=='object')return null;let s=this.BAGM;const z={};for(const k of this.BAGK){const n=Math.min(s,Math.floor(+o[k])||0);if(n>0){z[k]=n;s-=n}}return z},
 // quantas unidades há em j (jornada) ou X (mago na luta): o Selo gasta PESC cópias por uso
 temB(j,k){return k==='p1'?j.pocoes.filter(p=>p===this.CURA1).length:k==='p2'?j.pocoes.filter(p=>p===this.CURA2).length:k==='sang'?j.sang||0:k==='refl'||k==='trans'?j.bag[k]||0:k==='primo'?j.primos:k==='pesc'?Math.floor(j.pesc/this.PESC):j.elx?.[k]||0},
 levaB(j,k){return Math.min(this.temB(j,k),j.lv?.[k]||0)},totB(j){return this.BAGK.reduce((a,k)=>a+this.levaB(j,k),0)},
 poeB(j,k){if(this.levaB(j,k)>=this.temB(j,k)||this.totB(j)>=this.bagM(j))return false;j.lv={...j.lv,[k]:this.levaB(j,k)+1};return true},
 tiraB(j,k){const n=this.levaB(j,k);if(!n)return false;j.lv={...j.lv,[k]:n-1};return true},
 // repõe do depósito o que a pessoa escolheu levar e enche os lugares vazios com o que sobrou em X
 encheB(j,X=j){const o=j.lv||{},z={};let s=this.bagM(j);for(const k of this.BAGK){const n=Math.min(s,this.temB(j,k),o[k]||0);if(n){z[k]=n;s-=n}}for(const k of this.BAGK){const n=Math.min(s,this.temB(X,k)-(z[k]||0));if(n>0){z[k]=(z[k]||0)+n;s-=n}}j.lv=z},
 // na entrada da luta, o que não vai junto fica no depósito
 separaB(X,j){if(!j.lv)this.encheB(j);const f=X.fica={};for(const k of this.BAGK){const n=this.temB(j,k)-this.levaB(j,k);if(n>0)f[k]=n;}
  if(j.pesc%this.PESC)f.pesq=j.pesc%this.PESC;
  for(const[k,v]of[['p1',this.CURA1],['p2',this.CURA2]])for(let n=f[k]||0;n--;)X.pocoes.splice(X.pocoes.indexOf(v),1);
  X.sang-=f.sang||0;X.primos-=f.primo||0;X.pesc-=(f.pesc||0)*this.PESC+(f.pesq||0);for(const k of['refl','trans'])X.bag[k]-=f[k]||0;for(const k of this.ELX)X.elx[k]-=f[k]||0},
 juntaB(X,j){const f=X.fica;if(!f)return;for(const[k,v]of[['p1',this.CURA1],['p2',this.CURA2]])for(let n=f[k]||0;n--;)j.pocoes.push(v);
  j.sang+=f.sang||0;j.primos+=f.primo||0;j.pesc+=(f.pesc||0)*this.PESC+(f.pesq||0);for(const k of['refl','trans'])j.bag[k]+=f[k]||0;for(const k of this.ELX)j.elx[k]=(j.elx[k]||0)+(f[k]||0);this.encheB(j,X)},
 // livros de classe: só servem para trocar de classe. Os mestres dão os da classe deles; as quatro do começo vêm das missões da escola
 LVQ:3,LCQ:10,LCX:3,basica(c){return!Object.values(this.CAMR).includes(c)},
 crTr(c){const e=this.AFEL[c];return e==null?[0,0,0,0].fill(this.LCX):[0,1,2,3].map(x=>x===e?this.LCQ:0)},
 // missões da escola para estudar uma classe
 MIS(c){return[{t:'caca',e:this.AFEL[c]??null,q:6},{t:'caj',k:this.CAJCL[c],q:2},{t:'mestre',q:1}]},
 limpaM(o){if(!o||!this.CAMINHOS.includes(o.c))return{c:null,d:{}};const d={};for(const c of this.CAMINHOS)if(Array.isArray(o.d?.[c]))d[c]=this.MIS(c).map((m,i)=>Math.max(0,Math.min(m.q,Math.floor(+o.d[c][i])||0)));return{c:o.c,d}},
 progM(j,c){return j.mi.d[c]||[0,0,0]},prontaM(j,c){return this.MIS(c).every((m,i)=>this.progM(j,c)[i]>=m.q)},
 estuda(j,c){j.mi={c,d:{...j.mi.d,[c]:this.progM(j,c)}}},
 // t: caca (v = elemento), caj (v = cajado) ou mestre. Devolve as missões que acabaram agora
 fezM(j,t,v){const c=j.mi?.c;if(!c||j.cam===c)return[];const p=[...this.progM(j,c)],f=[];this.MIS(c).forEach((m,i)=>{if(m.t!==t||p[i]>=m.q||m.e!=null&&m.e!==v||m.k&&m.k!==v)return;if(++p[i]===m.q){f.push(i);if(this.basica(c))this.livro(j,c)}});j.mi={c,d:{...j.mi.d,[c]:p}};return f},
 livro(j,c,n=1){j.lc[c]=(j.lc[c]||0)+n},
 podeTr(j,c,ab=this.CAMINHOS){return!!j.cam&&j.cam!==c&&ab.includes(c)&&(j.lc[c]||0)>=this.LVQ&&this.prontaM(j,c)&&this.crTr(c).every((n,e)=>j.ce[e]>=n)},
 trocaCl(j,c,ab){if(!this.podeTr(j,c,ab))return false;j.lc[c]-=this.LVQ;this.crTr(c).forEach((n,e)=>j.ce[e]-=n);delete j.mi.d[c];j.mi={c:null,d:j.mi.d};j.cam=c;return true},
 // defesa: até 4 criaturas, que enfrentam o invasor uma atrás da outra. Cada reino da história solta um cristal: vida (v), defesa (d), ataque (a) e os dois da evolução (g, b)
 REGC:['v','d','a','g','b'],CRF:1,CRD:2,CAPF:[5,10,15],EVOQ:3,FORB:.05,CUSG:[0,100,250,500],nvG(g){return g.v+g.a+g.d},formaG(g){return g.f},
 limpaG(o){const f=[0,1,2].includes(o?.f)?o.f:0,T=this.CAPF[f],z=(k,m)=>Math.max(0,Math.min(m,Math.floor(+o?.[k])||0)),v=z('v',T),a=z('a',T-v);return{c:o?.c==='fera'?'fera':'drag',el:[0,1,2,3].includes(o?.el)?o.el:1,f,v,a,d:z('d',T-v-a),...(o?.c==='fera'&&[0,1,2,3,4,5].includes(o.q)?{q:o.q}:{}),...(o?.c==='fera'&&o.s===1?{s:1}:{})}},
 limpaD(o){return Array.isArray(o)?o.slice(0,4).map(g=>this.limpaG(g)):[]},
 podeCr(j,g,k){return j.cr[k]>0&&this.nvG(g)<this.capG(g)},cristalG(j,i,k){const g=j.gd[i];if(!g||!this.podeCr(j,g,k))return false;j.cr[k]--;g[k]++;return true},
 // a criatura evolui quando enche a forma dela e o dono tem cristais da evolução
 crEvo(g){return g.f<2&&(this.CLGL[g.q]??99)>this.CAPF[g.f]?['g','b'][g.f]:null},podeEvo(j,g){const k=this.crEvo(g);return!!k&&this.nvG(g)>=this.CAPF[g.f]&&j.cr[k]>=this.EVOQ},evoluiG(j,i){const g=j.gd[i];if(!g||!this.podeEvo(j,g))return false;j.cr[this.crEvo(g)]-=this.EVOQ;g.f++;return true},
 // alimentar: gasta cristal, alimento e moedas mesmo quando ela rejeita. Quanto mais forte a forma, mais ela resiste
 CLG:['D','C','B','A','S','SS'],CLGP:[30,27,20,13,7,3],CLGL:[4,6,8,10,12,15],CLGV:[0,5,15,30,60,120],capG(g){return Math.min(this.CAPF[g.f],this.CLGL[g.q]??99)},
 // o que ela alcança no limite: pondo tudo em um lado só
 maxG(g){const f=Math.max(g.f,this.CAPF.findIndex(c=>c>=this.CLGL[g.q])),T=Math.max(this.nvG(g),this.CLGL[g.q])-this.nvG(g),x=k=>({...g,f,[k]:g[k]+T});return{nv:this.nvG(g)+T,vida:this.vidaG(x('v')),dano:this.danoG(x('a')),def:this.defG(x('d'))}},
 precoG(g){return 20+15*g.f+5*this.nvG(g)+(this.CLGV[g.q]||0)},vendeG(j,i){const g=j.dom[i];if(!g)return 0;const p=this.precoG(g);j.dom.splice(i,1);j.moedas+=p;return p},
 sorteG(rnd,nv=0){let x=rnd()*100,q=0;for(let i=0;i<6;i++){x-=this.CLGP[i];if(x<0){q=i;break}}while(q<5&&this.CLGL[q]<nv)q++;return q},
 NUTC:[.8,.65,.5],NUTE:[.6,.45],NUTM:10,NUTD:25,
 custoN(evo,d){const q=evo?this.EVOQ:1;return{c:q,r:q,m:(d?this.NUTD:this.NUTM)*q}},
 maisC(j){return['v','a','d'].reduce((x,k)=>j.cr[k]>j.cr[x]?k:x,'v')},
 cheiaG(g){return this.nvG(g)>=this.capG(g)},
 podeN(j,g,k,evo,d){const c=this.custoN(evo,d);if(evo?!this.cheiaG(g)||!this.crEvo(g):this.cheiaG(g))return false;const z=evo?this.crEvo(g):d?this.maisC(j):k;return j.cr[z]>=c.c&&j.rac>=c.r&&j.moedas>=c.m},
 chN(g,evo){return(evo?this.NUTE:this.NUTC)[g.f]},
 // devolve null se não dá, false se ela rejeitou, ou o que cresceu: v, a, d ou f (forma)
 nutre(j,g,k,evo,d,rnd=Math.random){if(!this.podeN(j,g,k,evo,d))return null;const c=this.custoN(evo,d);j.cr[evo?this.crEvo(g):d?this.maisC(j):k]-=c.c;j.rac-=c.r;j.moedas-=c.m;if(!d&&rnd()>=this.chN(g,evo))return false;const nq=g.c==='fera'&&g.q==null;if(evo){g.f++;if(nq)g.q=this.sorteG(rnd,this.nvG(g)+1);return'f'}const z=d?['v','a','d'][Math.min(2,Math.floor(rnd()*3))]:k;g[z]++;if(nq)g.q=this.sorteG(rnd,this.nvG(g));return z},
 // domar: só com a criatura quase morta. chance por criatura da caça (a primeira é mansa, a terceira é a mais difícil)
 DOMV:.05,DOMT:3,DOMX:12,DOMF:[1,.67,.4],DOMN:[.1,.06,.03],
 limD(m){return Math.max(1,Math.floor(m.max*this.DOMV))},
 chD(X,c){return X.arma==='doma'?this.fc(X)*this.DOMF[c]:this.DOMN[c]},
 doma(j,m){if(j.dom.length>=this.DOMX)return false;j.dom.push({c:'fera',el:m.el,f:Math.max(0,Math.min(2,m.c|0)),v:0,a:0,d:0,...(m.s?{s:1}:{})});return true},
 // da casa das criaturas para o portão, e de volta
 poeDom(j,i){const g=j.dom[i];if(!g||j.gd.length>=4)return false;j.dom.splice(i,1);j.gd.push(g);return true},
 tiraDom(j,i){const g=j.gd[i];if(!g||g.c!=='fera'||j.dom.length>=this.DOMX)return false;j.gd.splice(i,1);j.dom.push(g);return true},
 chamaG(j,g){const n=j.gd.length,c=this.CUSG[n];if(c==null||j.moedas<c)return false;j.moedas-=c;j.gd.push({c:g.c,el:g.el,f:0,v:0,a:0,d:0});return true},
 GV0:135,GV:18,GA0:30,GA:.8,GP:.8,GD:1.5,defG(g){return Math.round(this.GD*g.d)},// quem está mais atrás na fila (i) enfrenta um mago já montado, por isso é mais forte
 FILV:.45,FILA:.36,vidaG(g,i=0){return Math.round((this.GV0+this.GV*g.v)*(1+this.FILV*i)*(1+this.FORB*g.f))},danoG(g,i=0){return Math.round((this.GA0+this.GA*g.a+this.GP*this.nvG(g))*(1+this.FILA*i)*(1+this.FORB*g.f))},
 bichoG(g,i=0){const v=this.vidaG(g,i);return{...this.BICHOS[this.formaG(g)],el:g.el,vida:v,max:v,dano:this.danoG(g,i),h:0,f:g.f,def:this.defG(g),rei:g.c,s:g.s||0}},
 // invasão: quem vence leva parte das moedas que o dono tem guardadas
 SAQ:.2,SAQMAX:200,saque(m){return Math.max(0,Math.min(this.SAQMAX,Math.floor((+m||0)*this.SAQ)))},
 // loja entre jogadores: o item sai da bolsa quando vai para a venda e volta se for retirado
 LOJAMAX:6,PRMIN:1,PRMAX:9999,
 CRV:{cv:'v',ca:'a',cd:'d',cg:'g',cb:'b'},CEV:{e0:0,e1:1,e2:2,e3:3},VENDA:['cv','ca','cd','cg','cb','e0','e1','e2','e3','rac','p1','p2','sang','trans','pesc','escudo','refl','primo'],
 qtdV(j,k,g){if(this.COS[k])return Math.max(0,(j.cos[k]||0)-(j.cu[this.COS[k].t]===k?1:0));if(g)return(this.EQP[k]?j.eq:j.caj)[k]===g&&!this.emUso(j,k)?1:0;return this.EQP[k]?j.eqp[k]||0:this.CRV[k]?j.cr[this.CRV[k]]:k in this.CEV?j.ce[this.CEV[k]]:k==='p1'||k==='p2'?this.temB(j,k):k==='rac'||k==='pesc'||k==='sang'?j[k]||0:k==='primo'?j.primos:k==='escudo'||k==='refl'||k==='trans'?j.bag[k]:j.ped[k]||0},
 // entra (q>0) ou sai (q<0). Um item inteiro que chega fica com o melhor dos dois graus, e o outro vira o par dele
 poeQ(j,k,q,g){if(this.COS[k]){const n=(j.cos[k]||0)+q;if(n>0)j.cos[k]=n;else{delete j.cos[k];const s=this.COS[k].t;if(j.cu[s]===k)this.usaK(j,s,null)}return}if(g&&q>0&&!this.cabe(j,g)){(j.cx||(j.cx=[])).push([k,g]);return}if(g){const[a,c]=this.EQP[k]?[j.eq,j.eqp]:[j.caj,j.ped];if(q<0){delete a[k];delete j.gu[k];if(this.EQP[k]&&c[k]>0){c[k]--;a[k]=1}return}const h=a[k]||0;a[k]=Math.max(h,g);const n=this.valeG(Math.min(h,g));if(n)c[k]=(c[k]||0)+n;return}
  if(this.EQP[k]){if(q>0)this.ganhaQ(j,k,q);else j.eqp[k]+=q}else if(this.CRV[k])j.cr[this.CRV[k]]+=q;else if(k in this.CEV)j.ce[this.CEV[k]]+=q;else if(k==='p1'||k==='p2'){const v=k==='p1'?this.CURA1:this.CURA2;for(let n=Math.abs(q);n--;)q>0?j.pocoes.push(v):j.pocoes.splice(j.pocoes.indexOf(v),1)}else if(k==='rac'||k==='pesc'||k==='sang')j[k]=(j[k]||0)+q;else if(k==='arm')j.bag.escudo+=q;else if(k==='primo')j.primos+=q;else if(k==='escudo'||k==='refl'||k==='trans')j.bag[k]=(j.bag[k]||0)+q;else j.ped[k]=(j.ped[k]||0)+q},
 vale1(k,g){if(this.COS[k])return Math.round(this.precoK(k)*.7);if(g)return Math.min(this.PRMAX,this.vale1(k)*this.valeG(g));const p=this.EQP[k];return p?p.el!=null?10:16:this.CRV[k]?k==='cg'||k==='cb'?20:12:k in this.CEV?6:({rac:4,p1:6,p2:10,sang:60,trans:12,pesc:8})[k]||(k==='primo'?25:k==='escudo'||k==='refl'?12:this.deClasse(k)?14:8)},
 itemV(k,g){return(!g||Number.isInteger(g)&&g>0&&g<=this.GMAX&&!!(this.EQP[k]||this.FCG[k]))&&(k==='arm'||!!this.COS[k]&&!g||!!this.EQP[k]||this.VENDA.includes(k)||this.CAJADOS.includes(k)||!!g&&k==='doma')},
 anuncia(j,i,k,q,p,g,z){if(j.loja.length>=this.LOJAMAX||!this.itemV(k,g)||q<1||g&&q!==1)return false;if(z){const n=(j.cx||[]).findIndex(x=>x[0]===k&&x[1]===g);if(n<0)return false;j.cx.splice(n,1)}else{if(this.qtdV(j,k,g)<q)return false;this.poeQ(j,k,-q,g)}j.loja.push({i,k,q,p:Math.max(this.PRMIN,Math.min(this.PRMAX,Math.round(p))),...(g?{g}:{})});return true},
 retira(j,i){const n=j.loja.findIndex(x=>x.i===i);if(n<0)return false;const[x]=j.loja.splice(n,1);this.poeQ(j,x.k,x.q,x.g);return true},
 vendeu(j,i){const n=j.loja.findIndex(x=>x.i===i);if(n<0||j.ja.includes(i))return null;const[x]=j.loja.splice(n,1);j.moedas+=x.p;j.ja.push(i);return x},
 // o mago entra na fase com o que já conquistou
 veste(j){const X=this.mago();X.jo=j;X.vida=X.max=this.vidaJ(j.nj);X.level=this.grau(j.nj);X.xp=X.xp0=j.xp;X.arma=j.arma;X.cam=j.cam||null;X.pel=0;X.r0=0;if(X.cam==='xama')X.vida=X.max=Math.round(X.max*this.XAV);X.nl=j.arma?Math.max(j.caj[j.arma],X.cam&&this.CAJCL[X.cam]===j.arma?this.grauV(this.NCL):0):0;X.ped=j.ped;X.pede=j.pede;X.bag={refl:0,escudo:0,trans:0,...j.bag,olho:0};X.primos=j.primos;X.pesc=j.pesc;X.pocoes=[...j.pocoes];X.elx={fo:0,ca:0,es:0,mu:0,...j.elx};X.sang=j.sang||0;X.esca=j.esca||0;for(const k of['rr','rp','rs'])X[k]=[...(j[k]||[])];X.cour=j.mel.escudo?this.COUR[j.mel.escudo-1]:0;const q=this.somaQ(j);X.vida=X.max+=q.v;X.eqa=q.a;X.eqd=q.d.some(x=>x)?q.d:null;X.eqe=q.e.some(x=>x)?q.e:null;X.eqf=q.f;X.eqc=q.c;this.separaB(X,j);return X},
 // o que ficou com ele volta para a jornada
 despe(X){const j=X.jo;j.bag={escudo:X.bag.escudo,refl:X.bag.refl,trans:X.bag.trans};j.primos=X.primos;j.pesc=X.pesc;j.pocoes=[...X.pocoes];j.elx={...X.elx};j.sang=X.sang;j.esca=X.esca;for(const k of['rr','rp','rs'])j[k]=[...X[k]];this.juntaB(X,j);return j},
 // o ouro que sobra da fase vira moeda: inteiro na vitória, metade na derrota
 sobraJ(X,g){const m=Math.floor(Math.max(0,X.ouro-this.OURO)*(g?1:.5));X.jo.moedas+=m;X.ouro=0;return m},
 // quem já estava no meio da história entra com o que teria conquistado até ali
 courF(p){return[0,1,6,11][Math.min(3,Math.floor(this.fq(p)/5))]},
 jornadaDe(p,fo){const j=this.jornada({rg:2,nj:this.NVF[Math.min(this.PF,p)],mel:{escudo:this.courF(p)}});j.xp=this.xpJ(j.nj);for(let a=0;a<Math.min(10,this.fq(p)>>1);a++){j.ped[fo[a]]=(j.ped[fo[a]]||0)+5;j.cr[this.REGC[a>>1]]+=5}return j},
 // raridade: todo item tem um grau de 1 a 16. 1 a 5 = comum (C), 6 a 10 = raro (R), 11 a 15 = super raro (SR), 16 = extremamente raro (EX).
 // Dois itens iguais viram um do nível seguinte. Um item no grau g vale 2^(g-1) cópias do C 1, então o par dele se faz com essas cópias
 GMAX:16,CLN:['C','R','SR','EX'],classeR(g){return Math.min(3,Math.floor((Math.max(1,g)-1)/5))},nivelR(g){return g>15?0:(Math.max(1,g)-1)%5+1},
 valeG(g){return g<1?0:2**(g-1)},custoG(g){return g>=this.GMAX?null:g<1?1:this.valeG(g)},
 // o trabalho do ferreiro: moedas e cristais do elemento do item. Montar só gasta moedas. Índice = grau de antes
 FERM:[2,3,4,5,6,10,12,14,16,18,30,35,40,45,50,80],FERC:[0,1,1,1,1,2,2,2,2,2,4,4,4,4,4,6],FERE:{critico:1,cacador:1,furia:0,perfurante:0,veneno:2,oculto:2,vampiro:3,mercenario:3,doma:3,escudo:3,refl:1,primo:0,pesc:2},
 elF(k){const c=this.EQP[k]?.c;return c==null?this.FERE[k]:+c<4?+c:this.FERE[c]??this.AFEL[c]??3},
 grauF(j,k){return(this.EQP[k]?j.eq:j.mel[k]!=null&&!this.FCG[k]?j.mel:j.caj)[k]||0},
 pagaF(j,k){const g=this.grauF(j,k);return g>=this.GMAX?null:{m:this.FERM[g],c:this.FERC[g],e:this.elF(k)}},
 // patente: diz até que raridade o mago usa. O que passa disso fica em j.cx, guardado, até a patente chegar. Sem j.pt (rivais, simulados) não há trava
 PTR:[0,0,1,1,2,3],cabe(j,g){return j.pt==null||this.classeR(g)<=this.PTR[j.pt]},patR(g){return this.PTR.findIndex(x=>x>=this.classeR(g))},proxG(j,k){return((this.EQP[k]?j.eq:j.mel[k]!=null&&!this.FCG[k]?j.mel:j.caj)[k]||0)+1},
 limpaX(o){return(Array.isArray(o)?o:[]).filter(x=>Array.isArray(x)&&this.itemV(x[0],x[1])&&x[1]).slice(0,80).map(x=>[x[0],x[1]])},
 sobeP(j,p){j.pt=p;const c=j.cx||[];j.cx=[];for(const[k,g]of c)this.poeQ(j,k,1,g)},
 temF(j,k){const p=this.pagaF(j,k);return!!p&&this.cabe(j,this.proxG(j,k))&&j.moedas>=p.m&&j.ce[p.e]>=p.c},cobraF(j,k){const p=this.pagaF(j,k);j.moedas-=p.m;j.ce[p.e]-=p.c},
 // com n cópias soltas, até onde o item sobe: [grau, cópias que sobram]
 sobeG(g,n){for(let c;(c=this.custoG(g))!=null&&c<=n;){n-=c;g++}return[g,n]},
 // equipamentos: seis lugares. Cada reino da história solta um tipo, e cada criatura solta uma cópia. s = lugar, e = elemento que ele segura, v = vida, a = ataque
 EQS:['chapeu','colar','roupa','bota','livro','anel'],
 // set: '0' a '3' = elemento, nome de classe ou nome de cajado. Uma peça de cada lugar em cada set, com a chave lugar+set
 EQC:['0','1','2','3','feiticeiro','druida','guardiao','arcanista','xama','alquimista','necromante','cronomante','bruxo','piromante','clerigo','tempestario','critico','vampiro'],EQK:{chapeu:0,colar:1,bota:2,roupa:3,anel:4,livro:4},
 get EQP(){const z={};for(const c of this.EQC)for(const s of this.EQS)z[s+c]={s,c,k:this.EQK[s],el:+c<4?+c:null};Object.defineProperty(this,'EQP',{value:z});return z},
 EQV0:{bota:'bota1',roupa:'roupa0',anel:'anel3',livro:'livro2'},
 // só números inteiros, o menor é 1. Do C 1 ao EX: V vida (sobe em todo nível), E ataque do elemento, A ataque em tudo, H segura o elemento, T segura tudo, C força do cajado, P força da classe
 EQX:{V:{chapeu:[1,16],colar:[1,16],bota:[2,17],roupa:[3,33],livro:[1,16],anel:[1,16]},E:[1,4],A:[1,2],H:[1,3],T:[1,2],C:{critico:[1,8],vampiro:[1,2]}},EQAT:['colar','livro','anel'],
 // completando 3 e 6 peças
 EQ3:{e:['H',1,5],c:['P',1,2],critico:['C',2,10],vampiro:['C',1,2]},EQ6:{e:['E',1,5],c:['P',1,3],critico:['C',3,14],vampiro:['C',1,3]},EQPM:{druida:2,arcanista:2,necromante:2,bruxo:3,piromante:3,clerigo:2,tempestario:3,xama:6},
 pesoQ(a,b,g){return Math.max(1,Math.round(a+(b-a)*(g-1)/15))},
 tipoS(c){return +c<4?'e':this.CAMINHOS.includes(c)?'c':c},
 // toda peça dá vida e mais uma coisa. Colar, grimório e anel são de ataque; chapéu, túnica e botas, de defesa
 atrQ(k,g){const p=this.EQP[k],t=this.tipoS(p.c),x=this.EQX,at=this.EQAT.includes(p.s),q=t==='e'?at?'E':'H':t==='c'?at?'A':'T':at?'C':'A';return[['V',this.pesoQ(...x.V[p.s],g)],[q,this.pesoQ(...(q==='C'?x.C[t]:x[q]),g)]]},
 bonusS(c,n,g){const[q,a,b]=(n===3?this.EQ3:this.EQ6)[this.tipoS(c)];return[q,this.pesoQ(a,b,g)*(q==='P'&&this.EQPM[c]||1)]},
 // peças vestidas de um set e o nível dele, que é o da peça mais fraca
 vestidoS(j,c){const l=this.EQS.map(s=>j.us?.[s]).filter(k=>k&&this.EQP[k]?.c===c&&j.eq?.[k]);return{n:l.length,g:l.length?Math.min(...l.map(k=>j.eq[k])):0}},
 vesteS(j,c){for(const s of this.EQS)if(j.eq[s+c])this.usaQ(j,s+c)},
 // o que cai no reino k de um monstro do elemento el: a peça do elemento e, às vezes, uma de classe ou de cajado
 // nível do que cai em cada reino da história: [primeiro grau, chance de cada grau dali para cima]
 DGR:[[1,[1]],[1,[.6,.3,.1]],[2,[.5,.35,.15]],[3,[.5,.33,.17]],[4,[.45,.37,.18]]],
 faixaR(k){const[a,l]=this.DGR[k]||this.DGR[0];return[a,a+l.length-1]},sorteR(k,rnd=Math.random){const[a,l]=this.DGR[k]||this.DGR[0];let x=rnd(),i=0;while(i<l.length-1&&(x-=l[i])>=0)i++;return a+i},
 // uma peça chega à jornada. novo = não tinha; melhor = passou a que tinha; o que sobra vira par
 recebeQ(j,k,g){const h=j.eq[k]||0;this.poeQ(j,k,1,g);if(!this.cabe(j,g))return{eq:k,eqg:g,cx:1};const s=this.EQP[k].s;if(!h&&!j.us[s])j.us[s]=k;return{eq:k,eqg:g,eqn:!h,eqm:h>0&&g>h}},
 caiPeca(j,k,el,g=k,rnd=Math.random){return this.recebeQ(j,this.eqDe(k,el,j,rnd),this.sorteR(g,rnd))},
 EQRARO:.25,eqDe(k,el,j,rnd=Math.random){const l=this.EQS.filter(s=>this.EQK[s]===k),s=l[Math.floor(rnd()*l.length)];return s+(j&&rnd()<this.EQRARO?j.cam&&rnd()<.5?j.cam:['critico','vampiro'][Math.floor(rnd()*2)]:el)},
 custoQ(j,k){return this.custoG(j.eq[k]||0)},parQ(j,k){const c=this.custoQ(j,k);return c!=null&&(j.eqp[k]||0)>=c},podeQ(j,k){return this.parQ(j,k)&&this.temF(j,k)},
 // a primeira cópia já fica pronta, e vai para o corpo se o lugar estiver vazio
 ganhaQ(j,k,n=1){j.eqp[k]=(j.eqp[k]||0)+n;let novo=false;if(!j.eq[k]){j.eqp[k]--;j.eq[k]=1;novo=true}const s=this.EQP[k].s;if(novo&&!j.us[s])j.us[s]=k;return novo},
 melhoraQ(j,k){if(!this.podeQ(j,k))return false;j.eqp[k]-=this.custoQ(j,k);this.cobraF(j,k);j.eq[k]=(j.eq[k]||0)+1;return true},
 usaQ(j,k){if(!j.eq[k]||!this.cabe(j,j.eq[k]))return false;delete j.gu[k];j.us[this.EQP[k].s]=k;return true},
 somaQ(j){const z={v:0,a:0,d:[0,0,0,0],e:[0,0,0,0],f:{},c:0},poe=(c,[q,v])=>{if(q==='V')z.v+=v;else if(q==='A')z.a+=v;else if(q==='E')z.e[+c]+=v;else if(q==='H')z.d[+c]+=v;else if(q==='T')z.d=z.d.map(x=>x+v);else if(q==='C')z.f[c]=(z.f[c]||0)+v;else if(j.cam===c)z.c+=v};
  for(const s of this.EQS){const k=j.us?.[s],g=j.eq?.[k]||0;if(this.EQP[k]&&g)for(const a of this.atrQ(k,g))poe(this.EQP[k].c,a)}
  for(const c of this.EQC){const{n,g}=this.vestidoS(j,c);if(n>=3)poe(c,this.bonusS(c,3,g));if(n>=6)poe(c,this.bonusS(c,6,g))}return z},
 seguraQ(X,e,d){return X.eqd&&e>=0&&e<4&&X.eqd[e]&&d>0?Math.max(1,d-X.eqd[e]):d},
 // valor de cada grau
 COUR:[40,45,50,55,60,70,75,80,85,90,105,115,125,135,145,170],REVG:[.5,.51,.52,.53,.54,.56,.57,.58,.59,.6,.63,.65,.67,.68,.7,.8],SELG:[0,.02,.04,.06,.08,.1,.12,.14,.16,.18,.2,.22,.24,.26,.28,.35],BCG:[1,1,1,1,2,2,3,3,4,4,5,5,6,7,7,8],
 FCG:{doma:[.45,.48,.51,.54,.57,.6,.63,.66,.69,.72,.75,.78,.81,.84,.87,.9],vampiro:[.3,.32,.35,.37,.4,.43,.47,.5,.57,.63,.7,.76,.82,.88,.95,1.05],mercenario:[1,1,1,1,1,1,2,2,2,2,3,3,3,4,4,5],perfurante:[0,0,0,0,0,1,1,1,1,1,2,2,2,2,2,3],veneno:[5,6,6,7,7,8,9,10,11,12,13,14,15,16,17,19],cacador:[1.95,2.0,2.1,2.15,2.25,2.4,2.55,2.7,2.85,3.0,3.15,3.3,3.5,3.65,3.8,4.1],critico:[1.45,1.49,1.52,1.56,1.6,1.77,1.93,2.1,2.23,2.37,2.5,2.67,2.85,3.02,3.2,3.5],furia:[12,12,11,11,10,9,9,8,7,7,6,6,6,5,5,4],oculto:[3,3,3,4,4,5,5,6,7,7,8,9,10,10,11,13]},
 grauV(l){return[0,5,8,11,15][Math.min(4,l||0)]},duelM(X){return X.jo?X.nl<8?1:X.nl<15?2:3:this.DUELM[X.nl-1]},bcaj(X){return X.jo?this.BCG[X.nl-1]||0:this.BCAJ[X.nl||0]},
 // melhorias entre as fases: cada item gasta cópias iguais a ele
 custoJ(j,k){return this.custoG(j.caj[k]||0)},
 parJ(j,k){const c=this.custoJ(j,k);return c!=null&&(j.ped[k]||0)>=c},podeJ(j,k){return this.parJ(j,k)&&this.temF(j,k)},
 faltaJ(j,k){return Math.max(0,(this.custoJ(j,k)??0)-(j.ped[k]||0))},
 // com o desmanche de pedaços de outros cajados
 parD(j,k){return this.custoJ(j,k)!=null&&this.faltaJ(j,k)*this.TROCAP<=this.resto(j.ped,k)},
 podeD(j,k){return this.parD(j,k)&&this.temF(j,k)},
 forjaJ(j,k,o){if(!this.podeD(j,k))return false;const c=this.custoJ(j,k),f=this.faltaJ(j,k);this.cobraF(j,k);this.desmancha(j.ped,k,f,o);j.ped[k]=(j.ped[k]||0)+f-c;j.caj[k]=(j.caj[k]||0)+1;if(!j.arma){j.arma=k;delete j.gu[k]}return true},
 usaJ(j,k){if(!j.caj[k]||!this.cabe(j,j.caj[k]))return false;delete j.gu[k];j.arma=k;return true},
 temE(j,k){return k==='primo'?j.primos:k==='pesc'?j.pesc:j.bag[k]},
 custoE(j,k){return this.custoG(j.mel[k])},
 parE(j,k){const c=this.custoE(j,k);return c!=null&&this.temE(j,k)>=c},podeE(j,k){return this.parE(j,k)&&this.temF(j,k)},
 melhoraE(j,k){if(!this.podeE(j,k))return false;const c=this.custoE(j,k);this.cobraF(j,k);if(k==='primo')j.primos-=c;else if(k==='pesc')j.pesc-=c;else j.bag[k]-=c;j.mel[k]++;return true},
 // Primordial barra o que passa do limite; Revide devolve uma parte; Couraça fica no corpo e aguenta um total até quebrar; Selo cala um elemento e enfraquece os outros
 gm(X,k){return Math.min(16,Math.max(X?.jo?.mel[k]||1,k==='refl'&&X?.refl&&X.grr||0,k==='primo'&&X?.grp||0,k==='pesc'&&X?.selo!=null&&X.grs||0))},tiraR(l){return l?.length?l.sort((a,b)=>a-b).pop():0},
 limP(){return this.PRIMO},priR(X){return this.PRIMR[this.gm(X,'primo')-1]},quebra(X){X.primo=false;X.meia=this.priR(X)},
 volR(X){return this.REVG[this.gm(X,'refl')-1]},
 selR(X){return this.SELG[this.gm(X,'pesc')-1]},
 courM(X){return X?.jo?this.COUR[this.gm(X,'escudo')-1]:this.COUR[0]},
 // veste ou conserta: volta inteira, sem somar
 poeC(X){X.cour=Math.max(X.cour||0,this.courM(X))},
 inteira(X){return(X.cour||0)>=this.courM(X)},
 volE(d,X){return Math.floor(d*this.volR(X)+1e-9)},
 // força de cada fase, de 0 a 19 (contando só depois da escola). nv = nível que se espera de quem chega ali
 NVF:[1,2,3,4,5,6,7,8,9,10,11,11,12,13,14,14,15,16,16,17,18,18,19,19,20,20,21,22,22,23,23,24,24,28],PF:33,
 // nos reinos a força das criaturas sobe mais devagar, porque são 12 reinos no lugar de 5; rk = faixa das peças que caem ali
 fq(p){return p<10?p:10+(p-10)*.16},rkF(p){return p<10?p>>2:p<16?2:p<22?3:4},
 fraF(p,c){const v=this.vidaJ(this.NVF[p]),q=this.fq(p);return{vida:Math.round([40,98,175][c]*(1+.062*q)*(p===4?.88:1)),dano:Math.round([10,19,28][c]*v/100*(.8+.024*q))}},
 EQF:.007,feraJ(p,c,el){const f=this.fraF(p,c),z=1+this.EQF*this.fq(p),v=Math.round(f.vida*z);return{...this.BICHOS[c],el,vida:v,max:v,dano:Math.round(f.dano*z),h:0}},
 // o que o rival veste: o mestre, o set da classe dele; o aluno, peças de um elemento. Cada reino tem peças melhores que o anterior
 nivR(p){return this.NVF[p]+(this.CAMR[p]||p===3?1:0)},TRJG:[1,2,3,6,6],trajeR(p,rnd=Math.random){const k=this.rkF(p);return this.CAMR[p]?[this.CAMR[p],6,this.RIVJ[p].g]:this.CAMC[p]?[this.CAMC[p],Math.min(5,3+k),this.TRJG[k]]:[String(Math.floor(rnd()*4)),Math.min(6,k+3),this.TRJG[k]]},
 // o rival daquela fase: nível, vida, cajado e armadura crescem a cada fase
 RIVJ:{1:{},3:{v:0.84},5:{nl:1,v:0.93},7:{nl:2,v:0.93},9:{nl:2,v:0.95},11:{nl:1,g:3,v:0.94},13:{nl:1,g:3},15:{nl:1,g:4,v:0.73},17:{nl:2,g:4,v:0.79},19:{nl:4,g:6},21:{nl:3,g:6,v:0.86},23:{nl:3,g:7,v:0.91},25:{nl:4,g:8},27:{nl:3,g:8},29:{nl:4,g:10},31:{nl:2,g:10,v:0.57},33:{nl:4,g:17}},
 // mago recém-formado de uma vila: só o básico da classe, sem peças
 NVV:[1,1,2,3,4,5,6],VVV:[.72,.8,.9,1,1,1,1],rivalV(c,p,q=0){const n=this.NVV[q],j=this.jornada({rg:2,nj:n});j.xp=this.xpJ(n);j.cam=c;const X=this.veste(j);X.vida=X.max=Math.round(X.max*this.VVV[q]);X.trj=null;return X},
 rivalJ(p,rnd=Math.random){const d=this.RIVJ[p]||{},n=this.nivR(p)+(d.nv||0),k=this.CAJADOS.filter(q=>q!=='cacador'&&q!=='furia')[Math.floor(rnd()*6)],j=this.jornada({rg:2,nj:n,mel:{escudo:this.courF(p)}});j.xp=this.xpJ(n);if(d.nl){j.caj[k]=this.grauV(d.nl);j.arma=k}j.cam=this.CAMR[p]||this.CAMC[p]||null;const[c,q,g]=this.trajeR(p,rnd);for(const s of this.EQS.slice(0,q))j.eq[s+c]=g,j.us[s]=s+c;const X=this.veste(j);X.trj=[c,q,g];if(d.v)X.vida=X.max=Math.round(X.max*d.v);return X},
 FOLJ:{1:1.4,3:1.4,5:1.3,7:1.3,9:1.4,11:2,13:1.6,15:1.6,17:1.6,19:2,21:1.7,23:1.7,25:1.8,27:1.8,29:1.8,31:1.8,33:2.2},
 folego(p,A,B){const f=this.FOLJ[p]||1;for(const X of[A,B])X.vida=X.max=Math.round(X.max*f);if(this.lugar.couraca)B.cour=(B.cour||0)+B.max},
 // o que a fase muda nos monstros: mais vida e mais ataque; cai = cajado de que caem mais pedaços ali
 poeFase(p,cai){this.lugar={...this.lugar,rk:this.rkF(p),mv:.8+.05*this.fq(p),md:Math.floor(this.fq(p)*.45),cai}},
 LUGAR:[{seis:.42},{casca:14,vida:.85},{roubo:12,rico:1,rouba:5},{lido:14,vida:.75},{veneno:1.75},{calor:12,furia:2.2},{frio:.2,vamp:3.4},{fera:13},{seco:1,rouba:3,roubo:8},{couraca:1,vida:.82,veneno:1.5}],
 rolaD(rnd=Math.random){const s=this.lugar.seis;return s?rnd()<s?6:1+Math.floor(rnd()*5):1+Math.floor(rnd()*6)},
 // prepara a luta: A = quem joga, B = o rival daquele lugar
 poeLugar(k,A,B){const L=this.lugar=k==null?{}:this.LUGAR[k];if(L.casca)B.casca=L.casca;if(L.lido)A.lido=L.lido;if(L.rico){B.ouro+=60;B.renda+=10}if(L.seco)A.renda=B.renda=0;if(L.vida)B.vida=B.max=Math.round(B.max*L.vida)},
 bate(v,c,e,A,B){return this.golpe(v+c-this.corta(c,A,B),e,A,B)+(this.seis(v,A)?Math.round(this.golpe(v,e,A,B)*(this.fc(A)-1))+this.fcQ(A,'critico'):0)},
 // ninguém venceu: metade do golpe; com CINT a carga entra inteira
 // perdeu no elemento: metade, igual a quando ninguém vence. No desempate (fin) não causa nada, para haver um vencedor
 VEL:25,fraco(v,c,e,A,B){return A.fin?0:Math.max(0,this.bate(v,c,e,A,B)-(A.cam&&e===this.af(A)?this.VELC:this.VEL))},
 meio(v,c,e,A,B){const t=this.bate(v,c,e,A,B),s=this.CINT?this.bate(v,0,e,A,B):t;return Math.ceil(s*this.DOM[A.nv[this.fe(A,e)]]-1e-9)+t-s},
 // ---- manto: segundo equipamento do mago. O elemento com mais cristais nele diz o poder (-1 = sem manto) e o total de cristais, o nível.
 // Cada golpe que tira vida acende uma marca (mm). Na segunda ele desperta sozinho. Fogo explode no outro, Água cura, Terra enfraquece os próximos golpes (mt), Ar repete o próximo golpe (ma)
 MLV:[4,10,18,30],MMK:2,MPT:2,MPO:[[15,25,35,45],[15,22,30,40],[.6,.8,1.1,1.4],[.15,.2,.25,.3]],
 nivM(X){const s=X.def.reduce((a,b)=>a+b,0);return this.MLV.filter(n=>s>=n).length},forM(X){const n=this.nivM(X),m=this.manto(X);return n&&m>=0?this.MPO[m][n-1]:0},
 terra(X,d){return X.mt>0&&d>0?Math.ceil(d*(1-X.mtf)-1e-9):d},
 // um golpe entrou: gasta a Terra e acende a marca. Devolve o que despertou; o dano do Fogo é aplicado por quem chama
 marca(X){if(X.mt>0)X.mt--;const v=this.forM(X),e=this.manto(X);if(!v||X.fin||X.vida<=0)return null;X.mm=(X.mm||0)+1;if(X.mm<this.MMK)return null;X.mm=0;X.mw=1;let g=v;if(e===0){g=Math.min(v,X.max-X.vida);X.vida+=g}if(e===3){X.mt=this.MPT;X.mtf=v}if(e===2)X.ma=v;return{e,v:g}},
 // Ar: o golpe que acertou bate de novo
 repete(X,d){if(!X.ma||d<=0)return 0;const v=Math.max(1,Math.round(d*X.ma));X.ma=0;return v},
 // Perfurante: parte do golpe atravessa Couraça, Primordial e Revide
 PFU:[.3,.4,.5,.6],fura(X){return X.arma==='perfurante'?this.PFU[X.jo?this.classeR(X.nl):Math.min(3,X.nl-1)]:0},
 manto(X){const m=Math.max(...X.def);return m>0?X.def.indexOf(m):-1},
 mestre(A,e){return A.nv[e]>=3},
 // ataque carregado: a "magia" 4 pula o ataque e guarda aquele dado (até MAXC) para as próximas lutas. Soltar gasta todos num ataque só: cada um soma o valor do dado mais o aprimoramento do elemento lançado
 // poções do Alquimista: valem até o fim da rodada; no dragão e na caça, por três golpes. Uma poção por rodada, contando as de cura
 ELX:['fo','ca','es','mu'],VELX:{fo:0,ca:0,es:0,mu:0},XFO:5,XCA:7,XES:.3,XMA:13,XML:12,XMR:3,alq(X){return X.cam==='alquimista'},
 podeElx(X,k){return this.alq(X)&&X.elx[k]>0&&(!X.bebeu||!!X.antesD||!!X.livre)&&(k!=='mu'||!X.jaB)},
 // quantas poções cabem na rodada
 MXB:5,limB(X){return this.alq(X)?this.MXB:1},contaB(X){X.nb=(X.nb||0)+1;X.bebeu=X.nb>=this.limB(X)},zeraB(X){X.nb=0;X.bebeu=false},
 bebeElx(X,k,e=0){if(!this.podeElx(X,k)||k==='es'&&(X.esm||0)>>e&1)return false;this.contaB(X);X.elx[k]--;if(k==='mu'){X.jaB=true;X.bst=this.XMR}else if(k==='es')X.esm|=1<<e;else X['n'+k]=(X['n'+k]||0)+1;return true},
 aparaE(X,e,d){return e>=0&&e<4&&(X.esm||0)>>e&1&&d>0?Math.ceil(d*this.XES):d},
 // no mercado aparece uma por rodada para ele, sorteada e de graça. Os outros não veem
 sortE(X,rnd=Math.random){const l=this.ELX.filter(k=>k!=='mu'||!X.jaB&&!X.elx.mu);return X.elv=this.alq(X)?l[Math.floor(rnd()*l.length)]:null},
 bebeElxSo(X,O){if(!this.alq(X)||!O||X.antesD)return;const x=X.elx,cura=X.pocoes.length&&X.vida<X.max*.35?1:0,cabe=()=>this.limB(X)-(X.nb||0)-cura,todas=k=>{while(cabe()>0&&this.bebeElx(X,k));};if(cabe()>0)this.bebeElx(X,'mu');const f=Math.min(x.fo,cabe());if(f&&(f>=this.MXB-1||X.bst||O.vida<=3*(35+this.XFO*f)||X.vida<X.max*.25))todas('fo');if(x.ca>=2||X.vida<X.max*.5)todas('ca');if(cabe()>0&&x.es)this.bebeElx(X,'es',this.forte(this.visto(O)))},
 podeBeber(X){return X.pocoes.length>0&&(!X.bebeu||!!X.antesD||!!X.livre)},
 // qual poção beber: a maior que não desperdiça; se todas desperdiçam, a menor
 qual(X){const f=X.max-X.vida,b=X.pocoes.filter(p=>this.cu(p,X)<=f);return b.length?Math.max(...b):X.pocoes.length?Math.min(...X.pocoes):0},
 bebe(X,k){if(!this.podeBeber(X))return 0;this.contaB(X);const c=X.pocoes.includes(k)?k:this.qual(X);X.pocoes.splice(X.pocoes.indexOf(c),1);const g=Math.min(this.cu(c,X),X.max-X.vida);X.vida+=g;return g},
 // quanto uma poção cura naquele lugar
 cu(c,X){return Math.round(c*(this.lugar.frio||1)*(X?.cam==='alquimista'?this.ALQC:1))},
 bebeSo(X,O){let g=0;if(this.podeSang(X)&&X.max-X.vida>=this.SGM){this.contaB(X);return this.bebeS(X,this.forte(X),'atk')}this.bebeElxSo(X,O);while(this.podeBeber(X)&&X.max-X.vida>=this.cu(this.qual(X),X))g+=this.bebe(X);return g},
 guarda(X,mags,vals){this.gastaC(X,mags.filter(e=>e<4).length);if(X.antesD||X.livre)X.nfo=X.nca=X.esm=0;X.pos=null;X.meia=0;X.cargas=[...X.cargas,...vals.filter((v,i)=>mags[i]===4)].slice(0,this.MAXC)},
 // só dá para soltar com as três cargas juntas
 cheia(X){return X.cargas.length>=this.MAXC},
 CGC:1.4,carga(X,e){const n=X.cargas.length;return e<4&&n?Math.round((this.cheia(X)?this.CGC:1)*X.cargas.reduce((a,v)=>a+v+this.forca(X,e)+this.CLV*this.dado(X),0))+(X.cam==='arcanista'?n*this.pcl(X,this.ARC):0):0},
 gasta(X,e){if(!this.cheia(X))return 0;const c=this.carga(X,e);X.cargas=[];return c},
 // só o Arcanista muda os próprios dados de lugar. A ordem é uma lista: em cada posição, qual dado original vai ali
 podeOrd(X){return X.cam==='arcanista'},ordem(l){return Array.isArray(l)&&l.length===3&&[0,1,2].every(i=>l.includes(i))?[...l]:[0,1,2]},
 // o computador: contra monstro (mo), se os outros dois dados bastam para derrubar, deixa o mais forte por último e guarda; senão, bate do mais forte para o mais fraco. No duelo, abre com o mais forte ou embaralha
 ordSo(X,vals,m,s,mo,rnd=Math.random){const I=[0,1,2];if(!this.podeOrd(X)||vals.length!==3)return{o:I,m,s};m=[...m];const d=I.map(i=>mo?this.caca(vals[i],m[i],mo.el,X,1,s===i?this.carga(X,m[i]):0).dano:m[i]<4?vals[i]:0),q=[...I].sort((a,b)=>d[b]-d[a]);let o=q;
  if(mo){if(s<0&&X.cargas.length<this.MAXC&&X.vida>X.max*.35&&!m.includes(4)&&d[q[1]]+d[q[2]]>=mo.vida)m[q[0]]=4;o=[...q.filter(i=>m[i]!==4),...q.filter(i=>m[i]===4)]}else if(rnd()<.5)o=I.map(i=>[i,rnd()]).sort((a,b)=>a[1]-b[1]).map(a=>a[0]);
  return{o,m:o.map(i=>m[i]),s:s<0?-1:o.indexOf(s)}},
 // o computador decide se pula um ataque para carregar e em qual solta as cargas (s=-1: guarda). mo=monstro, ou null contra o outro mago
 especial(X,O,vals,mags,mo,rod,n,rnd=Math.random){const m=[...mags],nc=X.cargas.length,c=e=>this.carga(X,e),ord=vals.map((v,i)=>i).sort((a,b)=>vals[a]-vals[b]);let s=-1;
  if(rnd()>n+.35){if(nc<this.MAXC&&rnd()<.25)m[ord[0]]=4;if(this.cheia(X)&&rnd()<.4)s=ord[2];return{m,s}}
  if(mo){const d=vals.map((v,i)=>this.caca(v,m[i],mo.el,X,1,0).dano),t=d.reduce((a,b)=>a+b,0),k=vals.map((v,i)=>nc?this.caca(v,m[i],mo.el,X,1,c(m[i])).dano-d[i]:0),j=k.indexOf(Math.max(...k));
   if(t<mo.vida&&this.cheia(X)&&t+k[j]>=mo.vida)s=j;else if(nc<this.MAXC&&X.vida>30){const w=d.indexOf(Math.min(...d));if(t-d[w]>=mo.vida)m[w]=4}return{m,s}}
  const h=ord[2],V=this.visto(O),mata=O.vida<=this.bate(vals[h],c(m[h]),m[h],X,V);if(this.cheia(X)&&!((O.refl||O.bag.refl)&&rnd()<.4+n*.25)&&!(this.tem(O)&&rnd()<.5))s=h;
  else if(nc<this.MAXC&&X.vida>this.pior(vals[ord[0]],X,O)*this.w(X).cv&&vals[ord[0]]-this.bonus(rod)<=this.w(X).cm)m[ord[0]]=4;return{m,s}},
 // o pior golpe que X pode levar se pular o dado v: o que já se viu do outro, com as cargas dele
 pior(v,X,O){const V=this.visto(O);return Math.max(...[0,1,2,3].filter(e=>!this.calado(O,X,e)).map(e=>this.bate(v,this.cheia(O)?this.carga(V,e):0,e,V,X)).map(d=>X.primo&&d>this.limP(X)?0:d))},
 // um dado: devolve o dano de cada um e quem teve vantagem
 // o que mudou no golpe em cada passo: r.log.eu é o golpe contra A, r.log.ele o golpe contra B
 lg(r,n,f){const z={eu:r.eu,ele:r.ele};f();for(const k of['eu','ele'])if(r[k]!==z[k])r.log[k].push([typeof n==='function'?n(k,r[k]-z[k]):n,r[k]-z[k]])},
 // as parcelas de um golpe antes do elemento; a soma delas é o bate()
 partes(v,c,e,A,B){if(e>3)return[];const t=this.bate(v,c,e,A,B),l=[['dado',v],['el',this.forca(A,e)-this.eqF(A,e)],['eq',this.eqF(A,e)],['lv',this.dado(A)],['caj',this.extraC(A)],['cam',this.forcaCl(A)],['sg',this.sgF(A)],['carga',c],['casca',A.arma==='perfurante'?0:-(B.casca||0)],['def',-this.defCl(B)],['crit',this.seis(v,A)?Math.round(this.golpe(v,e,A,B)*(this.fc(A)-1))+this.fcQ(A,'critico'):0]].filter(x=>x[1]),s=t-l.reduce((a,x)=>a+x[1],0);if(s)l.push(['min',s]);return l},
 choque(v,a,b,A,B,ca=0,cb=0,vb=v){const r=this.choque1(v,a,b,A,B,ca,cb,vb);r.log={eu:[],ele:[]};r.par={eu:this.partes(vb,cb,b,B,A),ele:this.partes(v,ca,a,A,B)};r.ini={eu:r.eu,ele:r.ele};
  this.lg(r,(k,d)=>d>0?'lobo':r['desv_'+k]?'desv':r['ape_'+k]?'ape':'urso',()=>this.dom(r,A,B));this.lg(r,'caca',()=>{r.eu=this.noAnimal(r.eu,B,A);r.ele=this.noAnimal(r.ele,A,B)});this.lg(r,'es',()=>{r.eu=this.aparaE(A,b,r.eu);r.ele=this.aparaE(B,a,r.ele)});this.lg(r,'eqd',()=>{r.eu=this.seguraQ(A,b,r.eu);r.ele=this.seguraQ(B,a,r.ele)});
  this.lg(r,'meia',()=>{for(const[k,X]of[['eu',A],['ele',B]])if(X.meia&&r[k])r[k]=Math.ceil(r[k]*(1-X.meia)-1e-9)});this.lg(r,'terra',()=>{for(const[k,X]of[['eu',A],['ele',B]])r[k]=this.terra(X,r[k])});if(r.g){r.so=r.g==='eu'?r.eu:r.ele;r.men=Math.max(0,r.cheio-r.so)}
  this.lg(r,'selo',()=>{for(const[k,X]of[['eu',A],['ele',B]])if(X.selo!=null&&r[k]&&this.selR(X))r[k]=Math.ceil(r[k]*(1-this.selR(X))-1e-9)});
  this.lg(r,'primo',()=>{for(const[k,X,g]of[['eu',A,'ele'],['ele',B,'eu']]){const d=r[k];if(X.primo&&d>this.limP(X)){const f=Math.round(d*this.fura(X===A?B:A));r['p'+k]=d-f;r[k]=f;if(f)r['fu_'+k]=f;if(r.g===g)r.g=null}}});
  return r},
 // escudos primordiais à vista do outro: guardados mais o ativado, sem dizer qual
 tem(X){return X.primos+(X.primo?1:0)},
 ativa(X){if(!X.primos||X.primo)return false;X.primos--;X.grp=this.tiraR(X.rp);X.primo=true;return true},
 // bag: refletor, barreira e luneta ficam guardados até o mago usar, antes dos dados. O outro vê o que há na bag, não o que foi ativado
 podeUsar(X,k){if(k==='trans')return X.bag.trans>0&&X.atk.some(a=>a>0&&this.custoT(a)<=X.ouro);return k==='escudo'?false:k==='primo'?X.primos>0&&!X.primo:X.bag[k]>0&&!X[k==='olho'?'ve':k]},
 custoT(n){return n*this.TROCAC},
 // o elemento forte de X está preso no manto que ele já viu em O
 presa(){return false},
 transmuta(X,a,b){const n=X.atk[a];if(a===b||n<1||X.bag.trans<1||X.ouro<this.custoT(n))return 0;X.ouro-=this.custoT(n);X.bag.trans--;X.atk[a]=0;X.atk[b]+=n;X.nc[b]+=X.nc[a];X.nc[a]=0;for(const e of[a,b])X.nv[e]=this.NVC.filter(q=>X.nc[e]>=q).length;return n},
 // o computador só usa quando está preso no manto do outro, e vai para o elemento em que já é mais forte
 foraCl(X){const b=this.af(X);if(b===undefined)return-1;let m=-1;X.atk.forEach((v,e)=>{if(e!==b&&v>=5&&v<=X.atk[b]*1.3&&(m<0||v>X.atk[m]))m=e});return m},
 transSo(X,O,n=1,rnd=Math.random){const fc=this.foraCl(X);if(fc>=0&&X.bag.trans&&rnd()<.4+n*.6){const b=this.af(X),k=this.transmuta(X,fc,b);if(k)return[fc,b,k]}const V=this.visto(O);if(!X.bag.trans||!this.presa(X,V)||rnd()>.3+n*.7)return null;const a=X.atk.indexOf(Math.max(...X.atk)),b=[0,1,2,3].filter(e=>e!==a).sort((p,q)=>X.atk[q]+X.nv[q]*2-V.def[q]-X.atk[p]-X.nv[p]*2+V.def[p])[0],k=this.transmuta(X,a,b);return k?[a,b,k]:null},
 usa(X,k){if(!this.podeUsar(X,k))return false;if(k==='primo')return this.ativa(X);X.bag[k]--;if(k==='refl')X.grr=this.tiraR(X.rr);X[k==='olho'?'ve':k]=true;return true},
 usaSo(X,O,n,rnd=Math.random){this.classeSo(X,O,n,rnd);const q=O.cargas.length,p=(this.cheia(O)?.8:q>1?.35:.2)+(X.vida<30?.4:0);this.usa(X,'olho');if(X.primo)return;if(X.bag.refl&&rnd()<p*(.5+n/2))this.usa(X,'refl')},
 // o computador ativa quando o que já viu do outro permite um golpe explosivo carregado
 ativaSo(X,O,n,rnd=Math.random){if(!X.primos||X.primo)return false;const V=this.visto(O),e=V.atk.indexOf(Math.max(...V.atk)),g=this.cheia(O)?this.carga(V,e)+4:0;return g>this.PRIMO&&rnd()<.35+n*.3+(O.cargas.length===this.MAXC?.2:0)&&this.ativa(X)},
 // quanto o escudo primordial deve segurar numa rodada, pelo que X já viu de O
 barrado(X,O){const e=O.atk.indexOf(Math.max(...O.atk)),c=this.cheia(O)?this.carga(O,e):0;let t=0;for(let f=1;f<7;f++){const g=this.golpe(f,e,O,X),h=Math.ceil(g/2);t+=(.3*(g>this.PRIMO?g:0)+.45*(h>this.PRIMO?h:0))/2}return t+(c>this.PRIMO?c*.5:0)},
 choque1(v,a,b,A,B,ca=0,cb=0,vb=v){if(a===4||b===4)return{eu:b===4?0:this.bate(vb,cb,b,B,A),ele:a===4?0:this.bate(v,ca,a,A,B),g:null};if(b===(a+1)%4)return{eu:this.fraco(vb,cb,b,B,A),ele:this.bate(v,ca,a,A,B)+this.VEL,g:'eu',cheio:this.bate(vb,cb,b,B,A)};if(a===(b+1)%4)return{eu:this.bate(vb,cb,b,B,A)+this.VEL,ele:this.fraco(v,ca,a,A,B),g:'ele',cheio:this.bate(v,ca,a,A,B)};
  return{eu:this.meio(vb,cb,b,B,A),ele:this.meio(v,ca,a,A,B),g:null}},
 // tira vida. Devolve true quando a segunda chance do druida segurou a morte
 podeRena(X){return X.cam==='druida'&&!X.usouVida&&X.vida>=X.max*this.RENA},
 tira(X,d){if(X.epA){X.epd+=Math.max(0,d);return false}const v=X.vida-d;if(v>0||!X.vida||X.fin){X.vida=Math.max(0,v);return false}if(this.podeRena(X)){X.usouVida=true;X.vida=1;return true}if(this.podeCair(X)){this.viraAn(X);return false}X.vida=0;return false},
 mantos(A,B,r){const L=[[A,B,'eu','ele'],[B,A,'ele','eu']];r.rep={};r.man={};const vb=(O,d,k)=>{if(d>0&&this.tira(O,d))r.vive[k]=true},rp=L.map(([X,O,,o])=>O.vida>0&&X.vida>0&&r[o]>0?this.repete(X,r[o]):0);
  L.forEach(([X,O,k,o],i)=>{let d=rp[i];if(!d)return;const pf=Math.round(d*this.fura(X)),lz=this.gastaL(O,d-pf);if(lz){d-=lz;r['rl_'+k]=lz;const q=this.voltaL(lz,O);if(q){r['rv_'+k]=q;vb(X,q,k)}}const c=Math.min(O.cour||0,Math.max(0,d-pf));if(c>0){O.cour-=c;d-=c}r.rep[k]=d;r['rc_'+k]=c;vb(O,d,o)});
  L.forEach(([X,O,k])=>{if(r[k]>0&&!X.epA){const w=this.marca(X);if(w)r.man[k]=w}});
  L.forEach(([X,O,k,o])=>{const w=r.man[k];if(w&&w.e===1)vb(O,w.v,o)})},
// espectro do Necromante: epv vida, epf voltas, epm caiu de vez, epc segura o ataque desta rodada, epq sorte das voltas
 temEp(X){return X.cam==='necromante'&&!X.epm},forcaEp(X){return this.temEp(X)?this.masC(X,this.EPAT)+this.EPMA*X.epf:0},cobre(X){return !!X.epc&&this.temEp(X)},
 comecaEp(X,rnd=Math.random){if(!this.temEp(X))return X.epc=0;const c=rnd();X.epq=[rnd(),rnd(),rnd()];return X.epc=c<this.EPCH?1:0},
 // 0 aguentou, 1 caiu, 2 caiu e voltou mais forte
 feriEp(X,d){X.epv=Math.max(0,X.epv-d);if(X.epv)return 0;const s=X.epq.shift();if(s!=null&&s<this.EPVO){X.epf++;X.epv=this.EPVD;return 2}X.epm=1;X.epc=0;return 1},
 // com o espectro na frente, o mago não toma nada e os escudos dele ficam guardados
 aplica(...z){const P=[z[3],z[4]],K=['primo','refl','cour','luz','pedra','queima','veneno','vf','mrc'],g=P.map(X=>{if(!this.cobre(X))return null;const s=K.map(k=>X[k]);X.primo=X.refl=X.pedra=false;X.cour=X.luz=0;X.epA=1;X.epd=0;return s}),r=this.aplica0(...z);
  P.forEach((X,i)=>{if(!g[i])return;const q=i?'ele':'eu';K.forEach((k,j)=>X[k]=k==='pedra'?X[k]||g[i][j]:g[i][j]);if(r.g&&r.g!==q){r.veneno=false;if(r.efeito===1)delete r.efeito}r['epd_'+q]=X.epd;r['epz_'+q]=X.epd>0?this.feriEp(X,X.epd):0;r['epc_'+q]=1;delete X.epA;delete X.epd});return r},
 aplica0(v,a,b,A,B,ca=0,cb=0,vb=v){const p0=A.pel,p1=B.pel;for(const X of[A,B])X.pos=X.pos==null?0:X.pos+1;const gan=this.venceu(a,b);for(const X of[A,B])if(!X.pos)X.aperta=0;const r=this.choque(v,a,b,A,B,ca,cb,vb);A.aperta=gan==='ele'&&this.bicho(A,0)?1:b<4?0:A.aperta;B.aperta=gan==='eu'&&this.bicho(B,0)?1:a<4?0:B.aperta;for(const[X,O,k,e]of[[A,B,'ele',a],[B,A,'eu',b]]){if(X.sacF&&e<4){if(O.primo)r['p'+k]=(r['p'+k]||0)+X.sacF;else{r[k]+=X.sacF;r['sac_'+k]=X.sacF;r.log[k].push(['sac',X.sacF])}}X.sacF=0}if(A.lido&&r.g!=='eu'&&b<4&&a===this.forte(A)&&A.arma!=='oculto'){r.eu+=A.lido;r.lido=A.lido;r.log.eu.push(['lido',A.lido])}if(r.g){const V=r.g==="eu"?A:B;V.xpd=(V.xpd||0)+1}
  // escudo refletor: metade do golpe volta para quem atacou
  let ve=0,vl=0,le=0,ld=0;if(A.refl&&r.eu>1){vl=Math.round(this.volE(r.eu,A)*(1-this.fura(B)));r.eu-=vl;r.log.eu.push(['refl',-vl])}if(B.refl&&r.ele>1){ve=Math.round(this.volE(r.ele,B)*(1-this.fura(A)));r.ele-=ve;r.log.ele.push(['refl',-ve])}
  for(const[k,X]of[['eu',A],['ele',B]])if(r[k]&&X.pedra){r.log[k].push(['pedra',Math.ceil(r[k]/2)-r[k]]);r[k]=Math.ceil(r[k]/2);X.pedra=false;r['pedra_'+k]=true}
  if(r.eu){this.mostra(B,b,'atk');this.mostra(A,b,'def')}if(r.ele){this.mostra(A,a,'atk');this.mostra(B,a,'def')}
  const bateu={eu:r.eu,ele:r.ele};for(const[k,X]of[['eu',A],['ele',B]]){const pf=Math.round(r[k]*this.fura(X===A?B:A)),lz=this.gastaL(X,r[k]-pf);if(lz){r[k]-=lz;r['luz_'+k]=lz;r.log[k].push(['luz',-lz]);const q=this.voltaL(lz,X);if(q){r['lv_'+k]=q;if(k==='eu')le=q;else ld=q}}const c=Math.min(X.cour||0,Math.max(0,r[k]-pf));if(c>0){X.cour-=c;r[k]-=c;r['cou_'+k]=c;r.log[k].push(['cour',-c])}}
  r.abs={eu:false,ele:false};for(const[k,X,Y,e,cc]of[['eu',A,B,b,ca],['ele',B,A,a,cb]])if(this.ABS&&bateu[k]>0&&e<4&&this.manto(X)===e&&Y.arma!=='perfurante'&&X.cargas.length<this.MAXC){X.cargas=[...X.cargas,k==='eu'?vb:v];r.abs[k]=true}
  r.vive={eu:this.tira(A,r.eu+ve+ld),ele:this.tira(B,r.ele+vl+le)};r.volta={eu:ve,ele:vl};
  if(r.g){const q=r.g==='eu'?'ele':'eu',[Z,W]=r.g==='eu'?[A,B]:[B,A];if(Z.arma==='vampiro'&&Z.vida){r.roubo=Math.min(Z.max-Z.vida,r[q]>0?Math.ceil(r[q]*this.fc(Z)*(this.lugar.vamp||1))+this.fcQ(Z,'vampiro'):0);Z.vida+=r.roubo}if(Z.arma==='mercenario'){r.ouro=Math.min(this.fc(Z)*(this.lugar.roubo||1),W.ouro);W.ouro-=r.ouro;Z.ouro+=r.ouro}if(Z.arma==='veneno'&&W.vida){const vb=Math.round(this.fc(Z)*(this.lugar.veneno||1));W.vf=Math.min((W.veneno?W.vf:0)+vb,vb*this.VEMAX);W.veneno=3;r.veneno=true}}
  if(r.g){const[X,Y,e]=r.g==='eu'?[A,B,a]:[B,A,b];if(this.mestre(X,e)&&Y.vida>0&&X.vida>0){r.efeito=e;if(e===0){r.cura=Math.min(3,X.max-X.vida);X.vida+=r.cura}if(e===1)Y.queima+=3;if(e===2)X.ve=true;if(e===3)X.pedra=true}}
  if(r.peu)this.quebra(A);if(r.pele)this.quebra(B);for(const[X,O,e,k]of[[A,B,a,'ele'],[B,A,b,'eu']]){const es=X.est;X.est=0;if(X.fin||O.vida<=0)continue;let d=0;if(X.cam==='bruxo'){const n=this.marcasB(X,O,e<4&&r[k]>0&&!O.epA),n0=O.mrc;d=this.marcaB(X,O,e<4&&r[k]>0&&!O.epA,es&&e<4);if(d)r['mal_'+k]=d,r['mrs_'+k]=n;else if(O.mrc>n0)r['mrc_'+k]=1}if(X.cam==='necromante'&&X.pos===2&&X.vida>0){const n=this.forcaEp(X);if(n){r['nec_'+k]=n;d+=n}}{const n0=X.rai,f=this.raio(X,X===A?v:vb);if(f||X.rai!==n0)r['rai_'+k]=1;if(f){r['tem_'+k]={d:f};d+=f}}if(X.cam==='piromante'&&X.vida>0){const f=this.caiMt(X,O);if(f){r['met_'+k]={d:f};d+=f}if(this.cresceMt(X,O,e===1&&r[k]>0&&r.g!==k))r['mec_'+k]=1}if(d){const v=this.tira(O,d);if(v)r.vive[k]=true}}this.mantos(A,B,r);if(A.pel&&!p0)A.esp=this.escolheAn(A,B);if(B.pel&&!p1)B.esp=this.escolheAn(B,A);if(a<4)A.buf=0;if(b<4)B.buf=0;return r},
 // força do dragão (antes tempestade): da rodada do dragão em diante todos os dados ganham um bônus crescente, igual para os dois, para a luta sempre acabar
 FORCA:8,bonus(){return 0},
 // monstros a partir da rodada 5, uma sim, uma não. Uma rodada antes, cada mago escolhe o elemento do monstro que o outro vai enfrentar; o nível, cada um escolhe o seu, na hora da luta
 // os três têm a mesma força. Todos dão OUROM de ouro e XPM de experiência; cada um soma o seu prêmio (tipo), que cai conforme os ataques usados: até 3, 4 ou 5, 6 ou mais
 OUROM:25,XPM:6,CRIM:2,BICHOS:[{nome:'Lobo',nivel:1,tipo:'cri',t:[4,3,1]},{nome:'Orc',nivel:2,tipo:'ouro',t:[35,25,10]},{nome:'Dragão',nivel:3,tipo:'xp',t:[7,4,1]}].map(b=>({...b,dano:2,v0:9,v1:4.3})),
 faixa(h){return h<=3?0:h<=6?1:2},
 temMonstro(rod){return rod>2&&rod%2===1},
 MVK:1.5,MVR:.07,MD0:5,MDR1:1,monstro(k,el,rod){const b=this.BICHOS[k],vida=Math.round((b.v0+b.v1*rod)*(this.MVK+this.MVR*rod)*(this.lugar.bruta||1)*(this.lugar.mv||1));return{...b,dano:b.dano+this.MD0+Math.round(this.MDR1*rod)+(this.lugar.md||0),el,el0:el,s:this.vb?.[el*3+k]||0,dono:true,vida,max:vida,h:0}},
 troEl(e,x){return(e+1+Math.floor(x*3))%4},
 podeSer(mo,X,i){return!mo.muda||!i?[mo.el]:[0,1,2,3]},
 // área de caça: três criaturas, uma mais forte que a outra. c = qual delas (0 a 2), k = reino
 VCACA:100,FERAV:[[34,84,150],[46,115,190],[52,130,220],[56,140,235],[60,150,250]],FERAD:[[8,15,22],[11,20,30],[13,24,36],[14,26,38],[15,28,41]],
 fera(c,el,k){const v=this.FERAV[k][c];return{...this.BICHOS[c],el,vida:v,max:v,dano:this.FERAD[k][c],h:0}},
 cartasCaca(rnd=Math.random){return this.baralho(rnd).filter(c=>c.ops||c.mina||c.peca)},
 // sorte dos três golpes (1 a 6), igual para os dois; soma ao dano do monstro
 golpes(rnd=Math.random){return[0,1,2].map(()=>1+Math.floor(rnd()*6))},
 // um dado contra o monstro (m = elemento dele, f = força do golpe). Vencer dobra o dano e corta a ferida; perder corta o dano e dobra a ferida
 golpeia(v,e,mo,X,f,c=0){const r=this.golpeia0(v,e,mo,X,f,c),rp=e<4?this.repete(X,r.dano):0;if(rp){r.dano+=rp;r.rep=rp}{const n=this.marcasB(X,mo,e<4&&r.dano>0),m=this.marcaB(X,mo,e<4&&r.dano>0,X.est&&e<4);X.est=0;if(m){r.dano+=m;r.mal=m;r.mrs=n}}{const n0=X.rai,f=this.raio(X,v);if(f||X.rai!==n0)r.rai=1;if(f){r.dano+=f;r.tem=f}}{this.herdaMt(X,mo);const f=this.caiMt(X,mo);if(f){r.dano+=f;r.met=f}if(this.cresceMt(X,mo,e===1&&r.dano>0&&mo.el!==0))r.mec=1;if(X.cam==='piromante')X.mtk=mo.vida-r.dano<=0&&mo.met?[mo.met,mo.mef]:null}X.aperta=e<4&&e===(mo.el+1)%4&&this.bicho(X,0)?1:0;if(mo.muda){mo.el=this.troEl(mo.el,mo.sq.shift());while(mo.sq.length<3)mo.sq.push(Math.random())}return r},
 golpeia0(v,e,mo,X,f,c=0){const r=this.caca(v,e,mo.el,X,f,c);if(mo.def&&r.dano)r.dano=Math.max(1,r.dano-mo.def);if(mo.fk&&X.arma===mo.fk&&r.dano)r.dano=Math.round(r.dano*1.25);return this.segura(X,r)},
 segura(X,r){r.volta=0;if(this.bicho(X,2)&&X.pos===0&&r.leva){r.leva=0;r.desv=1}if(this.bicho(X,0)&&X.pos&&X.aperta&&r.leva){r.leva=Math.ceil(r.leva*(1-this.APERTO));r.ape=1}if(X.meia)r.leva=Math.ceil(r.leva*(1-X.meia)-1e-9);r.leva=this.terra(X,r.leva);if(this.cobre(X)&&r.leva){r.epl=r.leva;r.leva=0;r.cou=0;return r}if(X.primo&&r.leva>this.limP(X)){r.blv=r.leva;r.leva=0;r.bl=true;return r}if(X.refl&&r.leva>1){r.volta=this.volE(r.leva,X);r.leva-=r.volta}r.luz=this.gastaL(X,r.leva);r.leva-=r.luz;r.lv=this.voltaL(r.luz,X);r.volta+=r.lv;r.cou=Math.min(X.cour||0,r.leva);r.leva-=r.cou;return r},
 // o Primordial só adianta se o pior golpe do monstro passar do limite
 adianta(X,k,mo){return k!=='primo'||[0,1,2,3].some(e=>this.caca(1,e,mo.el,X,mo.dano+6).leva>this.limP(X))},
 fimLeva(X){X.epc=0;X.primo=X.refl=false;X.pos=null;X.meia=0;return this.rega(X)},forcaCl(X){switch(X.cam){case'feiticeiro':return this.pcl(X,this.FEIA);case'arcanista':return X.pos===2?this.pcl(X,this.ARC3):0;case'cronomante':return this.masC(X,Math.min(this.CROM,this.CRO0+this.CROK*(X.r0||0)));case'alquimista':return this.masC(X,this.XFO*(X.nfo||0))+(X.bst?this.XMA:0)}return 0},
 caca(v,e,m,X,f,c=0){const r=this.caca1(v,e,m,X,f);if(e<4)r.dano=Math.ceil((r.dano*(X.arma==='critico'&&v===this.topo(X)?this.fc(X):1)+(v===this.topo(X)?this.fcQ(X,'critico'):0)+c)*(X.arma==='cacador'?this.fc(X):1))+this.sgF(X)+this.forcaCl(X)+this.ben(X)*this.DRDA+(X.pos===2?this.forcaEp(X):0);if(e<4)X.buf=0;return r},
 // a carga (c) entra inteira, sem dobrar com a vantagem
 caca1(v,e,m,X,f){const g=this.seguraQ(X,m,this.aparaE(X,m,Math.max(1,f-this.prot(X,m)+this.fraqueza(X,m)-this.defCl(X))));if(e===4)return{dano:0,leva:g};const d=v+this.dado(X)+this.forca(X,e)+this.furia(X);return m===(e+1)%4?{dano:d*2,leva:Math.ceil(g/2)}:e===(m+1)%4?{dano:this.bicho(X,1)?d+this.ACUADO:Math.floor(d/2),leva:this.bicho(X,3)?g:g*2}:{dano:d,leva:g}},
 vale(v,e,X,mo,i=0){const l=this.podeSer(mo,X,i);if(l.length>1)return l.reduce((a,m)=>a+this.vale(v,e,X,{...mo,muda:0,el:m}),0)/4;const z=X.buf,r=this.caca(v,e,l[0],X,mo.dano+3.5);X.buf=z;return r.dano-(X.vida<15?1.2:.5)*r.leva},
 cacador(vals,X,mo,n,rnd=Math.random){const p0=X.pos,l=vals.map((v,i)=>{X.pos=i;const w=[0,1,2,3].map(e=>this.vale(v,e,X,mo,i)+(1-n)*rnd()*9);return w.indexOf(Math.max(...w))});X.pos=p0;return this.preso(X,l)},
 // a luta vai até o monstro cair ou o mago fugir. mo.h = ataques já usados. Fugiu: até metade do ouro básico, conforme o dano
 // ---- dragão: elemento neutro, os dois magos juntos. Celestial aguenta mais, Abissal bate mais. Os dois entram com a vida cheia e cada um volta com o prejuízo: perdeu metade na luta, fica com metade da vida que tinha
 RDRAG:11,DRAG:{celestial:{golpes:10,fr:.125,nome:'Dragão Celestial'},abissal:{golpes:8,fr:.16,nome:'Dragão Abissal'}},DOURO:75,DXP:14,DPR:{celestial:{dano:{escudo:1},fim:{refl:1},menos:{primo:1},apoio:{cura:1}},abissal:{dano:{esca:10},fim:{carga:3},menos:{selo:1},apoio:{ouro:80}}},DRJ:[.02,.08,.2],GRR:[0,1,6,11,16],CDSR:50,CDEX:70,SGV:200,SGA:30,SGC:10,VDR:.35,MDR:1.5,
 DRDA:3,DRDD:3,DRDV:[0,.05,.26],ben(X){return X.antesD?X.ben||0:0},
 regaD(P,mo){const g=[0,0];P.forEach((X,k)=>{if(X.cam==='clerigo'&&X.vida>0)g[k]+=this.curaL(X)});P.forEach((X,k)=>{if(X.cam!=='druida'||X.vida<=0)return;P.forEach((Y,j)=>{if(Y.vida<=0)return;const v=Math.min(Y.max-Y.vida,this.pcl(X,this.DRUC));Y.vida+=v;g[j]+=v;if(j!==k)mo.st.cura[k]+=v})});return g},
 ehDragao(rod){return rod===this.RDRAG},
 sorteia(rnd=Math.random){return rnd()<.5?'celestial':'abissal'},
 dragao(tipo,A,B){A.ben=B.ben=(A.cam==='druida')+(B.cam==='druida');const d=this.DRAG[tipo],m=X=>3.5+this.dado(X)+Math.max(...[0,1,2,3].map(e=>this.forca(X,e))),vida=Math.round(d.golpes*(m(A)+m(B))*(1+this.DRDV[A.ben])*(A.jo||B.jo?1.2:1));return{dr:tipo,sf:A.jo||B.jo?this.SOPH:this.SOPF,tipo:'xp',mf:[m(A),m(B)],t:[0,0,0],nivel:3,el:9.5,vida,max:vida,h:0,dano:Math.round((A.max+B.max)/2*d.fr),st:{dano:[0,0],tomou:[0,0],cura:[0,0],fim:-1}}},
 // o golpe do dragão pega os dois com a mesma força; cada um reduz com o que preparou
 sofre(X,f){let g=Math.max(1,f-this.defCl(X)-this.ben(X)*this.DRDD),bl=false,volta=0;if(X.meia)g=Math.ceil(g*(1-X.meia)-1e-9);g=this.terra(X,g);if(this.cobre(X))return{leva:0,epl:g,bl,volta,cou:0};if(X.primo&&g>this.limP(X))return{leva:0,bl:true,volta,cou:0};if(X.refl&&g>1){volta=this.volE(g,X);g-=volta}const luz=this.gastaL(X,g);g-=luz;const lv=this.voltaL(luz,X);volta+=lv;const cou=Math.min(X.cour||0,g);return{leva:g-cou,bl,volta,cou,luz,lv}},
 // fere o dragão e devolve o que saiu; k = quem bateu
 fereDragao(mo,X,k,d){const q=Math.min(mo.vida,d);mo.vida-=q;mo.st.dano[k]+=q;if(q&&mo.vida<=0)mo.st.fim=k;return q},
 // cajados que valem no dragão além do dano: o Vampiro cura uma parte
 suga(X,d){if(X.arma!=='vampiro'||!d)return 0;const g=Math.min(X.max-X.vida,Math.ceil(d*this.fc(X)*this.VDR)+this.fcQ(X,'vampiro'));X.vida+=g;return g},
 // poção dada ao outro mago
 socorre(X,Y,mo,k){const g=this.bebe({pocoes:X.pocoes,vida:Y.vida,max:Y.max});Y.vida+=g;mo.st.cura[k]+=g;return g},
 entra(X){X.antesD={c:[...X.cargas],p:X.vida/X.max,f:1,u:X.usouVida};X.vida=X.max},
 VMIN:.1,fere(X){X.antesD.f=X.vida/X.max},
 sai(X){const a=X.antesD;X.vida=Math.max(1,Math.round(X.max*Math.max(a.p*a.f,Math.min(a.p,this.VMIN))));X.usouVida=a.u;X.salvo=X.primo=X.refl=false;delete X.antesD},
 encaixa(X){let n=0;while(!X.jo&&X.rara&&X.arma&&X.nl<=this.NLMAX){X.rara--;X.nl++;X.temRara=(X.temRara||0)+1;n++}return n},
 // quatro prêmios: mais dano, último golpe, menos dano tomado e mais apoio. Empate vale para os dois; ninguém apoiou, ninguém ganha
 premios(mo){const s=mo.st,q=(l,f)=>l[0]===l[1]?2:f(l[0],l[1])?0:1;return{dano:q(s.dano,(a,b)=>a>b),fim:s.fim,menos:q(s.tomou,(a,b)=>a<b),apoio:s.cura[0]+s.cura[1]?q(s.cura,(a,b)=>a>b):-1}},
 SORTECAJ:[[2,.4],[3,.4],[4,.2]],
 sorteCaj(rnd=Math.random){let x=rnd();for(const[n,q]of this.SORTECAJ){x-=q;if(x<0)return n}return 3},
 CAJI:5,ganhaCaj(X,k,n){if(X.jo){const j=X.jo;this.poeQ(j,k,1,this.grauD(n));if(!this.cabe(j,this.grauD(n)))return;delete j.gu[k];j.arma=k;this.empunha(X,k);return}X.arma=k;X.nl=n},
 // na história, o cajado da classe luta pelo menos como R3
 empunha(X,k){X.nl=Math.max(X.jo.caj[k],this.CAJCL[X.cam]===k?this.grauV(this.NCL):0);X.arma=k},
 // cajado pronto e Primordial inteiro são raros: na maioria das vezes vêm em pedaços
 DCAJ:.35,DPRI:.35,DPED:2,
 // quantos critérios cada um venceu. Empate conta para os dois
 placarD(p){return[0,1].map(k=>['dano','fim','menos','apoio'].filter(x=>p[x]===k||p[x]===2).length)},
 // raridade do que o dragão solta: 4 = EX, 3 = SR. No duelo é sempre EX para quem colaborou mais e SR para o outro. Na história é raro: 2% EX, 8% SR e 20% R; no resto das vezes vem comum (0)
 rarD(X,mais,rnd){if(!X.jo)return mais?4:3;const x=rnd();const[a,b,c]=this.DRJ;return x<a&&mais?4:x<a+b?3:x<a+b+c?2:0},
 // na história: pedaços e nível da peça do dragão, sempre acima do que os monstros do reino soltam
 pedD(X){return X.jo?this.DPED*this.valeG(this.faixaR(this.lugar.rk)[1]):this.DPED},grauD(n){return Math.max(this.GRR[n],this.faixaR(this.lugar.rk)[1]+1)},
 pecaD(X,mais,rnd){const j=X.jo,s=this.EQS[Math.floor(rnd()*6)],f=this.forte(X),c=j.cam&&rnd()<.5?j.cam:String(f<0?Math.floor(rnd()*4):f);return this.recebeQ(j,s+c,this.grauD(this.rarD(X,mais,rnd)))},
 pagaDragao(A,B,mo,rnd=Math.random){this.fere(A);this.fere(B);const p=this.premios(mo),pl=this.placarD(p),sc=rnd(),si=rnd(),r=[A,B].map((X,k)=>{const w={ouro:0,cri:0,esca:0,refl:0,escudo:0,primo:0,cura:0,carga:0,selo:0},D=this.DPR[mo.dr],mais=pl[k]>pl[1-k];for(const x in D)if(p[x]===k||p[x]===2)for(const q in D[x])w[q]+=D[x][q];w.ouro=Math.round((this.DOURO+w.ouro)*(X.arma==='mercenario'?this.MDR:1));return{...w,xp:this.DXP,caj:this.rarD(X,mais,()=>sc),it:this.rarD(X,mais,()=>si),el:this.forte(X),...(X.jo&&!X.ia&&!k?{pc:this.pecaD(X,mais,rnd)}:{})}});
  [A,B].forEach((X,k)=>{const z=r[k],so=X.ia||(k&&!this.pvp),g=this.GRR[z.it];if(z.primo){X.primos++;if(g)X.rp.push(g)}if(z.refl){X.bag.refl++;if(g)X.rr.push(g)}if(z.selo){X.pesc+=this.PESC;if(g)X.rs.push(g)}if(z.escudo)X.cour=(X.cour||0)+(!g?this.courM(X):X.jo?this.COUR[g-1]:z.it>3?this.CDEX:this.CDSR);for(let i=0;i<z.cura;i++)X.pocoes.push(this.CURA2);X.sang++;if(z.esca){if(so)X.atk[z.el]+=z.esca*this.ESV;else X.esca+=z.esca}if(z.carga)X.cargas=[...X.cargas,...Array(z.carga).fill(6)].sort((a,b)=>b-a).slice(0,this.MAXC);if(so){const q=X.arma||this.CAJCL[X.cam]||'perfurante';if(z.caj)this.ganhaCaj(X,q,z.caj);else X.ped[q]=(X.ped[q]||0)+this.DPED}z.lv=this.recebe(X,z,z.el,so?'atk':'solto');this.sai(X);if(so&&X.max-X.vida>=this.SGM)this.bebeS(X,this.forte(X),'atk')});return{p,r,pl}},
 // Sangue de dragão: só o dragão solta. Cura 200 exatos, soma 30 nos golpes da rodada e dá 10 cristais do elemento escolhido. Logo depois da luta não conta como a poção da rodada
 SGM:100,
 // carga do cajado SR ou EX
 CJE:30,CJG:3,CJO:20,CJC:4,raroC(X){return!!X.arma&&X.nl>=(X.jo?11:3)},fraco1(X){return X.jo?5:1},
 vazioC(X){return!!X.esg&&X.esk===X.arma},// o cajado está sem carga, valendo como comum
 cargaC(X){return this.raroC(X)?X.enk===X.arma+X.nl?X.en:this.CJE:0},
 gastaC(X,n){if(X.esg&&X.esk!==X.arma)X.esg=0;if(!this.raroC(X))return;X.en=Math.max(0,this.cargaC(X)-n*this.CJG);X.enk=X.arma+X.nl;if(!X.en){X.esg=X.nl;X.esk=X.arma;X.enk='';X.nl=this.fraco1(X)}},
 podeRec(X,q='o'){return(this.vazioC(X)||this.raroC(X)&&this.cargaC(X)<this.CJE)&&(q==='o'?X.ouro>=this.CJO:Math.max(...X.atk)>=this.CJC)},
 recarrega(X,q='o'){if(!this.podeRec(X,q))return false;if(q==='o')X.ouro-=this.CJO;else X.atk[X.atk.indexOf(Math.max(...X.atk))]-=this.CJC;if(this.vazioC(X)){X.nl=Math.max(X.nl,X.esg);X.esg=0}X.en=this.CJE;X.enk=X.arma+X.nl;return true},
 podeSang(X){return X.sang>0&&(!X.bebeu||!!X.antesD||!!X.livre)},
 bebeS(X,e,onde='solto'){if(!(X.sang>0))return-1;X.sang--;X.sgr=1;const g=Math.min(this.SGV,X.max-X.vida);X.vida+=g;X[onde][e]+=this.SGC;X.pend.push([[e,this.SGC]]);return g},
 sgF(X){return X.sgr?this.SGA:0},
 SABO:.6,PMO:.4,PIG:.6,
 esforco(mo){const f=[0,1].map(k=>(mo.st.dano[k]+mo.st.cura[k])/mo.mf[k]),x=Math.max(...f)||1;return f.map(v=>v/x)},
 // devolve quem lutou abaixo da própria força (0 ou 1), ou -1
 perdeDragao(A,B,mo){const f=this.esforco(mo),q=f.findIndex(v=>v<this.SABO);[A,B].forEach((X,k)=>{const v=X.antesD.p,c=X.antesD.c;X.antesD.f=1;this.sai(X);X.cargas=c;const p=q<0?this.PIG:q===k?this.PMO:1;X.ouro=q<0?Math.floor(X.ouro/2):q===k?0:X.ouro;X.vida=Math.max(1,Math.round(X.max*v*p))});return q},
 // o computador no dragão: prepara escudo, bebe e socorre
 SOPF:2.4,SOPH:2,
 // puxa o ar no terceiro dado, a não ser que um golpe comum já derrube alguém
 puxaD(mo,P,i){if(i!==2||mo.ar||mo.vida<=0||P.some(X=>X.vida+(X.cour||0)+(X.luz||0)<=mo.dano+3))return false;mo.ar=1;return true},
 // força do próximo golpe, sem contar o dado; soltaD devolve a força e gasta o ar
 forcaD(mo){return Math.round(mo.dano*(mo.ar?mo.sf||this.SOPF:1))},soltaD(mo){const f=this.forcaD(mo);mo.ar=0;return f},
 // o maior estrago que os três próximos golpes podem fazer em cada um
 piorD(mo){return mo.ar?this.forcaD(mo)+mo.dano+12:mo.dano*2+12},
 // o computador guarda o escudo para o sopro forte, ou usa antes se a vida estiver no fim
 preparaD(X,mo){this.classeMo(X);if(mo.ar||X.vida<=this.piorD(mo))this.usa(X,'primo')||this.usa(X,'refl')},
 apoiaD(X,Y,mo,k){const pior=Math.ceil(this.piorD(mo)/3),ev=[];for(let z=0;z<3&&X.pocoes.length;z++){if(X.vida<=pior*2&&X.vida<=Y.vida)ev.push(['bebe',this.bebe(X)]);else if(Y.vida<=pior*3&&Y.vida<X.vida)ev.push(['socorre',this.socorre(X,Y,mo,k)]);else if(X.max-X.vida>=this.qual(X)*4&&Y.vida>pior*4)ev.push(['bebe',this.bebe(X)]);else break}return ev},
 magiasD(X,O,v,mo,rod,n){return this.especial(X,O,v,this.cacador(v,X,mo,1),mo,rod,1)},
 entrega(mo){return mo.vida>0&&mo.dono?{ouro:this.OUROM,xp:0,cri:this.CRIM}:null},
 premio(mo){const z=this.lugar.feras,g0=this.premioB(mo);if(z)for(const q in g0)g0[q]=Math.round(g0[q]*z);return g0},
 premioB(mo){const g={ouro:this.OUROM,xp:this.XPM,cri:this.CRIM};if(mo.vida>0)return{ouro:Math.floor(g.ouro/2*(1-mo.vida/mo.max)),xp:0,cri:0};g[mo.tipo]+=mo.t[this.faixa(mo.h)];return g},
 // os cristais são do elemento do monstro. onde = 'solto' (quem joga distribui) ou 'atk' (computador)
 recebe(X,g,el,onde){X.ouro+=g.ouro;if(g.cri){X[onde][el]+=g.cri;X.pend.push([[el,g.cri]])}return this.ganhaXp(X,g.xp)},
 // experiência: a cada XPL, um level (até 5). Cada level dá +20 de vida e +1 em cada dado lançado, já curada
 XPL:12,LEVELMAX:6,VIDAL:30,LVD:1,
 ganhaXp(X,x){if(X.jo){const j=X.jo;let n=0;X.xp=j.xp+=x;while(j.nj<this.NJMAX&&j.xp>=this.xpJ(j.nj+1)){j.nj++;n++;X.max+=this.VJL;X.vida+=this.VJL;const g=this.grau(j.nj);if(g>X.level){X.level=g;const v=X.cam==='druida'&&g>3?this.DRU[g-3]||0:0;X.max+=v;X.vida+=v}}return n}X.xp+=x;let n=0;while(X.level<this.LEVELMAX&&X.xp>=this.XPN[X.level]){X.level++;const v=this.VIDAL+(X.cam==='druida'?this.DRU[X.level-3]:0);X.max+=v;X.vida+=v;n++}return n},
 pcl(X,l){return this.masC(X,l[Math.max(0,X.level-3)])},masC(X,v){return v>0&&X.eqc?v+X.eqc:v},
 // o computador escolhe o elemento do monstro do outro só pelo que já viu dele
 solta(O,rod,n,rnd=Math.random){const V=this.visto(O),w=[0,1,2,3].map(el=>{const mo=this.monstro(1,el,rod);return Math.max(...[0,1,2,3].map(e=>this.vale(3.5,e,V,mo)))+(V.atk[el]>0&&V.atk[el]===Math.max(...V.atk)?3*n:0)+(1-n)*rnd()*12+rnd()*.1});return w.indexOf(Math.min(...w))},
 // e qual dos três prêmios buscar, pelo que falta a ele e por quantos ataques vai precisar
 // quanto ainda custa em vida derrotar o monstro (contas pela média)
 mediaMo(X,mo){const z=X.buf,b=mo.muda?X.atk.indexOf(Math.max(...X.atk)):this.cacador([3.5],X,mo,1)[0],l=(mo.muda?[0,1,2,3]:[mo.el]).map(m=>this.caca(3.5,b,m,X,mo.dano+3.5));X.buf=z;return{b,dano:l.reduce((a,x)=>a+x.dano,0)/l.length,leva:l.reduce((a,x)=>a+x.leva,0)/l.length}},
 custo(X,mo){const c=this.mediaMo(X,mo),b=c.b;return c.leva*Math.max(0,Math.ceil((mo.vida-this.carga(X,b))/c.dano)-1)},
 lucro(X,mo){const c=this.custo(X,mo);if(c>X.vida*.75)return 1.5-X.vida*.6;const{b,dano:d}=this.mediaMo(X,mo),p=mo.t[this.faixa(mo.h+Math.max(1,Math.ceil((mo.vida-this.carga(X,b))/d)))],falta=Math.max(0,this.XPN[this.LEVELMAX-1]-X.xp),xp=this.w(X).xp*.5,bom=mo.tipo==='ouro'?p*.37*(X.ouro>60?.7:1.05):mo.tipo==='cri'?p*4.2*(X.atk[mo.el]===Math.max(...X.atk)?1.3:X.atk[(mo.el+1)%4]>0?.9:1):Math.min(p,Math.max(0,falta-this.XPM))*xp;return 4+Math.min(this.XPM,falta)*xp+bom-c*(X.vida<25?1.8:this.w(X).fe)},
 nivel(X,el,rod,n,rnd=Math.random){this.classeMo(X);const w=[0,1,2].map(k=>this.lucro(X,this.monstro(k,el,rod))+(1-n)*rnd()*14);return w.indexOf(Math.max(...w))},
 // acabaram os três dados e o monstro está vivo: o computador continua (true) ou foge. Fugir é sempre decisão do mago, nunca obrigatório
 // o próximo golpe pode matar? (só se este ataque não derrubar o monstro antes)
 risco(v,e,X,mo,c=0){const z=X.buf,r=this.golpeia0(v,e,mo,X,mo.dano+6,c);X.buf=z;return r.dano<mo.vida&&r.leva>=X.vida},
 segue(X,mo,n,rnd=Math.random){return X.vida>1&&this.lucro(X,mo)+(1-n)*(rnd()*16-8)>this.premio(mo).ouro*.4},
 // fim da rodada: queimadura e veneno (3 rodadas)
 // caminhos: ao chegar ao level LVCAM cada mago escolhe um, uma vez só, e o outro vê qual (menos o elemento do feiticeiro)
 // desempate: um dado só, sem proteções da rodada, para sempre haver um vencedor
 desempate(A,B){for(const X of[A,B]){X.fin=true;X.vida=1;X.primo=X.refl=false;X.cour=X.luz=0;X.selo=null}},
 abre(X){return[...this.CAMINHOS]},
 podeCam(X){return!X.cam&&!X.jo&&X.level>=this.LVCAM},podeCamJ(j){return!j.cam&&!!j.pb},viraJ(j,c,ab=this.CAMINHOS){if(!ab.includes(c)||j.cam||!this.podeCamJ(j))return false;j.cam=c;return true},
 segueCam(X,cam,e){X.cam=cam;X.r0=0;X.buf=0;if(cam==='xama'){X.pel=0;X.max=Math.round(X.max*this.XAV);X.vida=Math.max(1,Math.round(X.vida*this.XAV))}const v=cam==='druida'?this.DRU.slice(0,Math.max(1,X.level-2)).reduce((a,b)=>a+b,0):cam==='feiticeiro'?-this.FEIV:0;X.max+=v;X.vida=Math.max(1,Math.min(X.max,X.vida+v));if(X.arma&&X.arma===this.CAJCL[cam])X.nl=Math.max(X.nl,X.jo?this.grauV(this.NCL):this.NCL)},
 camSo(X,O,n,rnd=Math.random){const w={feiticeiro:X.vida<30?0:1,druida:X.vida<X.max-15?1.2:.8,guardiao:1,arcanista:X.cargas.length>1?1.4:.7},fo=X.atk.indexOf(Math.max(...X.atk)),k=this.abre(X).filter(c=>c==='xama'||this.AFEL[c]===fo),q=this.w(X).cam;for(const x of k)w[x]??=1;if(q)for(const x of k)w[x]=w[x]>0?Math.exp((q[x]||0)*2):0;let t=rnd()*k.reduce((a,c)=>a+w[c],0),c=k[0];for(const x of k){c=x;t-=w[x];if(t<0)break}this.segueCam(X,c,X.atk.indexOf(Math.max(...X.atk)));return c},
 // Clérigo: luz = quanto o escudo de luz ainda segura; luzg = quanto entrou na última cura. Ela devolve sozinha metade do que segura
 voltaL(n,X){return this.setCle(X)?n:Math.floor(n/2)},
 // poder do set completo do Clérigo: a luz devolve tudo o que segura
 setCle(X){return X.cam==='clerigo'&&!!X.jo?.us&&this.vestidoS(X.jo,'clerigo').n===6},
 gastaL(X,d){const n=Math.min(X.luz||0,Math.max(0,d));if(n)X.luz-=n;return n},
 // com mais da metade da vida a cura do fim da rodada vira luz, até o limite; com menos, cura a vida
 curaL(X){const n=this.pcl(X,this.CLC);X.luzg=0;if(X.vida*2>X.max){X.luzg=Math.max(0,Math.min(n,this.CLX-(X.luz||0)));X.luz=(X.luz||0)+X.luzg;return 0}const v=Math.min(n,X.max-X.vida);X.vida+=v;return v},
 rega(X){if(X.cam==='clerigo'&&X.vida>0)return this.curaL(X);if(X.cam!=='druida'||X.vida<=0)return 0;const v=X.vida;X.vida=Math.min(X.max,v+this.pcl(X,this.DRUC));return X.vida-v},
 fimRodada(X){X.epc=0;X.r0=(X.r0||0)+1;X.buf=0;this.zeraB(X);X.nfo=X.nca=X.esm=0;X.sgr=0;if(X.bst)X.bst--;const q=X.queima,v=X.veneno?X.vf:0;X.queima=0;if(v)X.veneno--;X.primo=false;X.refl=false;X.selo=null;const cl=Math.min(this.lugar.calor||0,Math.max(0,X.vida-q-v-1)),vive=this.tira(X,q+v+cl),cu=this.rega(X),xp=X.vida?this.XPD+(X.xpd||0):0,lv=xp?this.ganhaXp(X,xp):0;X.xpd=0;X.salvo=false;X.hoje={};X.pos=null;X.meia=0;return{q,v,vive,xp,lv,cl,cu}},
 // quanto um escudo elemental valeria agora para X, e de qual elemento
 ameaca(X,O){const f=[0,1,2,3].map(e=>Math.max(0,3.5+this.dado(O)+this.forca(O,e)-X.def[e])),t=f.indexOf(Math.max(...f)),so=O.atk.reduce((a,b)=>a+b,0);return{e:t,v:f[t]*.25*(O.atk[t]+1)/(so+1)+O.cargas.length*.4}},
 montaEscudo(X,e){if(X.pesc<this.PESC||X.selo!==null)return false;X.pesc-=this.PESC;X.grs=this.tiraR(X.rs);X.selo=e;return true},
 escudaSo(X,O,n,rnd=Math.random){if(X.pesc<this.PESC||X.selo!==null||O.pel)return false;const V=this.visto(O),e=V.atk.indexOf(Math.max(...V.atk)),s=V.atk.reduce((a,b)=>a+b,0),q=V.atk[e]/(s||1);return V.atk[e]>=5&&rnd()<(q>.45?.5:.2)*(.5+n*.8)+(O.cargas.length?.25:0)?this.montaEscudo(X,e):false},
 // desmontar devolve VOLTA peças por nível, a metade. Montar outro por cima também, porque o antigo é desmontado
 volta(X){return X.arma?this.VOLTA*X.nl:0},
 desmonta(X){if(!X.arma||X.jo)return false;if(X.temRara){X.temRara--;X.rara=(X.rara||0)+1;X.nl--}X.pecas+=this.volta(X);X.arma=null;X.nl=0;return true},
 // peças ficam sempre à venda na loja por VLOJA, quantas o mago quiser. Mais PECAS peças e o ouro da forja sobem o cajado um nível, até NLMAX
 // elemento forte: onde há mais cristais no ataque; sem nenhum, o da classe
 forte(X){const n=Math.max(...X.atk);return n>0?X.atk.indexOf(n):this.af(X)??0},
 // cristal e poções: um de cada por rodada. Peça: quantas quiser
 custa(k){return{peca:this.VLOJA,esc:{primo:this.VPRIMO,refl:this.VREFL,escudo:this.VCOUR,pesc:this.VPESC,trans:this.VTRANS}[this.VIT],p1:10,p2:20,...this.VELX}[k]},
 podePrat(X,k){if(this.ELX.includes(k)&&(!this.alq(X)||k!==X.elv))return false;if(X.jo&&k==='peca'||k==='esc'&&this.VIT==='escudo'&&this.inteira(X))return false;return X.ouro>=this.custa(k)&&!X.hoje?.[k]},
 pega(X,k,onde='solto'){if(!this.podePrat(X,k))return false;if(k==='peca')return this.loja(X);(X.hoje=X.hoje||{})[k]=1;if(k==='esc'){X.ouro-=this.custa(k);const v=this.VIT;if(v==='primo')X.primos++;else if(v==='pesc')X.pesc++;else if(v==='escudo')this.poeC(X);else X.bag[v]++;return true}X.ouro-=this.custa(k);if(this.ELX.includes(k)){X.elx[k]++;return true}X.pocoes.push(k==='p1'?this.CURA1:this.CURA2);return true},
 cristal(X,onde='solto'){if(X.ouro<this.VCRI)return false;const e=this.forte(X);X.ouro-=this.VCRI;X[onde][e]+=this.NCRL;X.nc[e]++;X.nv[e]=Math.max(X.nv[e],this.NVC.filter(n=>X.nc[e]>=n).length);X.pend.push([[e,this.NCRL]]);return true},
 loja(X){if(X.ouro<this.VLOJA)return false;X.ouro-=this.VLOJA;X.pecas++;return true},
 // pedaços: ped = de cada cajado; pede = de cada escudo (com 2 iguais ele fica pronto na bag; o do Selo vira peça de selo)
 CHCAJ:{comum:4,classe:1},CHESC:{escudo:4,pesc:4,refl:3,primo:1},CHESCJ:{escudo:9,pesc:4,refl:2.5,primo:1.6},
 deClasse(k){return this.CAMB.some(c=>this.CAJCL[c]===k)},
 tira1(w,rnd){let x=rnd()*Object.values(w).reduce((a,b)=>a+b,0);for(const k in w){x-=w[k];if(x<0)return k}return Object.keys(w)[0]},
 espolio(X,so,rnd=Math.random){const caj=X.jo&&this.lugar.cai&&rnd()<this.CAIF?this.lugar.cai:this.tira1(Object.fromEntries(this.CAJADOS.map(k=>[k,this.deClasse(k)?this.CHCAJ.classe:this.CHCAJ.comum])),rnd);const nc=X.jo&&!so&&this.lugar.rk?this.valeG(this.sorteR(this.lugar.rk,rnd)):1;X.ped[caj]=(X.ped[caj]||0)+nc;if(so)return{caj};const esc=this.tira1(X.jo?this.CHESCJ:this.CHESC,rnd);if(X.jo){if(esc==='pesc')X.pesc++;else if(esc==='primo')X.primos++;else X.bag[esc]+=esc==='escudo'?nc:1;return{caj,nc,esc,ne:esc==='escudo'?nc:1,pronto:true}}let pronto=false;if(esc==='pesc'){X.pesc++;pronto=X.pesc%this.PESC===0}else{X.pede[esc]=(X.pede[esc]||0)+1;if(X.pede[esc]>=2){X.pede[esc]=0;pronto=true;if(esc==='primo')X.primos++;else if(esc==='escudo')this.poeC(X);else X.bag[esc]++}}return{caj,esc,pronto}},
 // peças que contam para o cajado k: as comuns e os pedaços dele
 TROCAP:2,resto(p,k){return Object.keys(p).reduce((a,q)=>a+(q===k?0:p[q]||0),0)},
 // o que se desmancha para render f peças do cajado k: primeiro os cajados de que há menos pedaços
 desmancho(p,k,f){let n=f*this.TROCAP;const o=[];for(const q of Object.keys(p).filter(q=>q!==k&&p[q]>0).sort((a,b)=>p[a]-p[b])){if(!n)break;const x=Math.min(n,p[q]);o.push([q,x]);n-=x}return o},
 valeD(p,k,f,o){return Array.isArray(o)&&o.every(([q,n])=>q!==k&&n>0&&n<=(p[q]||0))&&o.reduce((a,x)=>a+x[1],0)===f*this.TROCAP},
 precisaD(X,k){return X.arma===k?this.sobraF(X,k):X.jo?0:Math.max(0,this.PECAS-this.meus(X,k)-this.volta(X))},
 desmancha(p,k,f,e){const o=this.valeD(p,k,f,e)?e:this.desmancho(p,k,f);for(const[q,x]of o)p[q]-=x;return o},
 // sem desmanchar nada
 meus(X,k){return X.pecas+(X.ped[k]||0)},
 sobraF(X,k){return X.jo?0:Math.max(0,this.PECAS-this.meus(X,k))},
 jun(X,k){return this.meus(X,k)+(X.jo?0:Math.floor(this.resto(X.ped,k)/this.TROCAP))},
 junta(X){return X.jo?0:Math.max(...this.CAJADOS.map(k=>this.jun(X,k)))},
 paga(X,k,o){const fa=this.sobraF(X,k);this.desmancha(X.ped,k,fa,o);X.pecas+=fa;const p=Math.min(this.PECAS,X.ped[k]||0);X.ped[k]=(X.ped[k]||0)-p;X.pecas-=this.PECAS-p},
 forja(X){return this.FORJA[X.nl]},
 podeSubir(X){return!X.jo&&!this.vazioC(X)&&!!X.arma&&X.nl<this.NLMAX&&this.jun(X,X.arma)>=this.PECAS&&X.ouro>=this.forja(X)},
 sobe(X,o){if(!this.podeSubir(X))return false;X.ouro-=this.forja(X);this.paga(X,X.arma,o);X.nl++;return true},
 // o computador compra peças com o ouro que sobra, guardando uma reserva
 lojaSo(X,n,rnd=Math.random){if(this.vazioC(X)||this.raroC(X)&&this.cargaC(X)<10)this.recarrega(X,'o');const q=this.sortE(X);if(q&&this.podePrat(X,q))this.pega(X,q);let k=0;const falta=()=>X.jo?0:X.arma?X.nl<this.NLMAX?this.PECAS-this.jun(X,X.arma):0:this.PECAS-this.junta(X),res=X.arma?this.w(X).rs:this.w(X).ra;while(falta()>0&&X.ouro-this.VLOJA>=(X.arma?Math.min(res,this.forja(X)):0)&&rnd()<(X.arma?.5:.75)+n*.25){this.loja(X);k++}if(X.jo||X.arma||this.junta(X)>=this.PECAS){const z=this.VIT,ja=z==='trans'?X.bag.trans||this.foraCl(X)<0:z==='primo'?X.primos:z==='pesc'?X.pesc>=this.PESC:z==='escudo'?(X.cour||0)>this.courM(X)*.4:X.bag[z];if(!ja&&this.podePrat(X,'esc')&&X.ouro-this.custa('esc')>=res*.25&&rnd()<.3+n*.35)this.pega(X,'esc')}for(const[c,v]of[['p2',this.CURA2],['p1',this.CURA1]])if(X.max-X.vida-X.pocoes.reduce((a,b)=>a+b,0)>=v*2.5&&X.pocoes.length<2&&X.ouro-this.custa(c)>=res*.4&&rnd()<.25+n*.5)this.pega(X,c);return k},
 // o computador só desmonta se já puder montar outro na hora e os escudos do outro pedirem o perfurante
 desmontaSo(X,O){return!X.jo&&!!X.arma&&X.arma!=='perfurante'&&X.pecas+this.volta(X)>=this.PECAS&&(((O.cour||0)>0)+(O.primos>0)+((O.bag?.refl||0)>0))*3>=9&&this.desmonta(X)},
 monta(X,tipo,o){if(X.arma===tipo)return this.sobe(X,o);if(this.jun(X,tipo)<this.PECAS)return false;this.desmonta(X);this.paga(X,tipo,o);X.arma=tipo;X.nl=this.CAJCL[X.cam]===tipo?this.NCL:1;if(X.jo)X.nl=this.grauV(X.nl);this.encaixa(X);return true},
 // o computador escolhe o cajado: perfurante contra quem guarda escudos
 montaSo(X,O,rnd=Math.random){if(X.arma||this.junta(X)<this.PECAS)return false;const po=this.CAJADOS.filter(k=>this.jun(X,k)>=this.PECAS),cl=this.CAJCL[X.cam];if(po.includes(cl)&&!this.w(X).livre&&rnd()<.6)return this.monta(X,cl);const q=this.w(X).caj,d=(((O.cour||0)>0)+(O.primos>0)+((O.bag?.refl||0)>0))*3;if(q){const z={...q,perfurante:q.perfurante+d*.12,cacador:X.level<4?q.cacador:-9};return this.monta(X,Object.keys(z).filter(k=>po.includes(k)).sort((a,b)=>z[b]-z[a])[0]||po[0])}if(d>=9&&po.includes('perfurante'))return this.monta(X,'perfurante');const l=po.filter(k=>k!=='perfurante'&&(k!=='cacador'||X.level<4)),u=l.length?l:po;return this.monta(X,u[Math.floor(rnd()*u.length)])},
 // compras do computador entre as cartas da mesa: começa pela que mais vale o preço
 compras(X,...a){const f=X.jo?0:X.arma?(X.nl<this.NLMAX?1:0):Math.max(0,this.PECAS-this.junta(X)),g=Math.min(X.ouro,Math.ceil(f*.25)*this.VLOJA);X.ouro-=g;const o=this.compras0(X,...a);X.ouro+=g;return o},
 compras0(X,O,cs,rod,n,prox){const o=[],Y={...X};cs.map((c,i)=>({c,i,r:this.valor(X,this.visto(O),c,rod).v/c.v})).sort((a,b)=>b.r-a.r).forEach(({c,i})=>{const m=this.quer(Y,O,c,rod,n,prox);if(m){o.push({...this.reparte(Y,O,c,m,n),i});Y.ouro-=c.v}});return o},
 // melhor resposta a uma magia conhecida
 responde(v,b,A,B){let m=-99,e=0;for(let a=0;a<4;a++){if(this.calado(A,B,a))continue;const r=this.choque(v,a,b,A,B),x=r.ele-r.eu;if(x>m){m=x;e=a}}return e},
 // escolha do computador, feita sem ver a jogada: mistura equilibrada (n alto) ou o óbvio, o elemento forte (n baixo). Pode repetir elemento. hist: magias já lançadas pelo outro; se ele abusa de uma, tenta responder.
 pensa(vals,A,B,...r){if(A.pel&&!A.fin)return vals.map(()=>A.esp);A=this.iguala(A);B=this.iguala(B);const s=B.selo;return this.pensa0(vals,A,B,...r).map(e=>s==null||e!==s?e:[0,1,2,3].filter(x=>x!==s).sort((x,y)=>A.atk[y]-A.atk[x])[0])},
 pensa0(vals,A,B,n,hist=[],rnd=Math.random){if(B.arma==='oculto')hist=[];const u=hist.slice(-6),q=[0,1,2,3].map(e=>u.filter(x=>x===e).length),top=q.indexOf(Math.max(...q)),vicio=u.length>=6&&q[top]>=4;const bon=(X,e)=>this.mestre(X,e)?3:0;
  const ler=this.w(A).ler,hb=ler&&hist.length>3?(()=>{const c=[.6,.6,.6,.6];hist.slice(-15).forEach((e,i,l)=>c[e]+=.5+.5*(i+1)/l.length);const s=c.reduce((a,b)=>a+b);return c.map(x=>x/s)})():null;const W=[0,1,2,3].map(e=>+this.calado(A,B,e)),Z=[0,1,2,3].map(e=>+this.calado(B,A,e));return vals.map(v=>{if(vicio&&rnd()<.4*n)return(top+3)%4;if(rnd()>n){const w=A.atk.map(x=>x+rnd()*4);return w.indexOf(Math.max(...w))}
   const mA=B.arma==='perfurante'||A.cargas.length>=this.MAXC?-1:this.manto(A),mB=A.arma==='perfurante'||B.cargas.length>=this.MAXC?-1:this.manto(B);const D=[0,1,2,3].map(a=>[0,1,2,3].map(b=>{const r=this.choque(v,a,b,A,B);return (r.eu&&b===mA?this.ABV:0)-(r.ele&&a===mB?this.ABV:0)+r.ele*(1-W[a])-r.eu+(r.g==='eu'?bon(A,a)*(1-W[a]):r.g?-bon(B,b):0)-W[a]*999+Z[b]*999})),L=[0,0,0,0],C=[0,0,0,0],cp=[0,0,0,0],cq=[0,0,0,0],T=500;let i=Math.floor(rnd()*4);
   for(let t=0;t<T;t++){cp[i]++;for(let j=0;j<4;j++)C[j]+=D[i][j];const q=C.indexOf(Math.min(...C));cq[q]++;for(let x=0;x<4;x++)L[x]+=D[x][q];i=L.indexOf(Math.max(...L))}
   if(hb){const fuga=hb.reduce((a,x,j)=>a+Math.abs(x-cq[j]/T),0)/2;if(rnd()<ler*Math.min(1,fuga*2)*Math.min(1,hist.length/9)){const y=D.map(l=>l.reduce((a,x,j)=>a+x*(Z[j]?0:hb[j]*.7+cq[j]/T*.3),0));return y.indexOf(Math.max(...y))}}
   let r=rnd()*T;for(let x=0;x<4;x++){r-=cp[x];if(r<0)return x}return 0})}};
/* ---- passivas: uma por classe, na história ----
 Dois dados iguais na rodada acendem a passiva dos dois magos. Acesa, fica até o fim da luta.
 Aqui também mora o acerto das classes (KKC): um número por classe, em três tamanhos de vida, no poder principal dela */
(M=>{const rr=Math.round,o={};for(const k of['veste','aplica','rega','golpe','partes','defCl','forcaCl','podeCair','viraAn','tira','choque1','sacrifica','fimRodada','bebeSo','sacSo','cu','bebeS','pcl','curaL','vidaAn','forcaEp','feriEp','tirM','forcaMt','forcaRa'])o[k]=M[k];
Object.assign(M,{KKC:{"feiticeiro": [1.132, 1.183, 1.019, 1.04, 1.038, 1.125, -0.011], "druida": [1.254, 1.291, 1.228, 1.221, 1.247, 1.283, 0.01], "guardiao": [0.97, 1.044, 0.881, 0.913, 0.878, 0.931, -0.011], "arcanista": [0.995, 1.038, 0.931, 0.973, 0.992, 1.035, 0.023], "xama": [1.211, 1.066, 1.17, 1.118, 1.261, 1.03, -0.128], "alquimista": [0.927, 0.802, 0.929, 0.876, 0.837, 0.744, -0.065], "necromante": [1.362, 1.279, 1.252, 1.178, 1.06, 1.03, -0.01], "cronomante": [0.681, 0.7, 0.815, 0.899, 0.903, 0.938, -0.013], "bruxo": [1.055, 1.058, 1.019, 0.896, 0.905, 0.873, 0.1], "piromante": [0.704, 0.763, 0.899, 0.998, 1.08, 1.145, 0.063], "clerigo": [0.981, 0.996, 0.885, 0.853, 0.784, 0.798, -0.009], "tempestario": [0.964, 1.005, 1.127, 1.153, 1.187, 1.221, 0.05]},KKN:[315,360,418,500,550,610],KKI:[0,42,42,38,91,105],PAV0:300,
 PAT:{pacto:1/3,casca:60,eco:.5,choq:5,brasa:.5,balanco:25,fo:[5,8,12,18],ca:[7,11,16,24],calG:1.2,cal3:30},
 // vida cheia do começo da luta, com os itens: é ela que diz o tamanho dos poderes de número fixo
 vida0(X){return X.v00??=(X.cam==='xama'?X.max/this.XAV:X.max)},
 cresc(X){return X.jo?Math.max(1,this.vida0(X)/this.PAV0):1},
 // força de cada classe conforme a vida cheia; a sétima conta é quanto dela vem dos itens e não do level
 acerto(X){const k=this.KKC[X.cam],N=this.KKN,I=this.KKI,u=N.length-1;if(!k||!X.jo)return 1;const n=this.vida0(X);let a=u,b=u,f=0;if(n<=N[0])a=b=0;else for(let i=1;i<=u;i++)if(n<N[i]){a=i-1;b=i;f=(n-N[a])/(N[b]-N[a]);break}const it=Math.max(0,n-147-12*(X.jo.nj||1));return(k[a]+(k[b]-k[a])*f)*Math.exp((k[6]||0)*(it-I[a]-(I[b]-I[a])*f)/50)},
 pag(X,n){return rr(n*this.cresc(X))},
 temPa(X){return!!(X.jo&&X.cam&&!X.fin)},
 iguais(v){return v.length===3?[0,1,2].filter(i=>v.some((x,j)=>j!==i&&x===v[i])):[]},
 // quem acendeu agora
 acendePa(A,B,v){return this.iguais(v).length?[A,B].filter(X=>this.temPa(X)&&!X.pa&&X.vida>0).map(X=>(X.pa=1,X)):[]},
 // dano direto: passa pela luz e pela Couraça, a não ser que seja puro
 fereP(O,d,puro){d=rr(d);const r={d:0,luz:0,cou:0,vive:false};if(d<=0||O.vida<=0)return r;if(!puro){r.luz=this.gastaL(O,d);d-=r.luz;r.cou=Math.min(O.cour||0,d);O.cour-=r.cou;d-=r.cou}r.d=d;if(d)r.vive=this.tira(O,d);return r},
 // começo da rodada do duelo, antes dos confrontos: o Eco do Cronomante
 ecoPa(X,O){X.vt=0;const e=X.ecd;X.ecd=0;return X.pa&&X.cam==='cronomante'&&e&&X.vida>0&&O.vida>0?this.fereP(O,e*this.PAT.eco):null},
 // Sequência perfeita: quanto o terceiro golpe ganha
 seqPa(X,e,i){if(!X.pa||X.cam!=='arcanista'||i!==2||X.vt!==2||e>3)return 0;const s=X.cargas;X.cargas=[4];const c=this.carga(X,e);X.cargas=s;return c},
 // Caldeirão: cabem duas poções, e três no fim da história. A cada rodada cada uma sobe um nível, até EX
 temCal(X){return X.cam==='alquimista'&&!!X.pa},calMax(X){return X.jo?.nj>=this.PAT.cal3?3:2},
 sobeCal(X){if(this.temCal(X))for(const p of X.cal||[])p.l=Math.min(3,p.l+1)},
 poeCal(X,k){if(!this.temCal(X)||!this.PAT[k]||!(X.elx[k]>0))return false;X.cal??=[];if(X.cal.length>=this.calMax(X))return false;X.elx[k]--;X.cal.push({k,l:0});return true},
 valCal(X,p){return rr(this.PAT[p.k][p.l]*(1+(this.cresc(X)-1)*this.PAT.calG))},
 tomaCal(X,i){const p=X.cal?.[i];if(!p)return null;X.cal.splice(i,1);const v=this.valCal(X,p);if(p.k==='fo')X.cfo=(X.cfo||0)+v;else X.cca=(X.cca||0)+v;return{...p,v}},
 // o computador espera a poção subir, e toma antes se a luta pedir. Devolve o que tomou
 calSo(X,O){if(!this.temCal(X)||!O)return[];const t=[];X.cal??=[];for(let i=X.cal.length;i--;){const p=X.cal[i];if(p.l>2||(p.k==='ca'?X.vida<X.max*.4||O.cargas.length>1:O.vida<X.max*.25))t.push(this.tomaCal(X,i))}for(const k of['fo','ca'])if(!X.cal.some(p=>p.k===k))this.poeCal(X,k);return t},
 // Xamã em forma de gente, com o espírito do animal do último elemento lançado
 veste(j){const X=o.veste.call(this,j);if(X.cam==='necromante')X.epx=X.epv=rr(this.pag(X,100)*this.acerto(X));return X},
 feriEp(X,d){const z=o.feriEp.call(this,X,d);if(z===2&&X.epx)X.epv=X.epx;return z},
 // Troca de almas: no golpe que mataria o Necromante, o espectro morre no lugar
 tira(X,d){if(X.pa&&X.cam==='necromante'&&!X.tro&&!X.epA&&!X.fin&&X.vida>0&&d>=X.vida&&this.temEp(X)&&X.epv>0){X.tro=1;X.trv=X.vida=Math.min(X.max,X.epv);X.epm=1;X.epc=0;return false}return o.tira.call(this,X,d)},
 // Terra queimada: com a brasa no chão, a cura vale metade
 cu(c,X){const v=o.cu.call(this,c,X);return X?.bra?rr(v*this.PAT.brasa):v},
 bebeS(X,...z){const g=o.bebeS.call(this,X,...z);if(!X.bra||g<1)return g;const m=g>>1;X.vida-=m;return g-m},
 // Casca viva: a cura que passaria da vida cheia vira casca, junto da Couraça
 rega(X){let q=o.rega.call(this,X);X.csg=0;if(X.bra&&q>0){const m=rr(q*(1-this.PAT.brasa));X.vida-=m;q-=m}if(X.pa&&X.cam==='druida'&&X.vida>0&&!X.bra){const s=this.pcl(X,this.DRUC)-q;if(s>0){X.csg=Math.max(0,Math.min(s,this.pag(X,this.PAT.casca)-(X.cour||0)));X.cour=(X.cour||0)+X.csg}}return q},
 // Memória da pedra: segura em dobro o elemento que acabou de levar
 golpe(v,e,A,B){if(!(B.pa&&B.cam==='guardiao'&&B.mem===e))return o.golpe.call(this,v,e,A,B);B.gd=1;const z=o.golpe.call(this,v,e,A,B);B.gd=0;return z},
 partes(v,c,e,A,B){if(!(B.pa&&B.cam==='guardiao'&&B.mem===e))return o.partes.call(this,v,c,e,A,B);B.gd=1;const z=o.partes.call(this,v,c,e,A,B);B.gd=0;return z},
 defCl(X){const a=X.cam==='alquimista',v=o.defCl.call(this,X);return X.gd?v*2:a?rr(v>0?v*this.acerto(X):v)+rr((X.cca||0)*this.acerto(X)):v},
 forcaCl(X){const v=o.forcaCl.call(this,X)+(X.cfo||0);return X.cam==='alquimista'||X.cam==='cronomante'?rr(v*this.acerto(X)):v},
 podeCair(X){return X.cam==='xama'&&(!X.pel||!!X.pf)&&!X.fin},viraAn(X){X.pf=0;X.vir=1;return o.viraAn.call(this,X)},
 // Luz que cega: o próximo golpe do outro não leva a vantagem
 cegou(a,b,A,B){const g=this.venceu(a,b);return g==='eu'&&!!A.ceg||g==='ele'&&!!B.ceg},
 choque1(v,a,b,A,B,ca=0,cb=0,vb=v){return this.cegou(a,b,A,B)?{eu:this.meio(vb,cb,b,B,A),ele:this.meio(v,ca,a,A,B),g:null}:o.choque1.call(this,v,a,b,A,B,ca,cb,vb)},
 sacrifica(X){const c=o.sacrifica.call(this,X);X.sg0=c||0;return c},
 bebeSo(X,O){X.cto=this.calSo(X,O);return o.bebeSo.call(this,X,O)},
 // com o Pacto aceso, o computador se sacrifica mais
 sacSo(X,O,v,m,n,R=Math.random){const k=o.sacSo.call(this,X,O,v,m,n,R);if(k>=0||X.cam!=='feiticeiro'||!X.pa||!this.podeSac(X)||X.vida<X.max*.45||R()>.45)return k;let b=-1;v.forEach((w,i)=>{if(m[i]<4&&(b<0||w>v[b]))b=i});return b},
 fimRodada(X){X.cfo=X.cca=0;const f=o.fimRodada.call(this,X);f.csg=X.csg||0;X.csg=0;X.bra=X.brn||0;X.brn=0;return f},
 aplica(v,a,b,A,B,ca=0,cb=0,vb=v){if(!A.pa&&!B.pa){const r=o.aplica.call(this,v,a,b,A,B,ca,cb,vb);for(const[X,k,q]of[[A,'ele','eu'],[B,'eu','ele']]){if(r.g===q)X.vt=(X.vt||0)+1;X.sg0=0;if(r[k]>0){X.ecd=r[k];X.ece=X===A?a:b}if(r[q]>0){const e=X===A?b:a;if(e<4)X.mem=e}if(X.vir&&X.pel)X.vir=0}return r}
  const P=[[A,B,'ele','eu',a,b],[B,A,'eu','ele',b,a]],ceg=this.cegou(a,b,A,B),l0=[A.luz||0,B.luz||0],r0=[A.rai||0,B.rai||0],t0=[A.tro,B.tro];
  for(const[X,,k,q,e]of P)if(X.cam==='xama'&&e<4){if(X.pa&&!X.pel){X.pel=1;X.pf=1;X.vir=0;X.esp=X.ue??e}X.ue=e}
  const es=[A.pf?A.esp:null,B.pf?B.esp:null],r=o.aplica.call(this,v,a,b,A,B,ca,cb,vb);r.ceg=ceg;
  for(const[X,,,,e]of P)if(X.ceg&&e<4)X.ceg=0;
  P.forEach(([X,O,k,q,e,f],x)=>{const bat=r[k]||0,tom=r[q]||0;
   if(X.pf){X.pf=0;X.pel=0;r['esp_'+q]=es[x]}else if(X.vir&&X.pel){X.vir=0;X.esp=this.escolheAn(X,O);if(es[x]!=null)r['esp_'+q]=es[x]}
   if(r.g===q)X.vt=(X.vt||0)+1;
   if(r.g===q&&X.sg0&&X.pa&&X.vida>0){const h=Math.min(X.max-X.vida,rr(X.sg0*this.PAT.pacto*(X.bra?this.PAT.brasa:1)));X.vida+=h;if(h)r['pac_'+q]=h}X.sg0=0;
   if(tom>0&&f<4){if(X.pa&&X.cam==='guardiao'&&X.mem===f)r['mem_'+q]=1;X.mem=f}if(bat>0){X.ecd=bat;X.ece=e}
   if(X.pa&&X.cam==='clerigo'&&l0[x]>0&&!X.luz&&O.vida>0){O.ceg=1;r['ceg_'+k]=1}
   if(X.pa&&r['mal_'+k]&&O.vida>0){O.mrc=1;r['mrf_'+k]=1}
   if(X.pa&&r['met_'+k]&&O.vida>0){O.brn=1;r['bra_'+k]=1}
   if(X.tro&&!t0[x])r['tro_'+q]=X.trv;
   if(X.pa&&X.cam==='tempestario'&&r0[x]&&tom>0&&X.vida>0&&O.vida>0){const c=this.fereP(O,this.pag(X,this.PAT.choq)*r0[x],1);r['chq_'+k]=c.d;if(c.vive)r.vive[k]=true;if(O.tro&&!t0[1-x])r['tro_'+k]=O.trv}
   if(X.cal?.length&&tom-bat>=this.pag(X,this.PAT.balanco)){const p=X.cal.reduce((m,p)=>p.l>m.l?p:m);r['bal_'+q]={k:p.k,l:p.l,q:p.l<1};if(--p.l<0)X.cal.splice(X.cal.indexOf(p),1)}});
  return r},
 // números que crescem com a vida e levam o acerto da classe
 pcl(X,l){let v=o.pcl.call(this,X,l);if(!X.jo)return v;const g=this.cresc(X)-1;if(l===this.DRUC)v=rr(v*1.35*(1+g*.1));else if(l===this.CLC)v=rr(v*(1+g*.45));return X.cam==='alquimista'||X.cam==='cronomante'?v:rr(v*this.acerto(X))},
 luzX(X){return X.jo?rr(this.CLX*(1+(this.cresc(X)-1)*.45)):this.CLX},
 curaL(X){const q=this.CLX;this.CLX=this.luzX(X);const z=o.curaL.call(this,X);this.CLX=q;return z},
 vidaAn(X){const v=o.vidaAn.call(this,X);return X.jo?rr(rr(v*1.25)*this.acerto(X)):v},
 forcaEp(X){return rr(this.pag(X,o.forcaEp.call(this,X))*this.acerto(X))},
 tirM(X,n){return rr(this.pag(X,o.tirM.call(this,X,n))*this.acerto(X))},
 forcaMt(X,n){return rr(o.forcaMt.call(this,X,n)*this.acerto(X))},
 forcaRa(X){return rr(o.forcaRa.call(this,X)*this.acerto(X))}})
})(Magos);
if(typeof module!=='undefined')module.exports=Magos;
