# carregar só vale com as três cargas. usado no jogo e no simulador: python3 cargas_regra.py arquivo
import sys
f=sys.argv[1];t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(a,t.count(a));t=t.replace(a,b)
r(" carga(X,e){return e<4?"," // só dá para soltar com as três cargas juntas\n cheia(X){return X.cargas.length>=this.MAXC},\n carga(X,e){return e<4?")
r("gasta(X,e){const c=","gasta(X,e){if(!this.cheia(X))return 0;const c=")
r("if(nc&&rnd()<.4)s=ord[2]","if(this.cheia(X)&&rnd()<.4)s=ord[2]")
r("if(t<mo.vida&&nc&&t+k[j]>=mo.vida)","if(t<mo.vida&&this.cheia(X)&&t+k[j]>=mo.vida)")
r("if(nc&&!((O.refl","if(this.cheia(X)&&!((O.refl")
r("&&(mata||nc===this.MAXC||X.vida<this.w(X).sv||(!this.temMonstro(rod+1)&&nc>1)))s=h;",")s=h;")
r("m[ord[0]]=4;return{m,s}},","m[ord[0]]=4;return{m,s}},",1)
r("this.bate(v,this.carga(V,e),e,V,X)).map(d=>","this.bate(v,this.cheia(O)?this.carga(V,e):0,e,V,X)).map(d=>")
r("p=(q>1?.8:q?.45:.2)","p=(this.cheia(O)?.8:q>1?.35:.2)")
r("g=O.cargas.length?this.carga(V,e)+4:0","g=this.cheia(O)?this.carga(V,e)+4:0")
r("c=this.carga(O,e);let t=0","c=this.cheia(O)?this.carga(O,e):0;let t=0")
# a espera é paga: as três juntas batem 40% mais forte (empata com quem ataca sempre)
r("carga(X,e){return e<4?X.cargas.reduce((a,v)=>a+v+this.forca(X,e)+this.CLV*this.dado(X)+(X.cam==='arcanista'?this.pcl(X,this.ARC):0),0):0}","CGC:1.4,carga(X,e){const n=X.cargas.length;return e<4&&n?Math.round((this.cheia(X)?this.CGC:1)*X.cargas.reduce((a,v)=>a+v+this.forca(X,e)+this.CLV*this.dado(X),0))+(X.cam==='arcanista'?n*this.pcl(X,this.ARC):0):0}")
# na história, o dragão aguenta 20% a mais: a carga cheia e o poder que cresce com a vida o deixaram fácil (mede 80%, como antes)
r("(1+this.DRDV[A.ben]));return{dr:tipo","(1+this.DRDV[A.ben])*(A.jo||B.jo?1.2:1));return{dr:tipo")
open(f,'w').write(t)
