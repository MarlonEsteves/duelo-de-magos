# ritmo: etapas até a classe, 4 criaturas antes do dragão e defesa mais forte (os ataques não mudam). Roda depois do regra_fases.py
import sys,re
p=sys.argv[1] if len(sys.argv)>1 else '/home/user/duelo/regras.js';t=open(p).read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
# Aprendiz, Especialista, Mestre, Mago do elemento (cartas) e só então a classe dele
s("NVC:[1,3,5,8]","NVC:[1,2,3,5]");s("LVCAM:2,CCLA:2","LVCAM:3,CCLA:4");s("XPN:[0,12,28,46,66]","XPN:[0,16,38,70,108,150]")
s("LEVELMAX:5,VIDAL:20","LEVELMAX:6,VIDAL:30")
s("X.nc[this.AFEL[c]]>=this.CCLA","X.nv[this.AFEL[c]]>=this.CCLA")
s("l[Math.max(0,X.level-2)]","l[Math.max(0,X.level-3)]");s("this.DRU[X.level-2]","this.DRU[X.level-3]");s("this.DRU.slice(0,X.level-1)","this.DRU.slice(0,X.level-2)")
# criaturas nas rodadas 3, 5, 7 e 9; dragão na 11
s("temMonstro(rod){return rod>4&&rod%2===1}","temMonstro(rod){return rod>2&&rod%2===1}");s("RDRAG:9","RDRAG:11");s("rod<4?0:","rod<6?0:")
# defesa: cristal no manto dá mais vida, o manto segura parte das cargas e as poções curam mais
s("DV:5","DV:8,MCG:.03,MCGX:.6");s("CURA1:15","CURA1:30");s("CURA2:30","CURA2:60")
s(" golpe(v,e,A,B){"," // manto contra cargas: cada cristal na defesa, de qualquer elemento, corta MCG da parte carregada, até MCGX\n corta(c,A,B){return c?Math.floor(c*Math.min(this.MCGX,this.MCG*B.def.reduce((a,b)=>a+b,0))+1e-9):0},\n golpe(v,e,A,B){")
s(" bate(v,c,e,A,B){return this.golpe(v+c,e,A,B)"," bate(v,c,e,A,B){return this.golpe(v+c-this.corta(c,A,B),e,A,B)")
s("VIDA:370","VIDA:400")
s("mercenario:[2,4,6,9]","mercenario:[1,2,3,4]");s("veneno:[6,8,10,13]","veneno:[7,10,13,17]");s("furia:[14,11,8,6]","furia:[10,8,6,5]")
# Transmutação: só o preço da carta, sem cobrar por cristal, e garantida na loja nas rodadas 6 e 8
s("TROCAC:2","TROCAC:0");s("this.VIT=vs[Math.floor(rnd()*vs.length)];","this.VIT=rod===6||rod===8?'trans':vs[Math.floor(rnd()*vs.length)];")
s("perfurante:[1,1,2,4]","perfurante:[0,0,0,1]");s("cacador:[2.7,3.4,4.1,5.2]","cacador:[3.5,4.4,5.3,6.6]")
# todo monstro dá um pouco dos três; o foco só soma por cima
s("OUROM:15,XPM:6,CRIM:1,","OUROM:25,XPM:6,CRIM:2,");s("tipo:'cri',t:[4,3,2]","tipo:'cri',t:[4,3,1]");s("tipo:'ouro',t:[45,35,15]","tipo:'ouro',t:[35,25,10]")
open(p,'w').write(t)
