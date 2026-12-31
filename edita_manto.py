D='/home/user/duelo/regras.js';V='/tmp/claude-0/s/806285010649/scratchpad/v11/regras.js'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:100]);return t.replace(a,b)
r=open(V).read()
r=s(r,"NCRI:2,","NCRI:2,ABS:1,ABV:3,DW:.75,")
r=s(r," mestre(A,e){"," // manto: o elemento com mais cristais na defesa (-1 = sem manto). Golpe desse elemento, além de vir mais fraco, vira uma carga de quem veste: guarda o dado, até MAXC. O perfurante passa por ele\n manto(X){const m=Math.max(...X.def);return m>0?X.def.indexOf(m):-1},\n mestre(A,e){")
r=s(r,"  A.vida=Math.max(0,A.vida-r.eu-ve);","  r.abs={eu:false,ele:false};for(const[k,X,Y,e,cc]of[['eu',A,B,b,ca],['ele',B,A,a,cb]])if(this.ABS&&r[k]>0&&e<4&&this.manto(X)===e&&Y.arma!=='perfurante'&&X.cargas.length<this.MAXC){X.cargas=[...X.cargas,v];r.abs[k]=true}\n  A.vida=Math.max(0,A.vida-r.eu-ve);")
r=s(r,"const D=[0,1,2,3].map(a=>[0,1,2,3].map(b=>{const r=this.choque(v,a,b,A,B);return ","const mA=B.arma==='perfurante'||A.cargas.length>=this.MAXC?-1:this.manto(A),mB=A.arma==='perfurante'||B.cargas.length>=this.MAXC?-1:this.manto(B);const D=[0,1,2,3].map(a=>[0,1,2,3].map(b=>{const r=this.choque(v,a,b,A,B);return (r.eu&&b===mA?this.ABV:0)-(r.ele&&a===mB?this.ABV:0)+")
r=s(r,"d=sobe+.35*p+.75*Math.min(","d=sobe+.35*p+(this.ABS&&(this.manto(X)<0||this.manto(X)===e)&&e===O.atk.indexOf(Math.max(...O.atk))&&O.atk[e]>0?X.def[e]?.8:2:0)+this.DW*Math.min(")
open(D,'w').write(r)
S='/tmp/claude-0/s/806285010649/scratchpad/'
open(S+'regf.js','w').write(r.replace("T=500","T=150"))
m=open(S+'mc.js').read()
if 'S.ab' not in m:
    a="S.mx=Math.max(S.mx||0,r.eu,r.ele);";m=s(m,a,a+"if(r.abs){S.ab=(S.ab||0)+r.abs.eu;S.abe=(S.abe||0)+r.abs.ele}")
    m+="\nconsole.log('ABS por partida',((S.ab||0)/S.J).toFixed(2),((S.abe||0)/S.J).toFixed(2));"
open(S+'mc.js','w').write(m);open(S+'mf.js','w').write(m.replace("/home/user/duelo/regras.js","./regf.js"))
