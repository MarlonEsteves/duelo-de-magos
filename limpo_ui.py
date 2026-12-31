# tela de batalha limpa: um botão só no topo e, na hora dos golpes, a cena livre e maior
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r('<button class="aub" data-au="bt" hidden></button>','')
r("""const pintaAu=()=>{const b=app.querySelector('.aub');if(!b)return;b.hidden=!auPode();b.classList.toggle('on',AU);b.textContent=AU?'Auto ligado':'Auto';b.setAttribute('aria-label',AU?'Desligar o automático':'Abrir o automático')};""","const pintaAu=()=>{const b=app.querySelector('.rdb');if(b){b.dataset.n='x';pintaRod()}};")
r("if(b.dataset.au==='bt'){if(AU)auLiga(false);else auPainel()}else auPainel(+b.dataset.au)","auPainel(+b.dataset.au)")
i=t.index("const pintaRod=()=>");j=t.index("function perguntaSai()")
t=t[:i]+"""const SETAB='<svg viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 2l4 4 4-4"/></svg>',
pintaRod=()=>{const b=app.querySelector('.rdb');if(!b)return;const au=AU&&auPode(),n=E.tut?0:E.rod||0,k=n+(au?'a':'');if(b.dataset.n===k)return;b.dataset.n=k;b.classList.toggle('on',au);b.innerHTML=`<small>${au?'Auto':n?'Rodada':'Menu'}</small><b>${n||''}${SETAB}</b>`;b.setAttribute('aria-label',`${n?`Rodada ${n}. `:''}${au?'Automático ligado. ':''}Abrir o menu`)};
// nos golpes a tela fica só com a cena, a vida e os dados. Nas aulas nada some, porque o professor explica tudo
const naLuta=()=>{const j=app.querySelector('.jogo');if(j)j.classList.toggle('luta',!!E&&E.fase==='revela'&&!E.tut)};
function menuP(){if(document.querySelector('.fim'))return;document.querySelector('#sai')?.remove();pintaRod();const d=document.createElement('div');d.id='sai';const au=auPode();d.innerHTML=`<div role="dialog" aria-label="Menu" class="mnp"><h2>${E.tut||!E.rod?'Menu':'Rodada '+E.rod}</h2>${au?`<button class="go2" data-sai="auto">${AU?'Desligar automático':'Automático'}</button>`:''}<button class="go2" data-sai="som">Som</button><button class="go2" data-sai="sair">Sair da partida</button><button class="go2" data-sai="nao">Voltar à luta</button></div>`;app.append(d);d.querySelector('[data-sai=nao]').focus()}
"""+t[j:]
r("if(q==='abre')return perguntaSai();document.querySelector('#sai')?.remove();","if(q==='abre')return menuP();if(q==='sair')return perguntaSai();document.querySelector('#sai')?.remove();if(q==='som')return abreSom();if(q==='auto')return AU?auLiga(false):auPainel();")
r("const msg=t=>{$('msg').innerHTML=t};","const msg=t=>{naLuta();$('msg').innerHTML=t};")
r("function colunas(){","function colunas(){naLuta();")
r("function vidas(){","function vidas(){naLuta();")
r("function botao(){","function botao(){naLuta();")
r("@media(max-height:660px) and (orientation:portrait){.jogo:has(.prd,.lin2>div) .rdb{display:none}}","")
r("app.addEventListener('contextmenu',","// durante os golpes o texto é curto; tocar nele mostra ou esconde a conta\napp.addEventListener('click',ev=>{if(ev.target.closest('.jogo.luta #msg'))app.querySelector('.jogo').classList.toggle('conta')});\napp.addEventListener('contextmenu',")
css='''.arena>.som{display:none}.prova .arena>.som{display:grid}.rdb{top:2px;width:56px;min-height:40px;display:grid;justify-items:center;align-content:center;gap:0;border-radius:10px}.rdb small{font:700 14px/1 Teko,sans-serif;color:#d9ebe5;text-shadow:0 1px 2px #000,0 0 4px #000}.rdb b{background:none;height:auto;padding:0;border-radius:0;font:700 24px/.85 Teko,sans-serif;display:flex;align-items:center;gap:3px;text-shadow:0 1px 2px #000,0 0 4px #000}.rdb svg{width:11px;height:8px;margin-top:-4px;filter:drop-shadow(0 1px 1px #000)}.rdb.on small,.rdb.on b{color:#ffd663}
#sai .mnp{display:grid;gap:10px}#sai .mnp h2{margin:0 0 2px}#sai .mnp .go2{width:100%}
.lin,.bagb,.pote{transition:opacity .25s}.jogo.luta .arena .lin,.jogo.luta .bagb,.jogo.luta .pote{opacity:0;pointer-events:none}.jogo.luta .conf,.jogo.luta .pe .go:disabled{display:none}.jogo.luta .passos:not(:has(.plc)):not(:has([style])){display:none}
.jogo.luta~.num.p{font-size:26px;-webkit-text-stroke-width:3px}.jogo.luta .cena{zoom:.86}.jogo.luta .col{gap:3px}
.jogo.luta #msg{cursor:pointer}.jogo.luta:not(.conta):has(.go:disabled) #msg:has(>b){font-size:0;line-height:0}.jogo.luta:not(.conta) #msg>b{font-size:22px;line-height:1}
@media (orientation:portrait){.jogo.luta .mesa{height:226px;box-sizing:border-box;overflow:hidden}.jogo.luta:has(.plc) .mesa{height:256px}.jogo.luta .pe{min-height:62px;align-content:center}}
@media (orientation:landscape) and (max-height:540px){.jogo.luta{grid-template-columns:minmax(0,1fr) minmax(264px,34%)!important}.jogo.luta .pe:has(.go:disabled){grid-template-columns:1fr}.jogo.luta .pe #msg{text-align:center}.jogo.luta .selo{font-size:15px;padding-inline:5px}.jogo.luta .selo svg{width:14px;height:14px}.jogo.luta .tres{gap:5px}.jogo.luta .res strong{font-size:16px;padding-inline:5px}.jogo.luta .pe:has(.go:not(:disabled)) #msg>b{font-size:18px}}
.vida .ouro{background:none;padding-inline:3px;text-shadow:0 1px 2px #000,0 0 5px #000,0 0 2px #000}.jogo:not(.luta) .pote{bottom:28px}'''
i=t.rindex('</style>');t=t[:i]+css+t[i:]
r("VERP=24","VERP=25");open(F,'w').write(t)
