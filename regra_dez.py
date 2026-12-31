# vantagem do elemento: quem vence soma 25 no golpe; quem perde fica com 25 a menos, podendo chegar a zero
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r("fraco(v,c,e,A,B){return A.fin?0:this.meio(v,c,e,A,B)}","VEL:25,fraco(v,c,e,A,B){return A.fin?0:Math.max(0,this.bate(v,c,e,A,B)-this.VEL)}")
r("return{eu:this.fraco(vb,cb,b,B,A),ele:this.bate(v,ca,a,A,B),g:'eu'}","return{eu:this.fraco(vb,cb,b,B,A),ele:this.bate(v,ca,a,A,B)+this.VEL,g:'eu',cheio:this.bate(vb,cb,b,B,A)}")
r("return{eu:this.bate(vb,cb,b,B,A),ele:this.fraco(v,ca,a,A,B),g:'ele'}","return{eu:this.bate(vb,cb,b,B,A)+this.VEL,ele:this.fraco(v,ca,a,A,B),g:'ele',cheio:this.bate(v,ca,a,A,B)}")
r("r=this.choque1(v,a,b,A,B,ca,cb,vb);","r=this.choque1(v,a,b,A,B,ca,cb,vb);if(r.g){r.so=r.g==='eu'?r.eu:r.ele;r.men=r.cheio-r.so}")
open(F,'w').write(t)
