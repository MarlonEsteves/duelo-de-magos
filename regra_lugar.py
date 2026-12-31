# modo história: cada rival tem um jeito (X.jt) ou o lugar tem uma regra (M.lugar), e isso muda qual cajado rende mais
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r(" bate(v,c,e,A,B){",""" // lugar: seis = o 6 sai mais; roubo = o Mercenário rouba mais; calor = os dois perdem vida no fim da rodada
 lugar:{},
 LUGAR:[{seis:.42},{casca:14,vida:.85},{roubo:12,rico:1,rouba:5},{lido:14,vida:.75},{veneno:3.5},{calor:12,furia:2.2},{frio:.2,vamp:3.4},{fera:13,vida:.82},{seco:1,rouba:3,roubo:8},{couraca:1,vida:.62,veneno:3}],
 rolaD(rnd=Math.random){const s=this.lugar.seis;return s?rnd()<s?6:1+Math.floor(rnd()*5):1+Math.floor(rnd()*6)},
 // prepara a luta: A = quem joga, B = o rival daquele lugar
 poeLugar(k,A,B){const L=this.lugar=k==null?{}:this.LUGAR[k];if(L.casca)B.casca=L.casca;if(L.lido)A.lido=L.lido;if(L.rico){B.ouro+=60;B.renda+=10}if(L.seco)A.renda=B.renda=0;if(L.couraca)B.couraca=B.escudo=true;if(L.vida)B.vida=B.max=Math.round(B.max*L.vida)},
 bate(v,c,e,A,B){""")
r("(A.arma==='perfurante'?0:this.prot(B,e)-this.fraqueza(B,e))","(A.arma==='perfurante'?0:this.prot(B,e)-this.fraqueza(B,e)+(B.casca||0))")
# lido: o rival bate mais forte quando acerta o elemento forte de quem não esconde
r("aplica(v,a,b,A,B,ca=0,cb=0){const r=this.choque(v,a,b,A,B,ca,cb);","aplica(v,a,b,A,B,ca=0,cb=0){const r=this.choque(v,a,b,A,B,ca,cb);if(A.lido&&r.g!=='eu'&&b<4&&a===this.forte(A)&&A.arma!=='oculto'){r.eu+=A.lido;r.lido=A.lido}")
r("r.ouro=Math.min(this.fc(Z),W.ouro)","r.ouro=Math.min(this.fc(Z)*(this.lugar.roubo||1),W.ouro)")
r("X.queima=0;if(v)X.veneno--;X.escudo=false;","X.queima=0;if(v)X.veneno--;X.escudo=!!X.couraca;")
r("const vive=this.tira(X,q+v),","const cl=Math.min(this.lugar.calor||0,Math.max(0,X.vida-q-v-1)),vive=this.tira(X,q+v+cl),")
r("return{q,v,vive,xp,lv}}","return{q,v,vive,xp,lv,cl}}")
r("X.salvo=X.primo=X.refl=X.escudo=false;delete X.antesD","X.salvo=X.primo=X.refl=false;X.escudo=!!X.couraca;delete X.antesD")
open(F,'w').write(t)
t=open(F).read()
r("Math.floor((1-A.vida/A.max)*100/this.fc(A)+1e-9)","Math.floor((1-A.vida/A.max)*100/this.fc(A)*(this.lugar.furia||1)+1e-9)")
import re
m=re.search(r"W\.vf=([^;,}]*)",t);assert m,'vf';t=t.replace(m.group(0),"W.vf=Math.round(("+m.group(1)+")*(this.lugar.veneno||1))",1)
# dragão: pedaços sempre, item inteiro na sorte (a mesma sorte para os dois)
r("const sorte=this.sorteCaj(),p=this.premios(mo)","const sorte=rnd()<this.DCAJ?this.sorteCaj():0,pri=rnd()<this.DPRI,p=this.premios(mo)")
r(" pagaDragao(A,B,mo){"," // cajado pronto e Primordial inteiro são raros: na maioria das vezes vêm em pedaços\n DCAJ:.35,DPRI:.35,DPED:2,\n pagaDragao(A,B,mo,rnd=Math.random){")
r("return{...w,xp:this.DXP,caj:Math.max(sorte,A.nl,B.nl),","if(w.primo&&!pri){w.pprimo=w.primo;w.primo=0}return{...w,xp:this.DXP,caj:sorte?Math.max(sorte,A.nl,B.nl):0,")
r("X.primos+=z.primo;X.bag.escudo+=z.escudo;","X.primos+=z.primo;if(z.pprimo){X.pede.primo=(X.pede.primo||0)+z.pprimo;if(X.pede.primo>=2){X.pede.primo-=2;X.primos++}}X.bag.escudo+=z.escudo;")
r("if(X.ia||k)this.ganhaCaj(X,X.arma||this.CAJCL[X.cam]||'perfurante',z.caj);","if(X.ia||k){const q=X.arma||this.CAJCL[X.cam]||'perfurante';if(z.caj)this.ganhaCaj(X,q,z.caj);else X.ped[q]=(X.ped[q]||0)+this.DPED}")
open(F,'w').write(t)

t=open(F).read()
r("A.arma==='mercenario'?this.DUELM[A.nl-1]:","A.arma==='mercenario'?this.DUELM[A.nl-1]+(this.lugar.rouba||0):")
r("const sorte=rnd()<this.DCAJ?this.sorteCaj():0,pri=rnd()<this.DPRI,","const S=()=>({c:rnd()<this.DCAJ?this.sorteCaj():0,p:rnd()<this.DPRI}),s0=S(),ss=[s0,this.igual===false?S():s0],")
r("if(w.primo&&!pri)","if(w.primo&&!ss[k].p)")
r("caj:sorte?Math.max(sorte,A.nl,B.nl):0,","caj:ss[k].c?Math.max(ss[k].c,A.nl,B.nl):0,")
r("return{p,r,sorte}}","return{p,r}}")
open(F,'w').write(t)

t=open(F).read()
r("premio(mo){const g=","premio(mo){const z=this.lugar.feras,g0=this.premioB(mo);if(z)for(const q in g0)g0[q]=Math.round(g0[q]*z);return g0},\n premioB(mo){const g=")
open(F,'w').write(t)

t=open(F).read()
r("const g=Math.min(c,X.max-X.vida);X.vida+=g;return g},\n bebeSo","const g=Math.min(Math.round(c*(this.lugar.frio||1)),X.max-X.vida);X.vida+=g;return g},\n bebeSo")
open(F,'w').write(t)

t=open(F).read()
r("Math.ceil(r[q]*this.fc(Z))","Math.ceil(r[q]*this.fc(Z)*(this.lugar.vamp||1))")
r("vida=Math.round(b.v0+b.v1*rod);","vida=Math.round((b.v0+b.v1*rod)*(this.lugar.bruta||1));")
r("[52,130,220]],FERAD:[[8,15,22],[11,20,30],[13,24,36]]","[52,130,220],[56,140,235],[60,150,250]],FERAD:[[8,15,22],[11,20,30],[13,24,36],[14,26,38],[15,28,41]]")
open(F,'w').write(t)

t=open(F).read()
r("A.arma==='perfurante'||A.arma==='oculto'?this.fc(A):0}","A.arma==='perfurante'||A.arma==='oculto'?this.fc(A):A.arma==='cacador'?this.lugar.fera||0:0}")
open(F,'w').write(t)

t=open(F).read()
r("X.vida+=g;return g},\n bebeSo","X.vida+=g;return g},\n // quanto uma poção cura naquele lugar\n cu(c){return Math.round(c*(this.lugar.frio||1))},\n bebeSo")
open(F,'w').write(t)
