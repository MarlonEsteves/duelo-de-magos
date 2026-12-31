# poções só do Alquimista e preços novos das defesas
import re
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
for k,v in(('VCOUR',20),('VPRIMO',20),('VREFL',30)):
    t,n=re.subn(k+r':\d+',f'{k}:{v}',t);assert n==1,(k,n)
r("queima:0,pedra:false,esp:1,","queima:0,pedra:false,elx:{fo:0,ca:0,es:0,mu:0},ativ:null,elv:null,atE:0,bst:0,jaB:false,esp:1,")
# o que cada uma faz: fo soma no golpe, ca tira de cada golpe que ele leva, es segura um elemento, mu = mutação por XMR rodadas
r(" podeBeber(X){",""" // poções do Alquimista: valem até o fim da rodada; no dragão e na caça, por três golpes. Uma poção por rodada, contando as de cura
 ELX:['fo','ca','es','mu'],VELX:{fo:0,ca:0,es:0,mu:0},XFO:10,XCA:15,XES:.3,XMA:20,XML:10,XMR:3,alq(X){return X.cam==='alquimista'},
 podeElx(X,k){return this.alq(X)&&X.elx[k]>0&&(!X.bebeu||!!X.antesD||!!X.livre)&&(k==='mu'?!X.jaB:X.ativ!==k||k==='es')},
 bebeElx(X,k,e=0){if(!this.podeElx(X,k))return false;X.bebeu=true;X.elx[k]--;if(k==='mu'){X.jaB=true;X.bst=this.XMR}else{X.ativ=k;X.atE=e}return true},
 aparaE(X,e,d){return X.ativ==='es'&&e===X.atE&&d>0?Math.ceil(d*this.XES):d},
 // no mercado aparece uma por rodada para ele, sorteada e de graça. Os outros não veem
 sortE(X,rnd=Math.random){const l=this.ELX.filter(k=>k!=='mu'||!X.jaB&&!X.elx.mu);return X.elv=this.alq(X)?l[Math.floor(rnd()*l.length)]:null},
 bebeElxSo(X,O){if(!this.alq(X)||!O||X.bebeu||X.antesD||X.pocoes.length&&X.vida<X.max*.35)return null;const k=X.elx.mu?'mu':X.vida<X.max*.5&&X.elx.ca?'ca':['fo','ca','es'].find(q=>X.elx[q]);if(!k||!this.bebeElx(X,k,k==='es'?this.forte(this.visto(O)):0))return null;return k},
 podeBeber(X){""")
r("X.vida+=g;if(X.cam==='alquimista')X.buf=1;return g}","X.vida+=g;return g}")
r("bebeSo(X){let g=0;","bebeSo(X,O){let g=0;this.bebeElxSo(X,O);")
r("case'alquimista':return X.buf?this.pcl(X,this.ALQ):0}","case'alquimista':return(X.ativ==='fo'?this.XFO:0)+(X.bst?this.XMA:0)}")
r("defCl(X){return X.cam==='guardiao'?this.pcl(X,this.GUA):0}","defCl(X){return X.cam==='guardiao'?this.pcl(X,this.GUA):this.alq(X)?(X.ativ==='ca'?this.XCA:0)-(X.bst?this.XML:0):0}")
# proteção de elemento: no duelo e nos monstros
r("r.eu=this.noAnimal(r.eu,B,A);r.ele=this.noAnimal(r.ele,A,B);for(const[k,X]of[['eu',A],['ele',B]])if(X.meia","r.eu=this.aparaE(A,b,this.noAnimal(r.eu,B,A));r.ele=this.aparaE(B,a,this.noAnimal(r.ele,A,B));for(const[k,X]of[['eu',A],['ele',B]])if(X.meia")
r("caca1(v,e,m,X,f){const g=Math.max(1,f-this.prot(X,m)+this.fraqueza(X,m)-this.defCl(X));","caca1(v,e,m,X,f){const g=this.aparaE(X,m,Math.max(1,f-this.prot(X,m)+this.fraqueza(X,m)-this.defCl(X)));")
# acaba na virada da rodada; no dragão e na caça livre, a cada três golpes
r("X.jaM=0;X.buf=0;X.bebeu=false;","X.jaM=0;X.buf=0;X.bebeu=false;X.ativ=null;if(X.bst)X.bst--;")
r("guarda(X,mags,vals){X.pos=null;","guarda(X,mags,vals){if(X.antesD||X.livre)X.ativ=null;X.pos=null;")
# mercado
r("trans:this.VTRANS}[this.VIT],p1:10,p2:20}[k]","trans:this.VTRANS}[this.VIT],p1:10,p2:20,...this.VELX}[k]")
r("podePrat(X,k){","podePrat(X,k){if(this.ELX.includes(k)&&(!this.alq(X)||k!==X.elv))return false;")
r("X.ouro-=this.custa(k);X.pocoes.push(","X.ouro-=this.custa(k);if(this.ELX.includes(k)){X.elx[k]++;return true}X.pocoes.push(")
r(" lojaSo(X,n,rnd=Math.random){"," lojaSo(X,n,rnd=Math.random){const q=this.sortE(X);if(q&&this.podePrat(X,q))this.pega(X,q);")
# na história as que sobram ficam com ele
r("pocoes:[...(o.pocoes||[])],","pocoes:[...(o.pocoes||[])],elx:m('elx',{fo:0,ca:0,es:0,mu:0}),")
r("X.pocoes=[...j.pocoes];X.cour","X.pocoes=[...j.pocoes];X.elx={fo:0,ca:0,es:0,mu:0,...j.elx};X.cour")
r("j.pocoes=[...X.pocoes];return j","j.pocoes=[...X.pocoes];j.elx={...X.elx};return j")
open(F,'w').write(t)
