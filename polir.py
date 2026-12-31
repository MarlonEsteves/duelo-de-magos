# acabamento da luta: abas paradas no mesmo lugar, placa do monstro só com nome e vida, prêmio no texto
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
r("${Math.max(0,mo.vida)} de vida`}${mo.vida>0&&!mo.dr&&!mo.rei?` · ${agora(mo)}`:''}</b>","${Math.max(0,mo.vida)} de vida`}</b>")
r("${m1.rei?'':m1.muda?'Você só vê o primeiro. ':'Depois o prêmio maior diminui. '}","${m1.rei?'':m1.muda?'Você só vê o primeiro. ':`Agora vale ${agora(m1)}, e depois diminui. `}")
# as abas Mercado, Montar e Lutar ficam sempre na mesma altura
n=t.count("'devolve '+pcR()");assert n>=1;t=t.replace("'devolve '+pcR()","'devolve '.replace('devolve',pcR()==='metade'?'volta':'devolve')+pcR()") # volta metade cabe na carta
r("</style>",""".jogo:not(.luta):not(.prova)>.mesa{align-content:stretch;grid-template-rows:auto minmax(0,1fr)}.jogo:not(.luta):not(.prova)>.mesa>.tres{align-content:start}
</style>""")
# a altura da cena se refaz sempre que o rodapé, as abas ou o miolo mudarem de tamanho, seja qual for o motivo
r("m.obs.observe(g,{attributes:true,attributeFilter:['class']})","m.obs.observe(g,{attributes:true,attributeFilter:['class']});m.obs.observe(m,{attributes:true,subtree:true,attributeFilter:['class','hidden']});if(window.ResizeObserver){const o=new ResizeObserver(()=>{if(m.isConnected&&!altV)altV=requestAnimationFrame(()=>{altV=0;const v=g.style.gridTemplateRows;alturaA();if(v!==g.style.gridTemplateRows)cenaGL()})});o.observe(m.parentElement.lastElementChild);const p=m.querySelector('#passos');if(p)o.observe(p)}")
r("</style>",""".jogo.luta>.mesa,.jogo.prova>.mesa{align-content:safe center}.jogo>.mesa{overflow:hidden auto!important;scrollbar-width:none}.passos li{white-space:nowrap}
@media(max-width:374px){/* tres3 em tela estreita */.tres3 i{font-size:14px!important}.tres3 b{font-size:17px!important;margin-left:3px}.passos li{letter-spacing:-.02em}.passos li[data-t]{font-size:15px}}
</style>""")
open(F,'w').write(t)
F='/home/user/duelo/index.html';t=open(F).read();r('VERP=48','VERP=49');open(F,'w').write(t)
# VIT duplicada: a prateleira não repete uma carta que já saiu na oferta da rodada
F='/home/user/duelo/regras.js';t=open(F).read()
r("while(j>0&&(o.some(x=>this.tipo(x)===this.tipo(k[j]))||cheio(k[j])))j--","while(j>0&&(o.some(x=>this.tipo(x)===this.tipo(k[j]))||this.tipo(k[j])===this.VIT||cheio(k[j])))j--")
open(F,'w').write(t)
