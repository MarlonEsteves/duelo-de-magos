# Alquimista: cura igual à de todos; até 5 poções na mesma rodada, de qualquer tipo, e as iguais somam
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
import re
r("ativ:null,elv:null,atE:0,","nfo:0,nca:0,esm:0,nb:0,elv:null,")
r("(X.ativ==='ca'?this.XCA:0)","this.XCA*(X.nca||0)")
r("(X.ativ==='fo'?this.XFO:0)"," this.XFO*(X.nfo||0)")
r("(k==='mu'?!X.jaB:X.ativ!==k||k==='es')},","(k!=='mu'||!X.jaB)},\n // quantas poções cabem na rodada\n MXB:5,limB(X){return this.alq(X)?this.MXB:1},contaB(X){X.nb=(X.nb||0)+1;X.bebeu=X.nb>=this.limB(X)},zeraB(X){X.nb=0;X.bebeu=false},")
r("if(!this.podeElx(X,k))return false;X.bebeu=true;","if(!this.podeElx(X,k)||k==='es'&&(X.esm||0)>>e&1)return false;this.contaB(X);")
r("else{X.ativ=k;X.atE=e}return true}","else if(k==='es')X.esm|=1<<e;else X['n'+k]=(X['n'+k]||0)+1;return true}")
r("X.ativ==='es'&&e===X.atE&&d>0","e>=0&&e<4&&(X.esm||0)>>e&1&&d>0")
r("if(X.antesD||X.livre)X.ativ=null;","if(X.antesD||X.livre)X.nfo=X.nca=X.esm=0;")
r("X.bebeu=false;X.ativ=null;","this.zeraB(X);X.nfo=X.nca=X.esm=0;")
r("if(!this.podeBeber(X))return 0;X.bebeu=true;","if(!this.podeBeber(X))return 0;this.contaB(X);")
r("{X.bebeu=true;return this.bebeS(","{this.contaB(X);return this.bebeS(")
# o computador: cura o que precisa, guarda Ataque para uma rodada forte
a=t.index(" bebeElxSo(X,O){");b=t.index("\n",a)
t=t[:a]+""" bebeElxSo(X,O){if(!this.alq(X)||!O||X.antesD)return;const x=X.elx,cura=X.pocoes.length&&X.vida<X.max*.35?1:0,cabe=()=>this.limB(X)-(X.nb||0)-cura,todas=k=>{while(cabe()>0&&this.bebeElx(X,k));};if(cabe()>0)this.bebeElx(X,'mu');const f=Math.min(x.fo,cabe());if(f&&(f>=this.MXB-1||X.bst||O.vida<=3*(35+this.XFO*f)||X.vida<X.max*.25))todas('fo');if(x.ca>=2||X.vida<X.max*.5)todas('ca');if(cabe()>0&&x.es)this.bebeElx(X,'es',this.forte(this.visto(O)))},"""+t[b:]
t,n=re.subn(r"(?<!\.)ALQC:[\d.]+","ALQC:1",t);assert n==1,n
# Druida: a cura por rodada, que é só dele, sobe 3
r('DRUC:[20,23,26,30]','DRUC:[23,26,29,33]')
for k,v in(("XFO",6),("XCA",8),("XMA",15)):
    t,n=re.subn(rf"(?<!\.){k}:\d+",f"{k}:{v}",t);assert n==1,(k,n)
open(F,"w").write(t)
# Druida contra o dragão: dá ataque e defesa aos dois e cura os dois a cada três dados. O que ele cura no outro conta como apoio
t=open(F).read()
r(" ehDragao(rod){"," DRDA:10,DRDD:10,ben(X){return X.antesD?X.ben||0:0},\n regaD(P,mo){const g=[0,0];P.forEach((X,k)=>{if(X.cam!=='druida'||X.vida<=0)return;P.forEach((Y,j)=>{if(Y.vida<=0)return;const v=Math.min(Y.max-Y.vida,this.pcl(X,this.DRUC));Y.vida+=v;g[j]+=v;if(j!==k)mo.st.cura[k]+=v})});return g},\n ehDragao(rod){")
r("dragao(tipo,A,B){","dragao(tipo,A,B){A.ben=B.ben=(A.cam==='druida')+(B.cam==='druida');")
r("+this.sgF(X)+this.forcaCl(X)+(X.cam==='necromante'","+this.sgF(X)+this.forcaCl(X)+this.ben(X)*this.DRDA+(X.cam==='necromante'")
r("sofre(X,f){let g=Math.max(1,f-this.defCl(X))","sofre(X,f){let g=Math.max(1,f-this.defCl(X)-this.ben(X)*this.DRDD)")
open(F,'w').write(t)
# o dragão é um desafio de verdade: lutando muito bem, a dupla vence perto de 70% das vezes (era 95%)
t=open(F).read()
r("golpes:13,fr:.07,","golpes:10,fr:.125,");r("golpes:8,fr:.128,","golpes:8,fr:.16,")
r("DRDA:10,DRDD:10","DRDA:3,DRDD:3")
# sabotagem não compensa: cada um é medido pela própria força (dano + apoio). Quem ficou abaixo de 60% do esforço do outro paga a derrota sozinho; esforço parecido, os dois perdem na mesma proporção e a diferença entre eles não muda. Carga juntada na luta perdida some
r("return{dr:tipo,tipo:'xp',t:[0,0,0],nivel:3,el:9.5,","return{dr:tipo,tipo:'xp',mf:[m(A),m(B)],t:[0,0,0],nivel:3,el:9.5,")
r("entra(X){X.antesD={","entra(X){X.antesD={c:[...X.cargas],")
r("perdeDragao(A,B){for(const X of[A,B]){X.ouro=0;this.fere(X);this.sai(X)}}","SABO:.6,PMO:.4,PIG:.6,\n esforco(mo){const f=[0,1].map(k=>(mo.st.dano[k]+mo.st.cura[k])/mo.mf[k]),x=Math.max(...f)||1;return f.map(v=>v/x)},\n // devolve quem lutou abaixo da própria força (0 ou 1), ou -1\n perdeDragao(A,B,mo){const f=this.esforco(mo),q=f.findIndex(v=>v<this.SABO);[A,B].forEach((X,k)=>{const v=X.antesD.p,c=X.antesD.c;X.antesD.f=1;this.sai(X);X.cargas=c;const p=q<0?this.PIG:q===k?this.PMO:1;X.ouro=q<0?Math.floor(X.ouro/2):q===k?0:X.ouro;X.vida=Math.max(1,Math.round(X.max*v*p))});return q}")
open(F,'w').write(t)
# equilíbrio das nove classes: só números, cada uma continua fazendo o que só ela faz
t=open(F).read()
import re
def v(k,b):
    global t;t,n=re.subn(r'(?<![A-Za-z0-9_])'+k+r':(\[[^\]]*\]|[\d.]+)',k+':'+b,t);assert n==1,(k,n)
v('GUA','[12,14,17,20]');v('NEC','[33,38,44,50]');v('ARC3','[42,50,58,66]');v('CROK','3');v('MALD','[46,52,58,64]');v('XAV','.7');v('ANV','.9');v('FEIA','[17,21,25,29]');v('XFO','5');t=t.replace('XMA:15','XMA:13');v('XCA','7')
open(F,'w').write(t)
# com Druida na dupla, o dragão conta o apoio dele na vida: a dupla vence de 75 a 80% das vezes (era 91%)
t=open(F).read()
r("vida=Math.round(d.golpes*(m(A)+m(B)))","vida=Math.round(d.golpes*(m(A)+m(B))*(1+this.DRDV[A.ben]))")
r("DRDA:3,DRDD:3","DRDA:3,DRDD:3,DRDV:[0,.13,.36]")
open(F,'w').write(t)
