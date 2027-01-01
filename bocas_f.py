# todas as criaturas de água e fogo descansam de boca fechada; a boca aberta entra só no golpe
import json
F='/home/user/duelo/index.html';t=open(F).read();B=json.load(open('bocas.json'))
def r(a,b):
    global t;assert t.count(a)==1,(t.count(a),a[:80]);t=t.replace(a,b)
r('const BOCA={"m00":','const BOCA={'+''.join(json.dumps(k)+':'+json.dumps(v)+', ' for k,v in B.items())+'"m00":')
# a boca fecha sempre, mesmo que o outro lado já tenha começado a agir
r("if(!ehDrg(mo))Cena.monstro(1);if(q)","if(!ehDrg(mo)){await Cena.bocaPronta(1500);Cena.monstro(1);vezBoca++}if(q)")
r("if(usaGL())setTimeout(()=>id===vezCorpo&&Cena.monstro(0,0),260)","if(usaGL()){const vb=vezBoca;setTimeout(()=>vb===vezBoca&&Cena.monstro(0,0),260)}")
r("const PEITO={","let vezBoca=0;const PEITO={")
open(F,'w').write(t);print('bocas certo')

# a pintura de boca aberta entra na lista do que a cena precisa, e o golpe espera por ela (no máximo 1,5 s)
C='/home/user/duelo/cena.js';t=open(C).read()
r(".flatMap(q=>[e[q].img+'.webp',e[q].img+'m.webp',(e[q].caj?.img||e[q].img)+'.webp'])];",".flatMap(q=>[e[q].img+'.webp',e[q].img+'m.webp',(e[q].caj?.img||e[q].img)+'.webp',...(e[q].boca?[e[q].img+'b.webp']:[])])];")
r(" monstro(boca,asa,pe){"," bocaPronta(ms){const b=est&&ok&&temBoca(est);return b&&!tex[b]?Promise.race([carrega(b).catch(()=>{}),new Promise(r=>setTimeout(r,ms))]):Promise.resolve()},\n monstro(boca,asa,pe){")
open(C,'w').write(t);print('boca espera certo')
