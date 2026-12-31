# PVP: com duas pessoas, o cajado do dragão é escolhido por cada uma (nada automático para o outro) e a sorte vem toda do mesmo sorteio
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r("c:rnd()<this.DCAJ?this.sorteCaj():0","c:rnd()<this.DCAJ?this.sorteCaj(rnd):0")
r("if(X.ia||k){const q=X.arma","if(X.ia||(k&&!this.pvp)){const q=X.arma")
r("X.ia||k?'atk':'solto'","X.ia||(k&&!this.pvp)?'atk':'solto'")
open(F,'w').write(t)
