# regras novas: elemento, mercado, cajado de pouca vida, segunda chance do druida. Roda depois de regra_elem.py
import sys
p=sys.argv[1] if len(sys.argv)>1 else '/home/user/duelo/regras.js';t=open(p).read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
# 1. vencer no elemento: golpe inteiro. Não vencer: metade
s("// perdeu no elemento: metade do que causaria se ninguém vencesse. No desempate (fin) não causa nada, para haver um vencedor","// perdeu no elemento: metade, igual a quando ninguém vence. No desempate (fin) não causa nada, para haver um vencedor")
s("fraco(v,c,e,A,B){return A.fin?0:Math.ceil(this.meio(v,c,e,A,B)/2)}","fraco(v,c,e,A,B){if(A.fin)return 0;const t=this.bate(v,c,e,A,B),s=this.bate(v,0,e,A,B);return Math.ceil(s/2)+t-s}")
# 2. mercado: menos peças, mais escolhas; cartas do mesmo tipo não saem juntas
s("NPECAS:32,NCRI:2","NPECAS:14,NCRI:2,NOFERTA:3")
s("NREFL:3,","NREFL:6,");s("NPRIMO:3,","NPRIMO:9,");s("NESC:20,","NESC:12,")
s("for(let i=0;i<4;i++)c.push({mina:5,v:15},{cura:this.CURA1,v:10})","for(let i=0;i<5;i++)c.push({mina:5,v:15},{cura:this.CURA1,v:10})")
s("for(let i=0;i<2;i++)for(let i=0;i<this.NPECAS;i++)","for(let i=0;i<this.NPECAS;i++)")
s("for(let i=0;i<3;i++)c.push({cura:this.CURA2,v:20},{escudo:true,v:15},{trans:true,v:this.VTRANS})","for(let i=0;i<5;i++)c.push({cura:this.CURA2,v:20},{escudo:true,v:15},{trans:true,v:this.VTRANS})")
s(" compra(X,c,op,onde){",""" // o que cada carta é. A oferta tem NOFERTA cartas e nunca repete tipo, a não ser cristais de elementos diferentes
 tipo(c){return c.ops?'cri'+c.ops.map(o=>o[0]).join(''):Object.keys(c).find(k=>k!=='v')},
 oferta(k){const o=[];for(let i=0;i<this.NOFERTA;i++){let j=k.length-1;while(j>0&&o.some(x=>this.tipo(x)===this.tipo(k[j])))j--;o.push(k.splice(j,1)[0])}return o},
 compra(X,c,op,onde){""")
# 3. cajado da pouca vida: +1 de dano a cada FURIA de vida perdida (em % da vida máxima)
s("CAJADOS:['vampiro','mercenario','perfurante','veneno','cacador','critico']","CAJADOS:['vampiro','mercenario','perfurante','veneno','cacador','critico','furia']")
s("critico:[1.5,2,2.25]}","critico:[1.5,2,2.25],furia:[20,15,10]}")
s(" extra(A){return A.arma==='mercenario'"," // fúria: quanto menor a vida, maior o dano\n furia(A){return A.arma==='furia'?Math.floor((1-A.vida/A.max)*100/this.fc(A)+1e-9):0},\n extra(A){return A.arma==='furia'?this.furia(A):A.arma==='mercenario'")
s("const d=v+this.dado(X)+this.forca(X,e);return m===","const d=v+this.dado(X)+this.forca(X,e)+this.furia(X);return m===")
s("['vampiro','mercenario','veneno','critico','cacador'][Math.floor(rnd()*(X.level<4?5:4))]","['vampiro','mercenario','veneno','critico','furia','cacador'][Math.floor(rnd()*(X.level<4?6:5))]")
# 4. druida: uma vez por partida, o golpe que mataria deixa com 1 de vida e ele não cai até o fim da rodada
s("  A.vida=Math.max(0,A.vida-r.eu-ve);B.vida=Math.max(0,B.vida-r.ele-vl);","  r.vive={eu:this.tira(A,r.eu+ve),ele:this.tira(B,r.ele+vl)};")
s(" aplica(v,a,b,A,B,ca=0,cb=0){",""" // tira vida. Devolve true quando a segunda chance do druida segurou a morte
 tira(X,d){const v=X.vida-d;if(v>0||!X.vida||X.fin){X.vida=Math.max(0,v);return false}if(X.salvo){X.vida=1;return false}if(X.cam==='druida'&&!X.usouVida){X.usouVida=X.salvo=true;X.vida=1;return true}X.vida=0;return false},
 aplica(v,a,b,A,B,ca=0,cb=0){""")
s("X.vida=Math.max(0,X.vida-q-v);const d=","const vive=this.tira(X,q+v);X.salvo=false;const d=");s("return{q,v,d}}","return{q,v,d,vive}}")
# 5. números achados na simulação
s("DRU:3,GUA:2,ARC:6","DRU:-25,GUA:1,ARC:12");s("FEIA:5","FEIA:8")
s("const d=X.cam==='druida'&&X.vida?Math.min(this.DRU,X.max-X.vida):0;X.vida+=d;return{q,v,d,vive}}","return{q,v,vive}}")
s("if(cam==='feiticeiro'){","if(cam==='druida'){X.max-=this.DRU;X.vida=Math.max(1,Math.min(X.max,X.vida))}if(cam==='feiticeiro'){")
s("critico:[1.5,2,2.25],furia:[20,15,10]","critico:[1.6,2.1,2.5],furia:[25,20,15]");s("veneno:[4,6,8]","veneno:[5,7,9]");s("cacador:[1.5,1.75,2]","cacador:[1.75,2.25,2.75]")
s("VIDA:200","VIDA:370");s("CURA1:10,CURA2:20","CURA1:15,CURA2:30")
# 6. fraqueza do manto: o elemento que vence o do manto bate mais forte, FRAQ do valor do manto
s("NFERTA" if "NFERTA" in t else "NOFERTA:3","NOFERTA:3,FRAQ:.5")
s(" golpe(v,e,A,B){"," // fraqueza: manto de Fogo segura Fogo, mas sofre mais com Água (o elemento que vence o dele)\n fraqueza(X,e){const m=e<4?this.manto(X):-1;return m>=0&&m===(e+1)%4?Math.ceil(X.def[m]*this.FRAQ):0},\n golpe(v,e,A,B){")
s("-(A.arma==='perfurante'?0:B.def[e])","-(A.arma==='perfurante'?0:B.def[e]-this.fraqueza(B,e))")
s("const g=Math.max(1,f-X.def[m]);","const g=Math.max(1,f-X.def[m]+this.fraqueza(X,m));")
# 7. quatro classes, escolhidas antes da primeira rodada: cada uma tem um jeito de jogar e um elemento (cartas dele valem AFIN a mais)
s("LVCAM:3,FEIA:8,FEIV:10","LVCAM:1,AFIN:1,AFEL:{feiticeiro:1,druida:0,guardiao:3,arcanista:2},FEIA:2,FEIV:30")
s(",FEIN:3","")
s(" w(X){return X.ia||this.IA0},",""" // o computador joga conforme a classe: q = parte dos cristais que vai para o manto
 PERFIL:{feiticeiro:.12,druida:.35,guardiao:.55,arcanista:.3},
 w(X){return X.ia||this.IA0},
 // para onde vão os cristais da carta: enche o manto até a parte da classe, o resto no elemento mais forte
 reparte(X,O,c,m,n,rnd=Math.random){const q=this.PERFIL[X.cam];if(q==null||!c.ops||rnd()>n)return m;const mt=this.manto(X),A=this.visto(O).atk,al=mt>=0?mt:A.indexOf(Math.max(...A)),s=l=>l.reduce((x,y)=>x+y,0),d=s(X.def),k=c.ops.findIndex(p=>p[0]===al);
  return k>=0&&d<=q*(d+s(X.atk)+4)?{...m,op:k,onde:'def'}:{...m,onde:'atk',op:c.ops.map(([e,p],i)=>[X.atk[e]+this.cri(X,e,p)+(this.AFEL[X.cam]===e?2:0),i]).sort((x,y)=>y[0]-x[0])[0][1]}},
 // cristais que uma carta dá a este mago: o elemento da classe vale mais
 cri(X,e,p){return p+(X.cam&&this.AFEL[X.cam]===e?this.AFIN:0)},""")
s("const[e,p]=c.ops[op];X[onde][e]+=p;","const[e,q]=c.ops[op],p=this.cri(X,e,q);X[onde][e]+=p;")
s("c.ops.forEach(([e,p],op)=>{const mo=","c.ops.forEach(([e,p0],op)=>{const p=this.cri(X,e,p0),mo=")
s("extra(A){return A.arma==='furia'","extra(A){return(A.cam==='feiticeiro'?this.FEIA:0)+this.extraC(A)},\n extraC(A){return A.arma==='furia'")
s("if(cam==='feiticeiro'){X.max-=this.FEIV;X.vida=Math.max(1,Math.min(X.max,X.vida-this.FEIV));X.atk[e]+=this.FEIA;X.nv[e]=Math.max(X.nv[e],this.FEIN);X.pend.push([[0,this.FEIA],[1,this.FEIA],[2,this.FEIA],[3,this.FEIA]])}","if(cam==='feiticeiro'){X.max-=this.FEIV;X.vida=Math.max(1,Math.min(X.max,X.vida))}")
# 8. manto forte: segura DM por cristal no elemento dele e uma parte (DG) nos outros, menos no que vence o dele
s("FRAQ:.5","FRAQ:.5,DM:1,DG:0,DV:5")
s(" golpe(v,e,A,B){"," // quanto o manto segura de um golpe de elemento e\n prot(X,e){const m=this.manto(X);if(m<0||e>3)return 0;return m===(e+1)%4?0:Math.max(Math.round(X.def[e]*this.DM),Math.floor(X.def[m]*(e===m?this.DM:this.DG)))},\n golpe(v,e,A,B){")
s("0:B.def[e]-this.fraqueza(B,e))","0:this.prot(B,e)-this.fraqueza(B,e))")
s("f-X.def[m]+this.fraqueza(X,m)","f-this.prot(X,m)+this.fraqueza(X,m)")
# cada cristal no manto também dá DV de vida (máxima e atual)
s("X[onde][e]+=p;","X[onde][e]+=p;if(onde==='def')this.vigia(X);")
s(" golpe(v,e,A,B){"," vigia(X){const n=this.DV*X.def.reduce((a,b)=>a+b,0),d=n-(X.vb||0);X.vb=n;X.max+=d;X.vida=Math.max(1,X.vida+d);return d},\n golpe(v,e,A,B){")
s("d=sobe+.35*p+","d=sobe+(.35+this.DV*.1)*p+")
s("if(m){o.push({...m,i});","if(m){o.push({...this.reparte(Y,O,c,m,n),i});")
# 9. quanto mais nível no elemento, mais forte: Especialista, Mestre e Mago somam BON[nível] de dano nele
s("EXTRA:2,","BON:[0,0,2,4,6],")
s("X.atk[e]+(X.nv[e]>1?this.EXTRA:0)","X.atk[e]+this.BON[X.nv[e]]")
s("NVC:[1,3,4,5]","NVC:[1,3,6,9]")
# 10. domínio: parte do golpe que sai sem vencer no elemento, por nível. E um cristal do elemento forte sempre à venda, um por rodada
s("BON:[0,0,2,4,6],","BON:[0,0,2,4,6],DOM:[.5,.5,.6,.8,1],VCRI:15,NCRL:3,")
i=t.index(" fraco(v,c,e,A,B){");j=t.index("\n",i);t=t[:i]+" fraco(v,c,e,A,B){return A.fin?0:this.meio(v,c,e,A,B)},"+t[j:]
s("return Math.ceil(s/(A.nv[e]>3?1:2))+t-s}","return Math.ceil(s*this.DOM[A.nv[e]]-1e-9)+t-s}")
s(" loja(X){",""" // elemento forte: onde há mais cristais no ataque; sem nenhum, o da classe
 forte(X){const n=Math.max(...X.atk);return n>0?X.atk.indexOf(n):this.AFEL[X.cam]??0},
 cristal(X,onde='solto'){if(X.ouro<this.VCRI||X.comprouC)return false;const e=this.forte(X);X.ouro-=this.VCRI;X.comprouC=true;X[onde][e]+=this.NCRL;X.nc[e]++;X.nv[e]=Math.max(X.nv[e],this.NVC.filter(n=>X.nc[e]>=n).length);X.pend.push([[e,this.NCRL]]);return true},
 loja(X){""")
s("return k},\n // o computador só desmonta","if(!X.ia?.semC&&X.ouro-this.VCRI>=res*.5&&rnd()<.3+n*.7&&this.cristal(X,'atk'))k+=0;return k},\n // o computador só desmonta")
s("X.salvo=false;const d=" if "X.salvo=false;const d=" in t else "X.salvo=false;","X.salvo=X.comprouC=false;"+("const d=" if "X.salvo=false;const d=" in t else ""))
# 11. prateleira fixa: peça, cristal do elemento forte e as duas poções. As poções saem da roda, há menos peças nela e o escudo primordial fica mais raro
s("VCRI:15,NCRL:3","VCRI:10,NCRL:2,PRAT:['peca','cri','p1','p2']")
s(",{cura:this.CURA1,v:10}","");s("{cura:this.CURA2,v:20},","")
s("NPECAS:14","NPECAS:8");s("NPRIMO:9","NPRIMO:5");s("NESC:12","NESC:9");s("NREFL:6","NREFL:5")
s(" cristal(X,onde='solto'){if(X.ouro<this.VCRI||X.comprouC)return false;",""" // cristal e poções: um de cada por rodada. Peça: quantas quiser
 custa(k){return{peca:this.VLOJA,cri:this.VCRI,p1:10,p2:20}[k]},
 podePrat(X,k){return X.ouro>=this.custa(k)&&!X.hoje?.[k]},
 pega(X,k,onde='solto'){if(!this.podePrat(X,k))return false;if(k==='peca')return this.loja(X);(X.hoje=X.hoje||{})[k]=1;if(k==='cri')return this.cristal(X,onde);X.ouro-=this.custa(k);X.pocoes.push(k==='p1'?this.CURA1:this.CURA2);return true},
 cristal(X,onde='solto'){if(X.ouro<this.VCRI)return false;""")
s("X.comprouC=true;","");s("X.salvo=X.comprouC=false;","X.salvo=false;X.hoje={};")
s("&&this.cristal(X,'atk'))k+=0;return k}","&&this.podePrat(X,'cri')){const e=this.forte(X),q=this.PERFIL[X.cam]??0,D=X.def.reduce((a,b)=>a+b,0),T=X.atk.reduce((a,b)=>a+b,0);this.pega(X,'cri',this.manto(X)===e&&D<q*(D+T)?'def':'atk')&&this.vigia(X)}for(const[c,v]of[['p2',this.CURA2],['p1',this.CURA1]])if(X.max-X.vida-X.pocoes.reduce((a,b)=>a+b,0)>=v*2.5&&X.pocoes.length<2&&X.ouro-this.custa(c)>=res*.4&&rnd()<.25+n*.5)this.pega(X,c);return k}")
# 12. cajado da classe: nasce no nível 2
s("PRAT:[","CAJCL:{feiticeiro:'critico',druida:'furia',guardiao:'vampiro',arcanista:'veneno'},NCL:2,PRAT:[")
s("X.arma=tipo;X.nl=1;return true","X.arma=tipo;X.nl=this.CAJCL[X.cam]===tipo?this.NCL:1;return true")
s("montaSo(X,O,rnd=Math.random){if(X.arma||X.pecas<this.PECAS)return false;","montaSo(X,O,rnd=Math.random){if(X.arma||X.pecas<this.PECAS)return false;if(this.CAJCL[X.cam]&&!this.w(X).livre&&rnd()<.6)return this.monta(X,this.CAJCL[X.cam]);")
open(p,'w').write(t)
