# um botão só para a carga: junta três, e aí ele vira Soltar. um raio só na tela
import subprocess
I='/home/user/duelo/index.html'
subprocess.run(['python3','cargas_regra.py','/home/user/duelo/regras.js'],check=True)
t=open(I).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(a[:90],t.count(a));t=t.replace(a,b)
r(",selo=e=>e===5?",""",RCG=n=>`<i class="rcg" style="--n:${n}" aria-hidden="true">${RAIO}${RAIO}</i>`,selo=e=>e===5?""")
r('`<span class="selo e4">${RAIO}<span>Carga</span></span>`','`<span class="selo e4"><span>Carga</span></span>`')
# o meu raio mora no botão; o dele fica debaixo da vida, um só, que enche por terços
r('${m.cargas.length?`<span class="cg" aria-label="${m.cargas.length} cargas">${RAIO.repeat(m.cargas.length)}</span>`','${m.cargas.length&&m!==E.eu?`<span class="cg" aria-label="${m.cargas.length} de ${M.MAXC} cargas">${RCG(m.cargas.length)}</span>`')
i=t.index('<button data-c="4" ${es&&');j=t.index("${X.cam==='feiticeiro'&&!E.mon&&!E.tut?`<button class=\"sang\"",i)
t=t[:i]+"""${M.cheia(X)?`<button class="crg" data-c="solta" aria-pressed="${E.solta>=0}" ${es&&(E.solta>=0||E.sel>=0||E.meu.some(e=>e<4))?'':'disabled'}>${RCG(3)}<span>Soltar</span></button>`:`<button class="crg" data-c="4" ${es&&E.sel>=0&&tem<M.MAXC?'':'disabled'}>${RCG(tem)}<span>Carregar<small>${tem?`${tem} de ${M.MAXC}`:'pula o ataque'}</small></span></button>`}"""+t[j:]
r(",pt=k=>[0,1,2].map(i=>`<i class=\"${i<k?'on':''}\"></i>`).join('')","")
# modo automático: só solta com as três
r("  OP('sn','Soltar quando tiver',[[1,'1 dado'],[2,'2 dados'],[3,'3 dados']]),\n","")
r("nc>=AUC.sn&&lug","M.cheia(X)&&lug")
# mercado e prêmio
r("'Ele está sem cargas'}. Pelo que","'Ele está sem cargas'}. Pelo que")
# livro
r("ou use os dois primeiros para carregar e solte no terceiro.","e solte nela as três cargas.")
r("(C.cargas=[6,5],M.carga(C,0))","(C.cargas=[6,5,5],M.carga(C,0))")
r("gMesa(gDado(6,4,5),gDado(5,4,5),gDado(4,0,1,1,C,ca))}<p>Em vez de atacar, você pode guardar a força do dado, até ${M.MAXC} vezes. Aqui, o 6 e o 5 foram soltos no 4.</p><p>Enquanto carrega, você leva o golpe dele. Os raios embaixo da vida mostram quantas cargas cada um tem.</p>`","gMesa(gDado(6,4,5),gDado(5,4,5),gDado(5,4,5))}<p>Em vez de atacar, você pode guardar a força do dado. Com ${M.MAXC} cargas, o botão Carregar vira Soltar, e todas entram no mesmo golpe, 40% mais fortes. Estas três somam ${ca}.</p><p>Enquanto carrega, você leva o golpe dele. O raio embaixo da vida dele mostra o quanto ele já carregou.</p>`")
r("<p>Você pode pular um ataque para guardar a força do dado. Dá para guardar até ${M.MAXC} cargas.</p><p>Quando soltar, todas entram no mesmo golpe. O preço","<p>Você pode pular um ataque para guardar a força do dado. São ${M.MAXC} cargas, e só dá para soltar com todas.</p><p>Com a terceira, o botão Carregar vira Soltar: elas entram juntas no mesmo golpe, 40% mais fortes. O preço")
r("<p>Os raios embaixo da vida mostram quantas cargas o outro mago tem. Com três, espere um golpe enorme.</p>","<p>O raio embaixo da vida do outro mago mostra o quanto ele já carregou. Cheio, espere um golpe enorme.</p>")
r("<li>Ele está com três cargas? É hora do escudo.</li>","<li>O raio dele está cheio? É hora do escudo.</li>")
# aula
r("await luta([6,5,2],[2,0,3],{v:true});await fala('Você pode pular","await luta([6,5,5],[2,0,3],{v:true});await fala('Você pode pular")
r("await faz('Guarde o 5 também.','.extra [data-c=\"4\"]',()=>E.meu[1]===4);await magia(2,2,'O 2 é fraco para guardar. Ele lança <b class=\"e3\">Terra</b>: responda.','Quem tem vantagem contra Terra é o Ar.');await lanca();","await faz('Guarde o 5 também.','.extra [data-c=\"4\"]',()=>E.meu[1]===4);await faz('Falta uma. Só dá para soltar com as três.','.extra [data-c=\"4\"]',()=>E.meu[2]===4);await lanca();")
r("B.vida=Math.max(B.vida,200);await luta([4],[1],{v:true});await faz('Você tem duas cargas. Toque em Soltar: elas entram todas no mesmo golpe.'","B.vida=Math.max(B.vida,200);await luta([4],[1],{v:true});await faz('Três cargas: o botão virou Soltar. Toque nele, e elas entram todas no mesmo golpe.'")
r("Esse é o ataque carregado. Dá para guardar até três cargas. E ele também sabe fazer isso.","Esse é o ataque carregado. E ele também sabe fazer isso.")
r("Olhe os raios embaixo da vida dele: são três cargas. Vem um golpe enorme. Hora de usar escudo.","Olhe o raio embaixo da vida dele: está cheio. Vem um golpe enorme. Hora de usar escudo.")
# segurar para valer: o que gasta ou solta poder não sai com um toque sem querer. desligar é só tocar
SG="${E.%s>=0?'':'data-sga'} data-c="
r('data-c="solta" aria-pressed',SG%'solta'+'"solta" aria-pressed')
r('class="sang" data-c="sac"','class="sang" '+SG%'sac'+'"sac"')
r('class="mald" data-c="sac"','class="mald" '+SG%'sac'+'"sac"')
r('<button data-c="pocao"',"<button ${variasP(X)?'':'data-sga'} data-c=\"pocao\"")
r('<button data-c="ali"','<button data-sga data-c="ali"')
r("const b=ev.target.closest('[data-seg]');larga();feito=false;if(!b||b.disabled||b.getAttribute('aria-disabled')==='true'||!toque||","const b=ev.target.closest('[data-seg],[data-sga]'),sg=b?.matches('[data-sga]');larga();feito=false;if(!b||b.disabled||b.getAttribute('aria-disabled')==='true'||!sg&&!toque||")
r("t:setTimeout(()=>{larga();if(b.isConnected","t:setTimeout(()=>{larga();if(sg){if(b.isConnected&&!b.disabled){feito=true;b.click()}return}if(b.isConnected")
r("if(feito&&ev.detail){feito=false;return}","if(feito&&ev.detail){feito=false;return}if(ev.detail&&b.matches('[data-sga]')){if(!E.tut)msg('<b>Segure o botão</b>');return}")
r("closest('.ct,.lin2,.prat')","closest('.ct,.lin2,.prat,.extra')")
r("Toque nele, e elas entram todas no mesmo golpe.","Segure o botão, e elas entram todas no mesmo golpe.")
r("Beba a poção: não gasta a sua jogada. É uma por rodada.","Beba a poção: segure o botão. Não gasta a sua jogada, e é uma por rodada.")
r("await faz('Toque em Soltar.'","await faz('Segure o botão Soltar.'")
r("o botão Carregar vira Soltar, e todas entram","o botão Carregar vira Soltar. Segure, e todas entram")
css='''
[data-sga]{position:relative;overflow:hidden;touch-action:none!important;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}
[data-sga]::after{content:'';position:absolute;inset:0;background:currentColor;transform:scaleX(0);transform-origin:left;opacity:0;pointer-events:none}
[data-sga].enche::after{opacity:.42;transform:scaleX(1);transition:transform var(--seg) linear}
.rcg{position:relative;display:block;flex:none;width:17px;height:17px}
.rcg svg{position:absolute;inset:0;width:100%!important;height:100%!important;display:block!important;opacity:.28}
.rcg svg+svg{opacity:1;clip-path:inset(calc(100% - var(--n)*33.34%) 0 0 0)}
.cg .rcg{width:18px;height:18px}
.extra>.crg{flex-direction:row!important}
.extra:not(:has(>:nth-child(3))){grid-template-columns:repeat(2,minmax(0,1fr))}
.extra:has(>:nth-child(4)) .rcg{width:13px;height:13px}
'''
import re
assert not re.search(r'\.(rcg|crg)\b',t[:t.index('</style>')])
i=t.index('</style>');t=t[:i]+css+t[i:]
open(I,'w').write(t)
