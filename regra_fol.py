# pedido: Primordial em 20 na história, escudos valem contra monstro, preço da Couraça abaixo do Primordial, história com tempo de escolher a classe e chegar ao dragão
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r("PRIMOJ:[30,25,20,15,10]","PRIMOJ:[20,18,15,12,10]")
r("VPRIMO:10","VPRIMO:15,VCOUR:10")
r("refl:this.VREFL,escudo:15,","refl:this.VREFL,escudo:this.VCOUR,")
r("c.push({escudo:true,v:15}","c.push({escudo:true,v:this.VCOUR}")
# monstro: Primordial barra, Couraça corta, Revide devolve. O golpe já vem com manto e armadura descontados
r(" golpeia(v,e,mo,X,f,c=0){const r=this.caca(v,e,mo.el,X,f,c);if(mo.def&&r.dano)r.dano=Math.max(1,r.dano-mo.def);return r},",""" golpeia(v,e,mo,X,f,c=0){const r=this.caca(v,e,mo.el,X,f,c);if(mo.def&&r.dano)r.dano=Math.max(1,r.dano-mo.def);return this.segura(X,r)},
 segura(X,r){r.volta=0;if(X.primo&&r.leva>this.limP(X)){r.leva=0;r.bl=true;return r}if(X.escudo){r.leva=this.corE(r.leva,X);r.cort=true}if(X.refl&&r.leva>1){r.volta=this.volE(r.leva,X);r.leva-=r.volta}return r},
 // o Primordial só adianta se o pior golpe do monstro passar do limite
 adianta(X,k,mo){return k!=='primo'||[0,1,2,3].some(e=>this.caca(1,e,mo.el,X,mo.dano+6).leva>this.limP(X))},
 fimLeva(X){X.primo=X.refl=false;X.escudo=!!X.couraca},""")
# classe na história: também vale a experiência ganha na própria luta, igual ao duelo
r("X.level=this.grau(j.nj);X.xp=j.xp;","X.level=this.grau(j.nj);X.xp=X.xp0=j.xp;")
r("podeCam(X){return!X.cam&&X.level>=this.LVCAM&&","podeCam(X){return!X.cam&&(X.level>=this.LVCAM||!!X.jo&&X.xp-X.xp0>=this.XPN[this.LVCAM-1])&&")
r("this.DRU.slice(0,X.level-2)","this.DRU.slice(0,Math.max(1,X.level-2))")
r("X.cam==='druida'?this.DRU[g-3]||0:0","X.cam==='druida'&&g>3?this.DRU[g-3]||0:0")
# duelos da história: os dois entram com mais vida, na mesma proporção
r(" // o que a fase muda nos monstros:",""" FOLJ:{1:1.4,3:1.4,5:1.3,7:1.3,9:1.4,11:2.2,13:1.5,15:2.3,17:1.8,19:2.4},
 folego(p,A,B){const f=this.FOLJ[p]||1;for(const X of[A,B])X.vida=X.max=Math.round(X.max*f)},
 // o que a fase muda nos monstros:""")

r("19:{f:1.55,nl:3}","19:{f:1.42,nl:3}")
# desmanche: quem joga escolhe de quais cajados tirar os pedaços (o = [[cajado, quantos], ...]); sem escolha, vale a ordem antiga (computador)
r("desmancha(p,k,f){const o=this.desmancho(p,k,f);","""valeD(p,k,f,o){return Array.isArray(o)&&o.every(([q,n])=>q!==k&&n>0&&n<=(p[q]||0))&&o.reduce((a,x)=>a+x[1],0)===f*this.TROCAP},
 precisaD(X,k){return X.arma===k?this.sobraF(X,k):X.jo?0:Math.max(0,this.PECAS-this.meus(X,k)-this.volta(X))},
 desmancha(p,k,f,e){const o=this.valeD(p,k,f,e)?e:this.desmancho(p,k,f);""")
r("forjaJ(j,k){","forjaJ(j,k,o){");r("this.desmancha(j.ped,k,f)","this.desmancha(j.ped,k,f,o)")
r("paga(X,k){","paga(X,k,o){");r("this.desmancha(X.ped,k,fa)","this.desmancha(X.ped,k,fa,o)")
r("sobe(X){if","sobe(X,o){if");r("this.paga(X,X.arma)","this.paga(X,X.arma,o)")
r("monta(X,tipo){if(X.arma===tipo)return this.sobe(X)","monta(X,tipo,o){if(X.arma===tipo)return this.sobe(X,o)");r("this.paga(X,tipo)","this.paga(X,tipo,o)")
open(F,'w').write(t)
