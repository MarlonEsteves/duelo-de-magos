# arena sempre do mesmo tamanho: uma altura para as etapas de preparar e outra para os golpes
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:170]);t=t.replace(a,b)
r("function cenaGL(){const a=app.querySelector('.arena');if(!a)return;","""// a arena tem sempre a mesma altura: uma para as etapas de preparar, outra para os golpes. Só cede quando uma tela não cabe
let altV=0;const alturaA=()=>{const g=app.querySelector('.jogo'),m=g?.querySelector('.mesa');if(!m)return;const H=g.clientHeight,W=g.clientWidth;if(E?.tut||W>H||PROVA?.()){if(g.style.gridTemplateRows)g.style.gridTemplateRows='';return}
 const lu=g.classList.contains('luta'),a=Math.round(H*(lu?H>720?.6:.565:.385)),poe=v=>{const s=`${v}px minmax(0,1fr) auto`;if(g.style.gridTemplateRows!==s)g.style.gridTemplateRows=s};poe(a);const f=m.scrollHeight-m.clientHeight;if(f>1)poe(Math.max(150,a-f));
 if(!m.obs){m.obs=new MutationObserver(()=>{if(!altV)altV=requestAnimationFrame(()=>{altV=0;const v=g.style.gridTemplateRows;alturaA();if(v!==g.style.gridTemplateRows)cenaGL()})});m.obs.observe(m.parentElement.lastElementChild,{childList:true,subtree:true,characterData:true});m.obs.observe(m,{childList:true,subtree:true});m.obs.observe(g,{attributes:true,attributeFilter:['class']})}};
function cenaGL(){const a=app.querySelector('.arena');if(!a)return;alturaA();""")
r("PROVA?.()","g.classList.contains('prova')")
r("</style>",""".jogo.luta>.mesa{height:auto!important;min-height:0}.jogo>.mesa{align-content:center;display:grid;grid-template-columns:minmax(0,1fr);overflow:hidden}
@media(orientation:portrait) and (max-height:840px){.jogo:not(.prova):has(.cena) .cena{zoom:.86}.jogo .magias:has(+.extra){gap:6px;margin-top:5px}.jogo .magias:has(+.extra) .mag{min-height:54px;padding-block:3px 1px}.jogo .extra{margin-top:6px}}
@media(orientation:portrait) and (max-height:740px){.jogo>.mesa{padding:6px 12px 4px}.jogo .passos{margin-bottom:5px}.jogo .passos li{padding:4px 0 1px}.jogo:has(.cena) .cena{zoom:.76!important}.jogo:has(.cena) .linha{height:26px}.jogo:has(.cena) .col{gap:2px;padding:0}.jogo .magias:has(+.extra){gap:5px;margin-top:3px}.jogo .magias:has(+.extra) .mag{min-height:45px;padding-block:1px 0}.jogo .magias:has(+.extra) .mag .ico{width:32px;height:32px}.jogo .extra{margin-top:5px}.jogo .extra button{min-height:40px}.jogo>.pe{padding:5px 12px calc(7px + env(safe-area-inset-bottom,0px));gap:5px}.jogo>.pe>div{min-height:38px;font-size:14px;line-height:1.15}.jogo>.pe>div b{font-size:21px}.jogo>.pe .go{min-height:48px}}
</style>""")
# tamanho das pessoas: a conta é pela altura dos olhos, então chapéu, chifre ou coroa não encolhem ninguém. Vila um pouco menor, reino o maior
r("esc:q==='al'?1:.86+.028*(m.level-1),classe:","esc:q==='al'?1:q==='eu'?.97:(f.olho?.905/f.olho:1)*({vila:.95,cidade:.975}[E.fs!=null&&FASES[E.fs]?.t]||1),classe:")
# tamanho das criaturas: cada nível tem o seu, contado pelo corpo que aparece
r("esc:[.85,1,1.15][i],id:'mon'","esc:[.88,1,1.13][i]*(f.tam||1),id:'mon'")
open(F,'w').write(t)
