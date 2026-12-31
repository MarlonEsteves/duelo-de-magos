# depois do dragão cada um volta com o prejuízo: a parte da vida que perdeu na luta sai da vida que tinha antes
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b):
    global t;assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
r("e saem com a porcentagem que tinham","e cada um volta com o prejuízo: perdeu metade na luta, fica com metade da vida que tinha")
r("X.antesD={p:X.vida/X.max,","X.antesD={p:X.vida/X.max,f:1,")
r("sai(X){const a=X.antesD;X.vida=Math.max(1,Math.round(X.max*a.p));","VMIN:.1,fere(X){X.antesD.f=X.vida/X.max},\n sai(X){const a=X.antesD;X.vida=Math.max(1,Math.round(X.max*Math.max(a.p*a.f,Math.min(a.p,this.VMIN))));")
r("pagaDragao(A,B,mo){","pagaDragao(A,B,mo){this.fere(A);this.fere(B);")
r("for(const X of[A,B]){X.ouro=0;this.sai(X)}","for(const X of[A,B]){X.ouro=0;this.fere(X);this.sai(X)}")
open(F,'w').write(t)
