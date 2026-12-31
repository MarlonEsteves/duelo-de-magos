# a peça e a categoria "roupa" passam a se chamar manto (a chave interna continua 'roupa')
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:130]);t=t.replace(a,b)
r("roupa:'Túnica'","roupa:'Manto'");r("roupa:'Roupa'","roupa:'Manto'");r("['eq','Roupas']","['eq','Mantos']",2)
r("escudos e roupas","escudos e mantos");r("cristais e roupas","cristais e mantos");r("chapéu, colar, túnica, botas","chapéu, colar, manto, botas")
r("A roupa de mago se conquista","O manto de mago se conquista");r("Roupa nova: ","Manto novo: ")
open(F,'w').write(t)
