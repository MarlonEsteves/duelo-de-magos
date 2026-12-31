p='historia.js';t=open(p).read()
i=t.index("const CONTO=");j=t.index("\n",i)
t=t[:i]+'''// abertura: cada cena tem a pintura, o texto (uma frase por vez) e o que se move nela
const suave=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)},CONTO=[
 {img:'hist0',po:[[1,.85,.5],[1,-1]],cam:t=>[.5,.42,1.16-.1*suave(t/14)],t:['Há muito tempo, dois dragões lutaram por este mundo: o <b>Celestial</b> e o <b>Abissal</b>.','Nenhum mago conseguia detê-los sozinho. Então os magos lutaram juntos, e venceram.']},
 {img:'hist1',po:[[1,1,.8],[2,-.4]],cam:t=>[.5,.46-.02*suave(t/12),1.1-.08*suave(t/12)],sp:[{img:'drv',tipo:1,eixo:[.5,.55],em:t=>{const k=((t+1.2)%13)/9;return[-.45+k*1.9,.2-.07*Math.sin(k*3.1)+.012*Math.sin(t*2.7),.25+.13*k,1]}}],t:['Mas dragões voltam.','Por isso cada reino tem um <b>mestre</b>, o mago mais forte dali. Um dia, alguém terá que ocupar o lugar deles.']},
 {img:'hist3',po:[[1,.55,.2],[1,-2.5]],cam:t=>[.5,.5,1.02+.1*suave(t/10)],t:['Ontem, uma fera atacou a sua vila.','Você levantou a mão para se defender, e dela saiu <b>fogo</b>. Ninguém nunca tinha te ensinado magia.']},
 {img:'hist2',po:[[1,1,.75],[1,-.5]],luz:t=>suave((t-9)/4)*.9,cam:t=>{const k=suave(t/13);return[.62-.1*k,.62-.1*k,1.3-.24*k]},sp:[{img:'anda',tipo:2,eixo:[.5,.86],em:t=>{const k=Math.min(1,Math.max(0,(t-.6)/12)),h=.205*Math.pow(.33,k),y=.955-.4*(1-Math.pow(.36,k))/.64;return[.795-.262*(.955-y)/.4,y+Math.abs(Math.sin(t*3.4))*-.006*(h/.2),h*1.38,1-suave((k-.94)/.06)]}}],t:['A fera fugiu, mas o fogo quase levou a vila junto. Um dom sem controle é um perigo para todos.','Ao amanhecer, você partiu para a <b>Escola de Magia</b>.']},
 {img:'fundo3',sala:1,po:[[1,.9,.6],[.6,-.5]],cam:t=>[.5,.42,1.12-.08*suave(t/12)],t:[`Os professores <b>${PROF[0]}</b> e <b>${PROF[1]}</b> já esperavam por você.`,'“Muitos nascem com o dom. Poucos aprendem a usá-lo. Passe na prova final, e o mundo dos magos se abre para você.”']}];
/*VIVA*/'''+t[j:]
i=t.index("// abertura: três pinturas");j=t.index("\n",t.index("function conto(",i))
t=t[:i]+'''function conto(n=0){sai();for(const c of CONTO)new Image().src=`arte/${c.img}.webp`;if(n>=CONTO.length)return escolheMago();const c=CONTO[n],u=!!c.sala;app.innerHTML=`<div class="conto"><div class="tela${u?' sala':''}"><img src="arte/${c.img}.webp" alt=""><canvas aria-hidden="true"></canvas>${u?`<span><img src="arte/${fig2('mestre',0)}.webp" alt=""><img src="arte/${fig2('mestre',1)}.webp" alt=""></span>`:''}</div>${u?'':'<button class="pula" data-conto="99">Pular</button>'}<div class="dito"><p>${c.t.map((x,i)=>`<span style="animation-delay:${.5+i*2.2}s">${x}</span>`).join(' ')}</p><button class="go" data-conto="${n+1}">${u?'Entrar na escola':'Continuar'}</button></div></div>`;const cv=app.querySelector('canvas');viva(cv,c).then(ok=>ok&&cv.classList.add('on'));app.querySelector('.go').focus()}'''+t[j:]
t=t.replace("function sai(){","function sai(){paraViva();",1)
# música: toca nos menus, na história e no mapa; na aula e na luta fica só o cenário
def r(a,b):
    global t;assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
r("async function abreArena(o){sai();","async function abreArena(o){sai();musica(false);")
for f in("function mapa(sel){sai();","function capa(){sai();","function conto(n=0){sai();"):r(f,f+"musica(true);")
open(p,'w').write(t)
