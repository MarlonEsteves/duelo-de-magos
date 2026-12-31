# perder no elemento não anula mais: causa metade do golpe comum (como contra os monstros: vencer dobra, perder corta)
p='/home/user/duelo/regras.js';t=open(p).read()
for x,y in [("return{eu:0,ele:this.bate(v,ca,a,A,B),g:'eu'}","return{eu:this.fraco(v,cb,b,B,A),ele:this.bate(v,ca,a,A,B),g:'eu'}"),("return{eu:this.bate(v,cb,b,B,A),ele:0,g:'ele'}","return{eu:this.bate(v,cb,b,B,A),ele:this.fraco(v,ca,a,A,B),g:'ele'}"),(" meio(v,c,e,A,B)"," // perdeu no elemento: metade do que causaria se ninguém vencesse. No desempate (fin) não causa nada, para haver um vencedor\n fraco(v,c,e,A,B){return A.fin?0:Math.ceil(this.meio(v,c,e,A,B)/2)},\n meio(v,c,e,A,B)"),("{for(const X of[A,B]){X.vida=1;","{for(const X of[A,B]){X.fin=true;X.vida=1;"),("for(const o of X.pend)for(const[e,p]of o){","const fa=X.atk.indexOf(Math.max(...X.atk)),fm=this.manto(X);for(const o of X.pend){const q=o.find(z=>z[0]===fa&&X.atk[fa]>0),w=o.find(z=>z[0]===fm);if(q){a[fa]+=q[1];continue}if(w){d[fm]+=w[1];continue}for(const[e,p]of o){"),("d[e]+=p/o.length*.35}return{...X,atk:a","d[e]+=p/o.length*.35}}return{...X,atk:a")]:
    if y in t:continue
    assert t.count(x)==1,x;t=t.replace(x,y)
open(p,'w').write(t)
