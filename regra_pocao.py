# duelo: uma poção por rodada (monstro e duelo juntos). Contra o dragão e na caça, sem limite. Depois do dragão, todo ataque ganha força a cada rodada
import os
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b):
    global t;assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
r("bebe(X){if(!X.pocoes.length)return 0;const c=X.pocoes.shift(),","""podeBeber(X){return X.pocoes.length>0&&(!X.bebeu||!!X.antesD||!!X.livre)},
 // qual poção beber: a maior que não desperdiça; se todas desperdiçam, a menor
 qual(X){const f=X.max-X.vida,b=X.pocoes.filter(p=>p<=f);return b.length?Math.max(...b):X.pocoes.length?Math.min(...X.pocoes):0},
 bebe(X){if(!this.podeBeber(X))return 0;X.bebeu=true;const c=this.qual(X);X.pocoes.splice(X.pocoes.indexOf(c),1);const """)
r("while(X.pocoes.length&&X.max-X.vida>=X.pocoes[0])","while(this.podeBeber(X)&&X.max-X.vida>=this.qual(X))")
r("X.max-X.vida>=X.pocoes[0]*4","X.max-X.vida>=this.qual(X)*4")
r("fimRodada(X){","fimRodada(X){X.bebeu=false;")
r("bonus(rod){return Math.max(0,rod-20)*2}","FORCA:8,bonus(rod){return Math.max(0,rod-this.RDRAG+1)*this.FORCA}")
t=t.replace("tempestade: da rodada 21","força do dragão (antes tempestade): da rodada do dragão")
open(F,'w').write(t)
