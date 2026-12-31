F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b):
    global t;assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
r("<li>Os dois entram com a vida cheia.</li><li>O golpe dele pega os dois.</li><li>Se um cair, os dois perdem.</li>","<li>Os dois entram com a vida cheia.</li><li>O golpe dele pega os dois. Se um cair, os dois perdem.</li><li>Cada um volta ao duelo com o dano que levou.</li>")
r("Os dois ficaram sem ouro e voltam com a vida que tinham antes.","Os dois ficaram sem ouro. Você volta ao duelo com ${A.vida} de vida e ele com ${B.vida}.")
r("Sua vida voltou ao que era antes.","Com o dano da luta, você volta ao duelo com ${A.vida} de vida e ele com ${B.vida}.")
open(F,'w').write(t)
