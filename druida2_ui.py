# Druida contra o dragão, nas telas
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("P.forEach((X,k)=>{X.salvo=X.primo=X.refl=false;const g=mo.vida>0?M.rega(X):0;if(g)cura(QS[k],g)});vidas();","P.forEach(X=>{X.salvo=X.primo=X.refl=false});if(mo.vida>0){const gs=M.regaD(P,mo);gs.forEach((g,k)=>{if(g){const[x,y]=ponto(QS[k]);onda(x,y,'#7dffa8',120);cura(QS[k],g)}});if(gs[0]+gs[1]){vidas();msg('<b style=\"color:#7dffa8\">O Druida curou os dois</b>');await T(700)}}vidas();")
r("e o seu manto continua despertando.`)","e o seu manto continua despertando.${A.ben?` <span style=\"color:#7dffa8\">O Druida fortalece os dois:</span> +${M.DRDA*A.ben} por golpe, ${M.DRDD*A.ben} a menos de dano, e cura os dois a cada três dados.`:''}`)")
r("m.nfo?`<span style=","M.ben(m)?`<span style=\"color:#7dffa8\">+${M.DRDA*m.ben} por golpe<br>toma ${M.DRDD*m.ben} a menos</span>`:'',m.nfo?`<span style=")
r("escapa de um golpe fatal com 1 de vida, se não estiver quase sem vida.`","escapa de um golpe fatal com 1 de vida, se não estiver quase sem vida. Contra o dragão, fortalece e cura os dois magos.`")
r('return E.mon&&!cego()?(m===','if(E.mon?.dr)return"";return E.mon&&!cego()?(m===')
r("Se um cai, os dois perdem.`);toca('perdeu');await T(1500);M.perdeDragao(A,B);","Se um cai, os dois perdem.`);toca('perdeu');await T(1500);const mol=M.perdeDragao(A,B,mo);")
r("Os dois ficaram sem ouro. Você volta ao duelo com ${A.vida} de vida e ele com ${B.vida}.","${mol<0?'Os dois perderam metade do ouro e parte da vida.':mol?'Ele lutou bem abaixo da própria força e pagou a derrota sozinho.':'Você lutou bem abaixo da sua força e pagou a derrota sozinho.'} Você volta com ${A.vida} de vida e ele com ${B.vida}.")
r("<li>Os dois entram com a vida cheia.</li>","<li>Os dois entram com a vida cheia e saem com o dano que levaram.</li>");r("<li>Cada um volta ao duelo com o dano que levou.</li><li>São 4 prêmios: mais dano, último golpe, menos dano tomado e mais apoio. Quem vence mais, leva mais.</li>","<li>Quem lutar bem abaixo da própria força paga a derrota sozinho.</li><li>4 prêmios: mais dano, último golpe, menos dano tomado e mais apoio.</li>")
t=t.replace("VERP=19","VERP=22");open(F,'w').write(t)
