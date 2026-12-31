# os três monstros têm a mesma dificuldade e prêmios diferentes; o prêmio cai conforme a demora. Roda depois de edita_ia.py
S='/tmp/claude-0/s/806285010649/scratchpad/';P='/home/user/duelo/regras.js';r=open(P).read()
def s(a,b,n=1):
    global r
    assert r.count(a)==n,(r.count(a),a[:110]);r=r.replace(a,b)
i=r.index(" BICHOS:[");j=r.index("\n",i)
r=r[:i]+""" // os três têm a mesma força. Todos dão OUROM de ouro e XPM de experiência; cada um soma o seu prêmio (tipo), que cai conforme os ataques usados: até 3, 4 ou 5, 6 ou mais
 OUROM:10,XPM:6,BICHOS:[{nome:'Lobo',nivel:1,tipo:'cri',t:[4,3,1]},{nome:'Orc',nivel:2,tipo:'ouro',t:[45,35,15]},{nome:'Dragão',nivel:3,tipo:'xp',t:[7,4,1]}].map(b=>({...b,dano:2,v0:9,v1:4.3})),
 faixa(h){return h<=3?0:h<=5?1:2},"""+r[j:]
s("return{...b,el,vida,max:vida}}","return{...b,el,vida,max:vida,h:0}}")
i=r.index(" // a luta vai até o monstro cair ou o mago fugir.");j=r.index("\n",r.index(" premio(mo){",i))
r=r[:i]+""" // a luta vai até o monstro cair ou o mago fugir. mo.h = ataques já usados. Fugiu: até metade do ouro básico, conforme o dano
 premio(mo){const g={ouro:this.OUROM,xp:this.XPM,cri:0};if(mo.vida>0)return{ouro:Math.floor(g.ouro/2*(1-mo.vida/mo.max)),xp:0,cri:0};g[mo.tipo]+=mo.t[this.faixa(mo.h)];return g},
 // os cristais são do elemento do monstro. onde = 'solto' (quem joga distribui) ou 'atk' (computador)
 recebe(X,g,el,onde){X.ouro+=g.ouro;if(g.cri){X[onde][el]+=g.cri;X.pend.push([[el,g.cri]])}return this.ganhaXp(X,g.xp)},"""+r[j:]
s("XPL:6,","XPL:12,");s("a cada 4, um level","a cada XPL, um level")
s("Math.max(...[0,1,2,3].map(e=>this.vale(3.5,e,V,mo)))+(1-n)*rnd()*12","Math.max(...[0,1,2,3].map(e=>this.vale(3.5,e,V,mo)))+(V.atk[el]>0&&V.atk[el]===Math.max(...V.atk)?3*n:0)+(1-n)*rnd()*12")
s("// e o nível do próprio monstro, pesando a chance de derrotar contra a ferida","// e qual dos três prêmios buscar, pelo que falta a ele e por quantos ataques vai precisar")
i=r.index(" lucro(X,mo){");j=r.index("\n",i)
r=r[:i]+""" lucro(X,mo){const c=this.custo(X,mo);if(c>X.vida*.75)return 1.5-X.vida*.6;const b=this.cacador([3.5],X,mo,1)[0],d=this.caca(3.5,b,mo.el,X,mo.dano+3.5).dano,p=mo.t[this.faixa(mo.h+Math.max(1,Math.ceil((mo.vida-this.carga(X,b))/d)))],falta=Math.max(0,this.XPL*(this.LEVELMAX-1)-X.xp),xp=this.w(X).xp*.5,bom=mo.tipo==='ouro'?p*.37*(X.ouro>60?.7:1.05):mo.tipo==='cri'?p*4.2*(X.atk[mo.el]===Math.max(...X.atk)?1.3:X.atk[(mo.el+1)%4]>0?.9:1):Math.min(p,Math.max(0,falta-this.XPM))*xp;return 4+Math.min(this.XPM,falta)*xp+bom-c*(X.vida<25?1.8:this.w(X).fe)},"""+r[j:]
open(P,'w').write(r);open(S+'regf.js','w').write(r.replace("T=500","T=150"))
