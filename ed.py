s=open('regra_oculto.py').read()
i=s.index('tr("return{...X,atk:a');j=s.index('tr("pensa(vals,A,B,n,hist')
s=s[:i]+'''# o outro só pode chutar: supõe a mesma força em um elemento qualquer, e o chute muda a cada compra e a cada rodada
tr("visto(X){","visto(X){return X.arma==='oculto'?this.chuta(X,this.visto0(X)):this.visto0(X)},\\n chuta(X,V){const k=(X.oc=X.oc??Math.floor(Math.random()*4),X.oc+X.pend.length+X.nc.reduce((a,b)=>a+b,0)+Math.round(X.vida))%4,g=l=>l.map((_,e)=>l[(e+k)%4]);return{...V,atk:g(V.atk),def:g(V.def),nv:g(V.nv)}},\\n visto0(X){")
'''+s[j:]
i=s.index('# quem usa também');j=s.index("open(F,'w').write(t)");s=s[:i]+s[j:]
open('regra_oculto.py','w').write(s)
