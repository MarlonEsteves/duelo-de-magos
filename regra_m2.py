# o manto desperta no segundo golpe, não no terceiro (pedido de quem joga)
import re
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("MMK:3,MPT:3","MMK:2,MPT:2");r("Na terceira ele desperta","Na segunda ele desperta")
r("X.mm=0;let g=v;","X.mm=0;X.mw=1;let g=v;")
open(F,'w').write(t)
F='/home/user/duelo/index.html';t=open(F).read()
r("A.mm=2;pinta();vidas();await fala('Agora você tem um manto de Fogo. Cada golpe que você leva acende uma marca, na borda da cena. Já há duas acesas. Na terceira, ele desperta","A.mm=1;pinta();vidas();await fala('Agora você tem um manto de Fogo. Cada golpe que você leva acende uma marca, na borda da cena. Já há uma acesa. Na segunda, ele desperta")
r("o:['Três','Um','Dez'],x:'São três.","o:['Dois','Cinco','Dez'],x:'São dois.")
r("// a terceira marca acendeu","// a última marca acendeu");r("// as três marcas do manto","// as marcas do manto")
# as marcas ficam acesas até o manto despertar, e o poder que espera o próximo golpe continua brilhando ali
r("c.className=i<(X.mm||0)?'on':'')","c.className=X.mw||X.ma>0||i<(X.mm||0)?'on':'');d.classList.toggle('atv',X.ma>0||X.mt>0)")
r(" marcasMt();await T(480)}"," X.mw=0;marcasMt();await T(480)}")
# o que o manto fez aparece na própria frase, porque durante a luta o resto do texto fica escondido
r("de ${M.NOME[e]} despertou</b>${[eu?`Curou ${w.v} de vida.`:`Ele curou ${w.v} de vida.`,`Explodiu: −${w.v} ${alvo==='mon'?'no monstro':eu?'nele':'em você'}.`,`O próximo golpe ${eu?'seu':'dele'} bate de novo.`,`Os próximos ${M.MPT} golpes ${eu?'em você':'nele'} saem ${pct(w.v)} mais fracos.`][e]}`)","de ${M.NOME[e]} despertou: ${[`curou ${w.v}`,`explodiu, −${w.v} ${alvo==='mon'?'no monstro':eu?'nele':'em você'}`,`o próximo golpe ${eu?'seu':'dele'} bate duas vezes`,`${M.MPT} golpes ${pct(w.v)} mais fracos ${eu?'em você':'nele'}`][e]}</b>`)")
i=t.rindex('</style>');t=t[:i]+'''.mms.atv{padding:5px 8px;margin:-5px -8px;border-radius:20px;background:color-mix(in srgb,var(--c) 45%,#06181e);box-shadow:0 0 0 2px var(--c),0 0 14px 4px var(--c);animation:mat 1s ease-in-out infinite alternate}@keyframes mat{to{box-shadow:0 0 0 2px #fff,0 0 22px 8px var(--c)}}@media (prefers-reduced-motion:reduce){.mms.atv{animation:none}}'''+t[i:]
r("VERP=25","VERP=26");open(F,'w').write(t)
# desenho: o manto já nasce com o emblema do elemento e a barra dourada, e cresce a cada nível
F='/home/user/duelo/cena.js';t=open(F).read()
r("if(nl>2.5&&Jo!=1){","if(nl>.5&&Jo!=1){");r("R0=.075+.018*step(3.5,nl)","R0=.062+.011*nl")
r("vec3 me=nl<1.5?vec3(.78,.84,.92):nl<3.5?vec3(1.,.74,.27)","vec3 me=nl<3.5?vec3(1.,.74,.27)")
r("*m.r*.3*pu*(nl-2.)","*m.r*.3*pu*max(.6,nl-2.)")
r("if(nl>1.5){vec2 g=fract(","if(nl>.5){vec2 g=fract(");r("br=max(br,z*(nl-1.)*.3)","br=max(br,z*max(.6,nl-1.)*.3)")
open(F,'w').write(t)
