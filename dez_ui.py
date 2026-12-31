# a tela mostra o que o elemento cortou, e só diz "venceu" para quem não tomou mais do que causou
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r("e=eu?a:b,d=r[o],df=E[o].def[e];msg(`<b>${eu?'Você venceu':'Ele venceu'}: ${M.NOME[e]} vence ${M.NOME[eu?b:a]}</b>${r.lido","e=eu?a:b,d=r[o],df=E[o].def[e];msg(`<b>${M.NOME[e]} vence ${M.NOME[eu?b:a]}: +${M.VEL} ${eu?'para você':'para ele'}, −${M.VEL} ${eu?'para ele':'para você'}</b>${r.lido")
r("b===(a+1)%4?['g','Venceu']:a===(b+1)%4?['p','Perdeu']:","r.men&&(r.g==='eu'?tomo>causo:causo>tomo)?['m',r.g==='eu'?`Cortou ${r.men}`:`Ele cortou ${r.men}`]:b===(a+1)%4?['g','Venceu']:a===(b+1)%4?['p','Perdeu']:")
r("E.res[i]=[...(r.pele?","const tomo=r.eu+(r.cou_eu||0)+(r.volta?.eu||0),causo=r.ele+(r.cou_ele||0)+(r.volta?.ele||0);E.res[i]=[...(r.pele?")
r("O número é o seu dano se vencer. Se não vencer, sai metade.","O número é a força do golpe. Vencer no elemento soma 25; perder tira 25.")
r("Três vitórias. Quem vence acerta o dano inteiro. Quem não vence acerta só metade.","Três vitórias. Quem vence no elemento soma 25 no golpe. Quem perde bate 25 a menos, e pode não tirar nada.")
r("{l:0,p:'Sua magia não venceu a dele. O que acontece?',o:['Acerta metade do dano','Não acerta nada','Acerta o dano inteiro']","{l:0,p:'O que acontece com quem vence no elemento?',o:['Soma 25 no golpe','Ganha uma carga','Ganha ouro']")
i=t.index("x:'Quem não vence");j=t.index("'",i+3);t=t[:i]+"x:'Quem vence soma 25 no golpe. Quem perde bate 25 a menos.'"+t[j+1:]
r("B.atk[1]=B.va[1]=6;B.vida=B.max=60;","B.atk[1]=B.va[1]=6;B.vida=B.max=160;")
# conta: o bônus de quem venceu aparece na soma
r("conta1(E[q],E[o],e,eu?v:vb,eu?ca:cb)}","conta1(E[q],E[o],e,eu?v:vb,eu?ca:cb)} +${M.VEL} do elemento")
r("['m','Metade']","['m','Empate']")
r("O golpe sai mais fraco: ","Sem vantagem, quem tem poucas cartas do elemento bate mais fraco: ")
r("VERP=3","VERP=6")
open(F,'w').write(t)
