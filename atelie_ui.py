# personagem editável e ateliê (brasão, estandarte e manto) dentro do jogo
import json
F='/home/user/duelo/index.html';C='/home/user/duelo/cena.js';t=open(F).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(a[:90],t.count(a));t=t.replace(a,b)
css='''.atel{position:absolute;inset:0;display:flex;flex-direction:column;gap:8px;align-items:center;padding:10px 14px 12px;box-sizing:border-box;overflow:hidden;color:var(--txt);background:radial-gradient(ellipse at 50% 0,#1a5a60,#06181e 70%)}.atel h2{margin:4px 0 0;font:700 32px/1 Teko,sans-serif;text-align:center}.atel h3{margin:10px 0 5px;font:700 20px/1 Teko,sans-serif;color:#ffe9a8;text-align:left}.atel button{touch-action:manipulation;cursor:pointer}
.atv{position:absolute;left:10px;top:8px;width:44px;height:44px;border-radius:50%;border:2px solid #c99442;background:#06181ee0;color:#ffe9b0;display:grid;place-items:center;padding:0}.atv svg{width:24px;height:24px}
.ata,.atp{display:flex;gap:6px;width:100%;max-width:440px}.ata button,.atp button{flex:1;min-width:0;min-height:44px;border-radius:12px;border:2px solid #ffffff26;background:#06222a;color:var(--txt);font:700 19px/1 Teko,sans-serif;padding:4px 2px 0}.ata button{flex:1 1 auto;padding-inline:8px}.ata [aria-selected=true],.atp [aria-selected=true]{border-color:#ffd663;color:#ffd663}.atp{margin:9px 0}
.atp0{position:relative;flex:1 1 44%;min-height:170px;width:100%;max-width:440px;border-radius:16px;background:radial-gradient(ellipse 60% 50% at 50% 58%,#3d8f92,#123f47 75%);overflow:hidden}.atp0 canvas{position:absolute;inset:8px;width:calc(100% - 16px);height:calc(100% - 16px);object-fit:contain;opacity:0;filter:drop-shadow(0 6px 6px #0008)}.atp0 canvas.ok{opacity:1}.atg{position:absolute;right:8px;top:8px;width:46px;height:46px;border-radius:50%;border:1.5px solid #c99442;background:#06181ed9;color:#ffe9b0;padding:0;display:grid;place-items:center;z-index:3}.atg svg{width:28px;height:28px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.vsq>.atg{right:18px;top:auto;bottom:14px}.vsq,.atp0,.corpo>.fig{user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}.corpo>.fig{-webkit-user-drag:none}.atel[data-aba=eu] .atp0,.atel[data-aba=manto] .atp0,.vsq,.corpo>.fig[data-eu]{touch-action:pan-y}
.ateop{flex:0 1 auto;max-height:50%;width:100%;max-width:440px;overflow-y:auto;overflow-x:hidden;padding:0 2px 12px;box-sizing:border-box;-webkit-mask:linear-gradient(#000 calc(100% - 16px),#0000);mask:linear-gradient(#000 calc(100% - 16px),#0000);scrollbar-width:thin;scrollbar-color:#c99442 #0000}@media(max-height:700px){.nov .atb p{display:none}.atel .atp{margin:6px 0}}.atp0 .atr{position:absolute;left:8px;top:8px;z-index:2;flex-direction:column;gap:6px}.atp0 .atr button{min-width:76px;background:#06222ad9;padding-inline:8px}.atel .nome{max-width:none;margin-top:8px;grid-template-columns:auto 1fr;align-items:center;gap:10px}.nov .ateop,[data-aba=eu] .ateop{flex-shrink:0;max-height:none}[data-aba=eu] .atp0{min-height:110px}
.atc{display:flex;flex-wrap:wrap;gap:3px}.atc button{width:44px;height:44px;border:0;background:none;padding:5px;border-radius:50%}.atc button::before{content:'';display:block;width:100%;height:100%;border-radius:50%;background:var(--k);box-shadow:inset 0 0 0 1.5px #fff5,inset 0 7px 9px #fff3}.atc [aria-checked=true]{box-shadow:inset 0 0 0 3px #ffd663}.ateop>.atc{justify-content:center}.atl{display:grid;grid-template-columns:62px 1fr;align-items:center;margin-top:5px}.atl>b{font:700 19px/1 Teko,sans-serif;color:#ffe9a8;text-align:left}.atl .atc{gap:0}.atl .atc button{width:min(44px,12.5%);min-width:32px;padding:4px}.atl .atc button::before{height:auto;aspect-ratio:1}
.ato{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:6px}.ato button{min-height:54px;padding:4px;border-radius:12px;border:2px solid #ffffff22;background:#06222a;display:grid;place-items:center;overflow:hidden}.ato [aria-checked=true]{border-color:#ffd663;background:#0d4a3c}.ato canvas{display:block;max-width:100%;height:42px;object-fit:contain}.ato [data-at^="v.des"] canvas{height:78px}.ato [data-at^="v.tr"] canvas{height:70px}@media(max-height:700px){.ato [data-at^="v.tr"] canvas{height:52px}}.ato [data-at^="e.forma"] canvas,.ato [data-at^="e.est"] canvas{height:62px}.ato [data-at$="cost:lisa"] canvas,.ato [data-at*=".cost"] canvas{height:38px;border-radius:7px;width:100%;object-fit:cover}
.ato small,.roupas small{display:block;font:600 12.5px/1.1 Barlow,sans-serif}.ato .pg,.roupas .pg{color:#ffd663;font-weight:700}.ato .pg::before,.roupas .pg::before{content:'';display:inline-block;width:10px;height:10px;margin-right:3px;border-radius:50%;background:#f5b63c;box-shadow:inset 0 0 0 2px #b9781d;vertical-align:-1px}.ato button:has(.pg):not([aria-checked=true]) canvas,.roupas button:has(.pg) img{filter:brightness(.55)}
.atb{width:100%;max-width:440px;text-align:center}.atb p{margin:0 0 6px;font-size:15px;line-height:1.25}.atb .go{width:100%;margin:0}
@media(orientation:landscape) and (max-height:540px){.atel{display:grid;grid-template:auto auto minmax(0,1fr) auto/minmax(0,42%) minmax(0,1fr);gap:6px 12px;justify-items:stretch;align-items:stretch;padding:6px 12px 8px}.atel h2{grid-area:1/2;font-size:26px}.ata{grid-area:2/2;max-width:none}.atp0{grid-area:1/1/5/2;max-width:none;min-height:0}.atel:not(.nov) .atp0 .atr{top:58px}.ateop{grid-area:3/2;max-height:none;min-height:0;flex-shrink:1;max-width:none}.atb{grid-area:4/2;max-width:none}.atb p{font-size:14px}.atv{z-index:3}.atel .go{min-height:44px}}
'''
i=t.index('</style>');t=t[:i]+css+t[i:]
# quem joga aparece com a própria aparência
r("`<div class=\"nova\"><img src=\"arte/${traje()}_f.webp\"","`<div class=\"nova\"><img data-eu=\"${traje()}_f\" src=\"${eu()}\"")
r('<img class="viaj" src="arte/${traje()}_f.webp"','<img class="viaj" data-eu="${traje()}_f" src="${eu()}"')
r('<span style="background-image:url(arte/${traje()}_f.webp)">','<span data-eu="${traje()}_f" style="background-image:url(${eu()})">',2)
r('<img class="fg${tr===\'mago\'?\' vi\':\'\'}" src="arte/${tr}_f.webp"','<img class="fg${tr===\'mago\'?\' vi\':\'\'}" data-eu="${tr}_f" src="${eu(tr+\'_f\')}"')
r('<img class="fig" src="arte/${traje()}_f.webp" alt="">','<img class="fig" data-eu="${traje()}_f" src="${eu()}" alt="">')
r('<span class="${z<=NROUPA()?z===NROUPA()?\'on\':\'\':\'fe\'}"><img src="arte/${traje(z)}_f.webp" alt=""><small>${nomeR(z)}</small></span>','<button class="${z===meuTr()?\'on\':\'\'}" aria-pressed="${z===meuTr()}" data-at="traje:${z}"><img data-eu="${traje(z)}_f" src="${eu(traje(z)+\'_f\')}" alt=""><small${temTr(z)?\'\':\' class="pg"\'}>${temTr(z)?VISN[z]:VISP[z].toLocaleString(\'pt-BR\')}</small></button>')
r('</div><p class="tot"><b>${n}</b> de ${FASES.length-LIC} fases<br><b>${ms}</b> de ${REINO.length} insígnias<br>Level <b>${pegaJ().nj}</b></p>','</div><p class="tot"><b>${nomeR(NROUPA())}</b><br><b>${n}</b> de ${FASES.length-LIC} fases<br><b>${ms}</b> de ${REINO.length} insígnias<br>Level <b>${pegaJ().nj}</b></p>')
r('traje=(n=NROUPA(),q=raca)','traje=(n=meuTr(),q=raca)');r('<p>Manto novo: <b>${nomeR(NROUPA())}</b></p>','<p>Novo título: <b>${nomeR(NROUPA())}</b></p>')
r('${LADO[1].map(tileQ).join(\'\')}</div></div>`','${LADO[1].map(tileQ).join(\'\')}</div>${GIRA}</div>`')
t=t.replace('.roupas span{','.roupas span,.roupas button{color:inherit;font:inherit;cursor:pointer;')
r("<span class=\"rt\" style=\"background-image:url(arte/${traje(NROUPA(x.f),x.maga?'maga':'mago')}_f.webp)\"></span>","<span class=\"rt\" ${x.id===CONTA?.id?`data-eu=\"${traje()}_f\" style=\"background-image:url(${eu()})\"`:`style=\"background-image:url(arte/${traje(NROUPA(x.f),x.maga?'maga':'mago')}_f.webp)\"`}></span>",2)
# criação e página do jogador
r("function escolheMago(){if(RACAS.length<2||!window.WebGL2RenderingContext)return mapa();","function escolheMago(){if(RACAS.length<2||!window.WebGL2RenderingContext)return mapa();if(window.Ate)return atelieJ(1);")
i=t.index('<button class="leve" data-a="rank">Ver o ranking</button>');t=t[:i]+'<button class="leve" data-at="abre:1">Ateliê</button>'+t[i:]
r("if(b.dataset.r){raca=","if(b.dataset.at){b.dataset.at==='abre:1'?(toca('toque'),atelieJ()):atT(b.dataset.at);return}if(b.dataset.r){raca=")
# guarda junto com o progresso
r("...(H.v?{v:H.v}:{})}),guardaH","...(H.v?{v:H.v}:{}),...(H.vis?{vis:H.vis}:{}),...(H.vs?{vs:H.vs}:{})}),guardaH")
r("H.de=o.de;if(o.j)H.j=M.jornada(o.j)}}catch(e){}","H.de=o.de;H.vis=visOk(o.vis);H.vs=Array.isArray(o.vs)?[0,1,2,3].filter(z=>!z||o.vs.includes(z)):null;if(o.j)H.j=M.jornada(o.j)}}catch(e){}")
r("const nc=limpaNome(c?.nome);if(nc)H.nome=nc;","const nc=limpaNome(c?.nome);if(nc)H.nome=nc;if(c){H.vs=[...new Set([...(H.vs||[0]),...vsDe(c)])].sort();if(c.vis)H.vis=visOk(c.vis)}")
i=t.index("// progresso: f = quantas fases seguidas");t=t[:i]+open('atelie_tela.js').read()+t[i:]
# na luta
r("classe:m.bst?'#b9ee2a'","vest:q==='eu'&&doEu()?1:0,classe:m.bst?'#b9ee2a'")
r('VERP=56','VERP=57')
open(F,'w').write(t)
t=open(C).read()
r("uniform vec3 Al2;","uniform vec3 Al2;uniform float Vst;") if 0 else None
r("uniform vec2 R;uniform float T,L,Es;","uniform vec2 R;uniform float T,L,Es,Vst;")
r("al=mix(al,f.rgb,m.r);br=f.a*m.r;","float vs=Jo==0?Vst:0.;al=mix(al,f.rgb,m.r*(1.-vs));al*=1.-.2*vs;br=f.a*m.r*(1.-vs);")
r("float nl=e<0?0.:floor(fract(E.x)*5.);if(nl>.5){","float nl=e<0||vs>.5?0.:floor(fract(E.x)*5.);if(nl>.5){")
r("gl.uniform1f(u('L'),est.luta);","gl.uniform1f(u('L'),est.luta);gl.uniform1f(u('Vst'),est.eu.vest||0);")
a="const carrega=n=>pronto[n]||(pronto[n]=new Promise((r,j)=>{let v=0;const g0=gl,pega=()=>{const i=new Image();"
r(a,"const carrega=n=>pronto[n]||(pronto[n]=new Promise((r,j)=>{let v=0;const g0=gl,pega=async()=>{let pe=null;try{pe=await window.euTex?.(n)}catch(e){}if(gl!==g0)return j();const i=new Image();")
r("i.src='arte/'+n.replace","i.src=pe||'arte/'+n.replace")
r("return{get ok(){return ok},","return{esquece(n){delete pronto[n];if(tex[n]){if(gl)gl.deleteTexture(tex[n].t);delete tex[n]}},get ok(){return ok},")
t+='\n'+open('atelie_dados.js').read()+open('atelie.js').read()
open(C,'w').write(t);print('ateliê certo')
