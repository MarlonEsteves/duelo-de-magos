# oitavo cajado, Oculto: o outro lado não sabe elemento, manto, título nem hábito de quem usa
import sys,os,json
F=sys.argv[1] if len(sys.argv)>1 else '/home/user/duelo/regras.js';t=open(F).read()
def tr(a,b,n=1):
    global t;assert t.count(a)==n,(a,t.count(a));t=t.replace(a,b)
FC=os.environ.get('OC','4,6,8,11')
tr("'critico','furia'],NLMAX","'critico','furia','oculto'],NLMAX")
tr("furia:[10,8,6,5]}","furia:[10,8,6,5],oculto:[%s]}"%FC)
tr("A.arma==='perfurante'?this.fc(A):0}","A.arma==='perfurante'||A.arma==='oculto'?this.fc(A):0}")
# o outro só pode chutar: supõe a mesma força em um elemento qualquer, e o chute muda a cada compra e a cada rodada
tr("visto(X){","visto(X){return X.arma==='oculto'?this.chuta(X,this.visto0(X)):this.visto0(X)},\n chuta(X,V){const k=(X.oc=X.oc??Math.floor(Math.random()*4),X.oc+X.pend.length+X.nc.reduce((a,b)=>a+b,0)+Math.round(X.vida))%4,g=l=>l.map((_,e)=>l[(e+k)%4]);return{...V,atk:g(V.atk),def:g(V.def),nv:g(V.nv)}},\n visto0(X){")
tr("pensa(vals,A,B,n,hist=[],rnd=Math.random){","pensa(vals,A,B,n,hist=[],rnd=Math.random){if(B.arma==='oculto')hist=[];")
tr('"critico":0.62}','"critico":0.62,"oculto":%s}'%os.environ.get('PO','1.5'))
tr("['vampiro','mercenario','veneno','critico','furia','cacador'][Math.floor(rnd()*(X.level<4?6:5))]","['vampiro','mercenario','veneno','critico','furia','oculto','cacador'][Math.floor(rnd()*(X.level<4?7:6))]")
open(F,'w').write(t)
