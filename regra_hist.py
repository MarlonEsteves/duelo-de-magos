# modo história: criaturas das áreas de caça (sem rival) e as cartas que servem lá. aceita destino para simular
import sys
F=sys.argv[1] if len(sys.argv)>1 else '/home/user/duelo/regras.js';t=open(F).read()
a=" // sorte dos três golpes (1 a 6)"
assert t.count(a)==1
t=t.replace(a,""" // área de caça: três criaturas, uma mais forte que a outra. c = qual delas (0 a 2), k = reino
 VCACA:100,FERAV:[[34,84,150],[46,115,190],[52,130,220]],FERAD:[[8,15,22],[11,20,30],[13,24,36]],
 fera(c,el,k){const v=this.FERAV[k][c];return{...this.BICHOS[c],el,vida:v,max:v,dano:this.FERAD[k][c],h:0}},
 cartasCaca(rnd=Math.random){return this.baralho(rnd).filter(c=>c.ops||c.mina||c.peca)},
"""+a)
open(F,'w').write(t)
