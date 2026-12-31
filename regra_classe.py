# classe conquistada: level 2 (experiência dos duelos) + cartas do elemento dela. O poder cresce a cada level. Roda depois do regra_loja.py
import sys,re
p=sys.argv[1] if len(sys.argv)>1 else '/home/user/duelo/regras.js';t=open(p).read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
s("LVCAM:1","LVCAM:2,CCLA:2,XPD:4,XPN:[0,12,28,46,66]")
t=re.sub(r"FEIA:\d+","FEIA:[2,3,5,7]",t,1);t=re.sub(r"GUA:\d+","GUA:[1,2,3,4]",t,1);t=re.sub(r"ARC:\d+","ARC:[6,9,13,17]",t,1);t=re.sub(r"DRU:-\d+","DRU:[60,20,20,20]",t,1);t=re.sub(r"FEIV:\d+","FEIV:20",t,1)
s("A.cam==='feiticeiro'?this.FEIA:0","A.cam==='feiticeiro'?this.pcl(A,this.FEIA):0")
s("B.cam==='guardiao'?this.GUA:0","B.cam==='guardiao'?this.pcl(B,this.GUA):0")
s("X.cam==='guardiao'?this.GUA:0","X.cam==='guardiao'?this.pcl(X,this.GUA):0")
s("X.cam==='arcanista'?this.ARC:0","X.cam==='arcanista'?this.pcl(X,this.ARC):0")
# experiência: todo duelo dá, e cada dado vencido dá mais 1
i=t.index(" ganhaXp(X,x){");j=t.index("return n},",i)+len("return n},")
t=t[:i]+" ganhaXp(X,x){X.xp+=x;let n=0;while(X.level<this.LEVELMAX&&X.xp>=this.XPN[X.level]){X.level++;const v=this.VIDAL+(X.cam==='druida'?this.DRU[X.level-2]:0);X.max+=v;X.vida+=v;n++}return n},\n pcl(X,l){return l[Math.max(0,X.level-2)]},"+t[j:]
s("this.XPL*(this.LEVELMAX-1)-X.xp","this.XPN[this.LEVELMAX-1]-X.xp")
s("const vive=this.tira(X,q+v);X.salvo=false;X.hoje={};return{q,v,vive}}","const vive=this.tira(X,q+v),xp=X.vida?this.XPD+(X.xpd||0):0,lv=xp?this.ganhaXp(X,xp):0;X.xpd=0;X.salvo=false;X.hoje={};return{q,v,vive,xp,lv}}")
# quais classes a pessoa já pode seguir
i=t.index(" podeCam(X){");j=t.index("\n",i)
t=t[:i]+" abre(X){return this.CAMINHOS.filter(c=>X.nc[this.AFEL[c]]>=this.CCLA)},\n podeCam(X){return!X.cam&&X.level>=this.LVCAM&&this.abre(X).length>0},"+t[j:]
i=t.index(" segueCam(X,cam,e){");j=t.index("\n",i)
t=t[:i]+" segueCam(X,cam,e){X.cam=cam;const v=cam==='druida'?this.DRU.slice(0,X.level-1).reduce((a,b)=>a+b,0):cam==='feiticeiro'?-this.FEIV:0;X.max+=v;X.vida=Math.max(1,Math.min(X.max,X.vida+v));if(X.arma&&X.arma===this.CAJCL[cam])X.nl=Math.max(X.nl,this.NCL)},"+t[j:]
s(",k=Object.keys(w),q=this.w(X).cam;",",k=this.abre(X),q=this.w(X).cam;")
s('aplica(v,a,b,A,B,ca=0,cb=0){const r=this.choque(v,a,b,A,B,ca,cb);','aplica(v,a,b,A,B,ca=0,cb=0){const r=this.choque(v,a,b,A,B,ca,cb);if(r.g){const V=r.g==="eu"?A:B;V.xpd=(V.xpd||0)+1}')
open(p,'w').write(t)
