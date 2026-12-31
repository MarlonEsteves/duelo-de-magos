# classe pela experiência, mais forte que aprendiz; na história ela é escolhida uma vez e fica
# Primordial: um golpe e quebra; o que evolui é a proteção que sobra na rodada
import re
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
def s(a,b,n=1):
    global t;t,k=re.subn(a,lambda m:b,t);assert k==n,(k,a)
# força de cada classe, por level (3, 4, 5, 6)
s(r"FEIA:\[[^\]]*\]","FEIA:[15,18,21,24]")
s(r"\bGUA:\[[^\]]*\]","GUA:[9,11,13,15]")
s(r"\bARC:\[[^\]]*\]","ARC3:[34,40,46,52],DRUC:[20,23,26,30],VELC:10,PRIMR:[0,.01,.02,.03,.04,.06,.07,.08,.09,.1,.12,.13,.15,.16,.18,.25],LVCJ:10,CAMR:{11:'guardiao',15:'arcanista',19:'feiticeiro'},ARC:[6,9,13,17]")
r("Math.max(0,this.bate(v,c,e,A,B)-this.VEL)","Math.max(0,this.bate(v,c,e,A,B)-(A.cam&&e===this.AFEL[A.cam]?this.VELC:this.VEL))")
r(" extra(A){return(A.cam==='feiticeiro'?this.pcl(A,this.FEIA):0)+"," extra(A){return(A.cam==='feiticeiro'?this.pcl(A,this.FEIA):A.cam==='arcanista'&&A.pos===2?this.pcl(A,this.ARC3):0)+")
# pos = qual dos três dados está batendo agora (o terceiro é o do Arcanista)
r(" aplica(v,a,b,A,B,ca=0,cb=0,vb=v){"," aplica(v,a,b,A,B,ca=0,cb=0,vb=v){for(const X of[A,B])X.pos=X.pos==null?0:X.pos+1;")
r(" guarda(X,mags,vals){"," guarda(X,mags,vals){X.pos=null;X.meia=0;")
# classe: só experiência, qualquer uma
s(r" podeCam\(X\)\{[^\n]*?length>0\}"," podeCam(X){return!X.cam&&!X.jo&&X.level>=this.LVCAM},podeCamJ(j){return!j.cam&&j.nj>=this.LVCJ},viraJ(j,c){if(!this.CAMINHOS.includes(c)||j.cam===c||(j.cam?!j.tc:!this.podeCamJ(j)))return false;if(j.cam)j.tc=0;j.cam=c;return true}")
r(" abre(X){return this.CAMINHOS.filter(c=>X.nv[this.AFEL[c]]>=this.CCLA)}"," abre(X){return[...this.CAMINHOS]}")
r(",k=this.abre(X),q=this.w(X).cam;",",fo=X.atk.indexOf(Math.max(...X.atk)),k=this.abre(X).filter(c=>this.AFEL[c]===fo),q=this.w(X).cam;")
r("gd:this.limpaD(o.gd),","cam:this.CAMINHOS.includes(o.cam)?o.cam:null,tc:o.tc?1:0,gd:this.limpaD(o.gd),")
r("X.nl=j.arma?j.caj[j.arma]:0;","X.cam=j.cam||null;X.nl=j.arma?Math.max(j.caj[j.arma],X.cam&&this.CAJCL[X.cam]===j.arma?this.grauV(this.NCL):0):0;")
r("j.arma=k}const X=this.veste(j);","j.arma=k}j.cam=this.CAMR[p]||null;const X=this.veste(j);")
r('19:{f:1.42,nl:3}','19:{f:1.1,nl:3}')
# druida: cura no fim da rodada
r("xp=X.vida?this.XPD+(X.xpd||0):0,","cu=this.rega(X),xp=X.vida?this.XPD+(X.xpd||0):0,")
r("return{q,v,vive,xp,lv,cl}}","X.pos=null;X.meia=0;return{q,v,vive,xp,lv,cl,cu}}")
# Primordial
s(r" limP\(X\)\{return[^\n]*?\},"," limP(){return this.PRIMO},priR(X){return X?.jo?this.PRIMR[this.gm(X,'primo')-1]:0},quebra(X){X.primo=false;X.meia=this.priR(X)},") if t.count(" limP(X){return")==1 else None
r("if(r.g){r.so=","for(const[k,X]of[['eu',A],['ele',B]])if(X.meia&&r[k])r[k]=Math.ceil(r[k]*(1-X.meia)-1e-9);if(r.g){r.so=")
r(" segura(X,r){r.volta=0;"," segura(X,r){r.volta=0;if(X.meia)r.leva=Math.ceil(r.leva*(1-X.meia)-1e-9);")
r("bl=false,volta=0;if(X.primo&&g>this.limP(X))","bl=false,volta=0;if(X.meia)g=Math.ceil(g*(1-X.meia)-1e-9);if(X.primo&&g>this.limP(X))")
# o escudo quebra depois que o golpe é resolvido
i=t.index(" aplica(v,a,b,A,B");j=t.index("return r}",i);seg=t[i:j]
assert seg.count("\n")<14,seg
t=t[:j]+"if(r.peu)this.quebra(A);if(r.pele)this.quebra(B);"+t[j:]
# cajados
s(r"FCAJ:\{(.*?)veneno:\[14,20,26,34\]",t[t.index("FCAJ:{"):t.index("veneno:[14,20,26,34]")]+"veneno:[7,10,13,17]")
s(r"veneno:\[10,11,12,13,14,16[^\]]*\]","veneno:[5,6,6,7,7,8,9,10,11,12,13,14,15,16,17,19]")
s(r"BCG:\[[^\]]*\]","BCG:[1,1,1,1,2,2,3,3,4,4,5,5,6,7,7,8]")
# a força da classe também vale contra criaturas e dragão
r(" fimRodada(X){"," rega(X){if(X.cam!=='druida'||X.vida<=0)return 0;const v=X.vida;X.vida=Math.min(X.max,v+this.pcl(X,this.DRUC));return X.vida-v},\n fimRodada(X){")
r(" fimLeva(X){X.primo=X.refl=false}"," fimLeva(X){X.primo=X.refl=false;X.pos=null;X.meia=0;return this.rega(X)},forcaCl(X){return X.cam==='feiticeiro'?this.pcl(X,this.FEIA):X.cam==='arcanista'&&X.pos===2?this.pcl(X,this.ARC3):0}")
r("*(X.arma==='cacador'?this.fc(X):1));return r}","*(X.arma==='cacador'?this.fc(X):1))+this.forcaCl(X);return r}")
r("const g=Math.max(1,f-this.prot(X,m)+this.fraqueza(X,m));if(e===4)","const g=Math.max(1,f-this.prot(X,m)+this.fraqueza(X,m)-(X.cam==='guardiao'?this.pcl(X,this.GUA):0));if(e===4)")
r(" cacador(vals,X,mo,n,rnd=Math.random){return vals.map(v=>{const w="," cacador(vals,X,mo,n,rnd=Math.random){const p0=X.pos,l=vals.map((v,i)=>{X.pos=i;const w=")
r("return w.indexOf(Math.max(...w))})},\n","return w.indexOf(Math.max(...w))});X.pos=p0;return l},\n")
open(F,'w').write(t)
