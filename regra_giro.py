# giro de itens: pedaços de outros cajados se desmancham (2 valem 1); Primordial de 30 a 10 na história e 20 no duelo
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r(",PRIMO:10,VPRIMO",",PRIMO:20,PRIMOJ:[30,25,20,15,10],VPRIMO") if ",PRIMO:10,VPRIMO" in t else r("PRIMO:10,VPRIMO","PRIMO:20,PRIMOJ:[30,25,20,15,10],VPRIMO")
r("limP(X){return this.PRIMO-((X.jo?.mel.primo||1)-1)},","limP(X){return X.jo?this.PRIMOJ[Math.min(5,X.jo.mel.primo||1)-1]:this.PRIMO},")
r(" jun(X,k){return X.pecas+(X.ped[k]||0)},",""" TROCAP:2,resto(p,k){return Object.keys(p).reduce((a,q)=>a+(q===k?0:p[q]||0),0)},
 // o que se desmancha para render f peças do cajado k: primeiro os cajados de que há menos pedaços
 desmancho(p,k,f){let n=f*this.TROCAP;const o=[];for(const q of Object.keys(p).filter(q=>q!==k&&p[q]>0).sort((a,b)=>p[a]-p[b])){if(!n)break;const x=Math.min(n,p[q]);o.push([q,x]);n-=x}return o},
 desmancha(p,k,f){const o=this.desmancho(p,k,f);for(const[q,x]of o)p[q]-=x;return o},
 // sem desmanchar nada
 meus(X,k){return X.pecas+(X.ped[k]||0)},
 sobraF(X,k){return X.jo?0:Math.max(0,this.PECAS-this.meus(X,k))},
 jun(X,k){return this.meus(X,k)+(X.jo?0:Math.floor(this.resto(X.ped,k)/this.TROCAP))},""")
r("paga(X,k){const p=Math.min(this.PECAS,X.ped[k]||0);","paga(X,k){const fa=this.sobraF(X,k);this.desmancha(X.ped,k,fa);X.pecas+=fa;const p=Math.min(this.PECAS,X.ped[k]||0);")
r(" forjaJ(j,k){if(!this.podeJ(j,k))return false;j.ped[k]-=this.custoJ(j,k);",""" faltaJ(j,k){return Math.max(0,(this.custoJ(j,k)??0)-(j.ped[k]||0))},
 // com o desmanche de pedaços de outros cajados
 podeD(j,k){return this.custoJ(j,k)!=null&&this.faltaJ(j,k)*this.TROCAP<=this.resto(j.ped,k)},
 forjaJ(j,k){if(!this.podeD(j,k))return false;const c=this.custoJ(j,k),f=this.faltaJ(j,k);this.desmancha(j.ped,k,f);j.ped[k]=(j.ped[k]||0)+f-c;""")
open(F,'w').write(t)
