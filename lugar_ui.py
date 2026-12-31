F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:100]);t=t.replace(a,b)
# cada luta da história tem um cajado que rende mais
r("const LIC=FASES.filter(","""const DUEL=FASES.filter(f=>f.t==='aluno'||f.t==='mestre'),lugarF=f=>DUEL.indexOf(f),
 // na ordem das lutas: o que muda ali e qual cajado aproveita
 JEITO=[['Aqui o dado 6 sai mais.','critico'],['O manto dele segura todos os elementos.','perfurante'],['Ele anda com muito ouro, e o Mercenário rouba bem mais.','mercenario'],['Ele estudou você: bate mais forte quando você usa o seu elemento principal.','oculto'],['Aqui o veneno é muito mais forte.','veneno'],['O calor tira vida dos dois em toda rodada, e a Fúria cresce em dobro.','furia'],['O frio enfraquece as poções, e o Vampiro suga muito mais.','vampiro'],['Ela tem sangue de fera: o Caçador bate bem mais forte nela.','cacador'],['Ninguém ganha ouro no começo da rodada, e o Mercenário rouba mais.','mercenario'],['Um escudo corta metade de todo golpe dele, mas não segura o veneno.','veneno']],
 fortF=f=>f?.t==='caca'?'cacador':JEITO[lugarF(f)]?.[1],chipF=f=>{const k=fortF(f);return k?`<div class="fte" style="--c:${ARMA[k][2]}">${icoA('caj'+k,'zc')}<span>Cajado forte aqui<b>${ARMA[k][0]}</b></span></div>`:''};
const LIC=FASES.filter(""")
r("`Duelo curto.`:`O mestre ${REINO[f.k].do}. Vença e ganhe a insígnia do reino.`","`Duelo curto. ${JEITO[lugarF(f)][0]}`:`${JEITO[lugarF(f)][0]} Vença e ganhe a insígnia do reino.`")
r("${ab?textoF(f):","${ab?textoF(f)+'</p>'+chipF(f)+'<p hidden>':")
r("if(f.n===1)E.ele.ia=M.IAD;pinta();vidas();rodada()}","if(f.n===1)E.ele.ia=M.IAD;M.poeLugar(lugarF(f),E.eu,E.ele);M.poeFase(pJ(f),fortF(f));pinta();vidas();rodada()}")
# duelo livre (regra do PVP): a mesma sorte para os dois. História: cada um com a sua
r("async function abreArena(o){","async function abreArena(o){M.lugar={};M.igual=o.fs==null;")
r("const esp=[m1,m2].map((mo,i)=>mo.vida<=0?M.espolio(E[i?'ele':'eu']):null);","const srt=[Math.random(),Math.random()],esp=[m1,m2].map((mo,i)=>{let j=0;return mo.vida<=0?M.espolio(E[i?'ele':'eu'],0,M.igual?()=>srt[j++]:Math.random):null});")
r("E.dados=E.tut?[...E.tut.d]:Array.from({length:n},()=>1+Math.floor(Math.random()*6))","E.dados=E.tut?[...E.tut.d]:Array.from({length:n},()=>M.rolaD())")
# montar: marca o cajado bom da fase
r("return`","return`",t.count("return`"))
r("<span>${ARMA[x][0]}<small>${m.arma===x?","<span>${ARMA[x][0]}${E.fs!=null&&fortF(FASES[E.fs])===x?'<em class=\"fta\">forte aqui</em>':''}<small>${m.arma===x?")
# contas com o jeito do rival
r("""${q?` +${q} porque o manto é de ${M.NOME[(e+1)%4]}`:''}`}""","""${q?` +${q} porque o manto é de ${M.NOME[(e+1)%4]}`:''}${O.casca&&X.arma!=='perfurante'?` −${O.casca} do manto dele`:''}`}""")
r("['v','#8fdc3f','O veneno faz efeito',0]])","['v','#8fdc3f','O veneno faz efeito',0],['cl','#ff9a4d','O calor da montanha',1]])")
r("}</b>${eu?'Seu golpe':'Golpe dele'}: ","}</b>${r.lido?`Ele estudou você: +${r.lido}. `:''}${eu?'Seu golpe':'Golpe dele'}: ")
r("ninguém vence</b>O golpe","ninguém vence</b>${r.lido?`Ele estudou você: +${r.lido}. `:''}O golpe")
# dragão: pedaços sempre, inteiro na sorte
r("primo:'Primordial',cura:n>1?`${n} Vigor`","primo:r.some(z=>z.pprimo)?'1 pedaço de Primordial':'Primordial',cura:n>1?`${n} Vigor`")
r("go('Pegar o cajado',true);await escolhe(false);await cajDragao(z.caj,d)","go(z.caj?'Pegar o cajado':'Pegar os pedaços',true);await escolhe(false);await cajDragao(z.caj,d)")
r("Cajado do dragão: nível ${n}</li>`;","${n?`Cajado raro do dragão: nível ${n}`:`Pedaços do dragão: ${M.DPED}`}</li>`;const nn=x=>Math.min(M.PECAS,M.jun(m,x)+M.DPED);")
r("<small>${poder(x,n)}</small>","<small>${n?poder(x,n):`fica com ${nn(x)} de ${M.PECAS}`}</small>")
r("msg(k?`<b>${ARMA[k][0]} nível ${n}</b>${cap(poder(k,n))}. +${M.BCAJ[n]} em todo golpe.`:","msg(!n?k?`<b>${M.DPED} pedaços de ${ARMA[k][0]}</b>${cap(poder(k,m.arma===k?Math.min(M.NLMAX,m.nl+1):1))}.`:`<b>De qual cajado você quer ${M.DPED} pedaços?</b>${M.igual?`O outro mago também ganha ${M.DPED}.`:'Um cajado inteiro é raro.'}`:k?`<b>${ARMA[k][0]} nível ${n}</b>${cap(poder(k,n))}. +${M.BCAJ[n]} em todo golpe.`:")
r(" M.ganhaCaj(m,k,n);$('cols')"," if(!n){m.ped[k]=(m.ped[k]||0)+M.DPED;$('cols').innerHTML='';pinta();vidas();const[x,y]=ponto('eu');toca('ganhou');onda(x,y,ARMA[k][2],120);faisca(x,y,ARMA[k][2],40,10);numero(Math.max(110,x),y-20,`+${M.DPED} de ${ARMA[k][0]}`,ARMA[k][2],1);await T(900);return}M.ganhaCaj(m,k,n);$('cols')")
r("O outro mago ficou com ${ARMA[E.ele.arma][0]} nível ${E.ele.nl}.","${E.ele.arma?`O outro mago está com ${ARMA[E.ele.arma][0]} nível ${E.ele.nl}.`:''}")
r("</style>",""".fte{display:grid;grid-template-columns:34px 1fr;gap:9px;align-items:center;margin-top:7px;padding:5px 9px;border-radius:10px;background:color-mix(in srgb,var(--c) 15%,transparent);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--c) 45%,transparent)}.fte img{width:34px;height:34px;object-fit:cover;object-position:50% 4%}.fte span{font-size:13px;line-height:1.1;color:#cfe0db}.ficha .fte b{font:700 20px/1 Teko,sans-serif;color:var(--c)}.fta{display:inline-block;font:600 11.5px/1 Barlow,sans-serif;background:#ffd663;color:#142a24;border-radius:5px;padding:2px 5px;margin-left:5px;vertical-align:3px;white-space:nowrap}
</style>""")
# perfil e ranking
r("<p>Você começa com o capuz de aprendiz. A roupa de mago se conquista.</p><button class=\"go\" data-a=\"mapa\">Continuar</button></div>`}","<label class=\"nome\"><span>Nome de mago</span><input id=\"nome\" maxlength=\"${NOMEMAX}\" autocomplete=\"off\" autocapitalize=\"words\" enterkeyhint=\"done\" placeholder=\"Escreva seu nome\"></label><p>Você começa com o capuz de aprendiz. A roupa de mago se conquista.</p><button class=\"go\" data-a=\"mapa\">Continuar</button></div>`;ligaNome()}")
r(".insig{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));",".insig{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));")
r("</style>",'''.insig>div{grid-column:span 2}.insig>div:nth-child(4){grid-column:2/span 2}.nome{display:grid;gap:4px;width:100%;max-width:300px;text-align:left}.nome span{font-size:14.5px;color:#b9d2cc}.nome input{min-height:46px;border-radius:12px;border:2px solid #ffffff38;background:#06222a;color:var(--txt);font:700 24px/1 Teko,sans-serif;padding:5px 12px 0;width:100%;box-sizing:border-box;user-select:text;-webkit-user-select:text}.nome input:focus{border-color:#ffd663;outline:0}.abas{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;width:100%;max-width:440px}.abas button{min-height:44px;border-radius:12px;border:2px solid #ffffff26;background:#06222a;color:var(--txt);font:700 21px/1 Teko,sans-serif;padding:4px 4px 0;cursor:pointer}.abas [aria-selected=true]{border-color:#ffd663;color:#ffd663}.lista{list-style:none;margin:0;padding:0;display:grid;gap:7px;width:100%;max-width:440px;text-align:left}.lista:empty,.aviso:empty{display:none}.lista li{display:grid;grid-template-columns:30px 46px minmax(0,1fr) auto;gap:10px;align-items:center;padding:7px 12px 7px 8px;border-radius:12px;background:#06222ad9;box-shadow:inset 0 0 0 1px #ffffff1c}.lista li.eu{box-shadow:inset 0 0 0 2px #ffd663}.lista i{font:700 25px/1 Teko,sans-serif;text-align:center;color:#b9d2cc;padding-top:4px}.lista li:first-child i{color:#ffd663}.rt{width:46px;height:46px;border-radius:50%;background:#123b45 50% 6%/150% no-repeat;border:2px solid #c99442;box-sizing:border-box}.lista b{display:block;font:700 23px/1 Teko,sans-serif;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.lista small{display:flex;gap:3px;font-size:14px;color:#b9d2cc}.lista small img{width:22px;height:22px}.lista em{font:700 23px/1 Teko,sans-serif;color:#ffd663;padding-top:3px}@media (orientation:landscape) and (max-height:540px){.nome{grid-area:n}.corpo:has(.fig)>.leve{grid-area:k}.corpo:has(.fig){grid-template:'f n' auto 'f r' auto 'f o' auto 'f t' auto 'f i' auto 'f k' auto/minmax(0,34%) minmax(0,1fr)!important}.fig{position:sticky;top:20px;align-self:start!important}}
</style>''')
# jornada na luta
r("<div class=\"ouro lv\">level ${m.level}${m.level<M.LEVELMAX?","<div class=\"ouro lv\">level ${nivelDe(m)}${m.jo?`<i style=\"--x:${m.jo.nj<M.NJMAX?Math.max(0,Math.min(1,(m.jo.xp-M.xpJ(m.jo.nj))/(M.xpJ(m.jo.nj+1)-M.xpJ(m.jo.nj)))):1}\"></i>`:m.level<M.LEVELMAX?")
r("Você subiu para o level ${E.eu.level}: ${E.eu.cam?forca2(E.eu):`+${up[0]*M.VIDAL} de vida, +${up[0]*M.LVD} em cada dado`}","Você subiu para o level ${nivelDe(E.eu)}: ${E.eu.jo?`+${up[0]*M.VJL} de vida`:E.eu.cam?forca2(E.eu):`+${up[0]*M.VIDAL} de vida, +${up[0]*M.LVD} em cada dado`}")
r("e subiu para o level ${E.ele.level}","e subiu para o level ${nivelDe(E.ele)}")
r("Você subiu para o level ${A.level}. ","Você subiu para o level ${nivelDe(A)}. ")
r("Você subiu para o level ${E.eu.level}${E.eu.cam?","Você subiu para o level ${nivelDe(E.eu)}${E.eu.jo?`: +${M.VJL} de vida`:E.eu.cam?")
r("pesc:['Selo','i_selo']}","pesc:['Selo','i_selo'],arm:['Armadura','i_arm']}")
r("i?'':`${Math.min(M.PECAS,M.jun(X,z.caj))} de ${M.PECAS}`","i?'':custoCaj(X,z.caj)?`${Math.min(custoCaj(X,z.caj),M.jun(X,z.caj))} de ${custoCaj(X,z.caj)}`:''")
r("<small>${z.pronto?'pronto!':'1 de 2'}</small>","<small>${z.esc==='arm'?i?'pedaço':`${X.jo.parm} de ${M.custoA(X.jo)??X.jo.parm}`:z.pronto?'pronto!':'1 de 2'}</small>")
r("`${X.ped[k]} de ${M.PECAS}`","custoCaj(X,k)?`${X.ped[k]} de ${custoCaj(X,k)}`:`${X.ped[k]}`")
r("M.PRAT.filter(q=>q!=='esc'||!E.solo)","M.PRAT.filter(q=>(q!=='esc'||!E.solo)&&(q!=='peca'||!A.jo))")
r("E.bar=[...(E.solo?M.cartasCaca():M.baralho()),...E.bar]","E.bar=[...(n=>E.fs!=null&&!E.tut?semPeca(n):n)(E.solo?M.cartasCaca():M.baralho()),...E.bar]")
r("Cajado raro do dragão: nível ${n}","Cajado raro do dragão${m.jo?'':`: nível ${n}`}")
r("const nn=x=>Math.min(M.PECAS,M.jun(m,x)+M.DPED);","const nn=x=>Math.min(custoCaj(m,x)||99,M.jun(m,x)+M.DPED),nk=x=>m.jo?Math.min(4,(m.jo.caj[x]||0)+1):n;")
r("${n?poder(x,n):`fica com ${nn(x)} de ${M.PECAS}`}","${n?`${m.jo?`nível ${nk(x)}: `:''}${poder(x,nk(x))}`:custoCaj(m,x)?`fica com ${nn(x)} de ${custoCaj(m,x)}`:'nível máximo'}")
r("<b>${ARMA[k][0]} nível ${n}</b>${cap(poder(k,n))}. +${M.BCAJ[n]} em todo golpe.","<b>${ARMA[k][0]} nível ${nk(k)}</b>${cap(poder(k,nk(k)))}. +${M.BCAJ[nk(k)]} em todo golpe.")
r("m.arma?`Ele toma o lugar","m.jo?'Ele fica com você.':m.arma?`Ele toma o lugar")
r("await T(900);return}M.ganhaCaj(m,k,n);","await T(900);return}M.ganhaCaj(m,k,n);n=m.nl;")
r("</style>",'''.topo .bj{margin-left:auto;padding:0;overflow:visible;position:relative}.topo .bj+.eu{margin-left:8px!important}.topo .bj img{width:100%;height:100%;border-radius:50%;object-fit:cover}.topo .bj.tem::after{content:'';position:absolute;right:-1px;top:-1px;width:14px;height:14px;border-radius:50%;background:#7dffa8;border:2px solid #06181e}.bolsaj .rolo{background:radial-gradient(ellipse at 50% 0,#1a5a60,#06181e 70%)}.corpoj{max-width:520px;margin:auto;padding:16px 14px 18px}.corpoj h2{margin:0 0 10px;text-align:center;font-size:34px}.corpoj h3{margin:14px 0 7px;font:700 22px/1 Teko,sans-serif;color:#ffe9a8}.nvj{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline;justify-content:center;font-size:16px}.nvj b{font:700 25px/1 Teko,sans-serif;color:#7dffa8}.nvj .mo{color:#ffd663}.nvj i{flex:0 0 100%;height:7px;border-radius:4px;background:linear-gradient(#7dffa8,#7dffa8) 0/calc(var(--x)*100%) 100% no-repeat #ffffff24}.gj{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.tj{position:relative;display:grid;grid-template-columns:40px minmax(0,1fr);gap:9px;align-items:center;text-align:left;min-height:60px;padding:6px 8px;border-radius:12px;border:2px solid color-mix(in srgb,var(--c) 45%,transparent);background:#06222ad9;color:var(--txt);cursor:pointer;font:inherit}.tj .ico,.tj img{width:40px;height:46px;border-radius:8px;object-fit:cover}.tj b{display:block;font:700 21px/1 Teko,sans-serif;color:var(--c)}.tj small{font-size:14px;line-height:1.1;color:#cfe0db;display:block}.tj[aria-pressed=true]{outline:3px solid #fff;outline-offset:-1px}.tj.ok{background:#0d4a3c}.tj.ok::after{content:'';position:absolute;right:7px;top:7px;width:11px;height:11px;border-radius:50%;background:#7dffa8}.tj.uso{border-color:var(--c);box-shadow:0 0 0 1px var(--c)}.tj.uso small::before{content:'em uso';display:inline-block;font:600 11.5px/1 Barlow,sans-serif;background:#ffd663;color:#142a24;border-radius:5px;padding:2px 5px;margin-right:5px}.tj .zc{object-position:50% 3%}.otj{display:flex;flex-wrap:wrap;gap:6px;margin:0}.otj span{background:#06222ad9;border-radius:9px;padding:5px 10px;font-size:15px}.otj b{color:#ffd663}.dj{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:8px;align-items:center}.dj .go{margin:0;width:100%}.emuso{text-align:center;font:700 21px/1 Teko,sans-serif;color:#ffd663}.go.leve2{background:#0d3a44;color:#fff;box-shadow:inset 0 0 0 2px #ffffff55}.moe{font:700 26px/1 Teko,sans-serif;color:#ffd663;margin:0}
</style>''')
# reinos novos: figura, costas e luz da cena
r("const costasDe=l=>{const n='mago'+(l+1)+'_c'","const figL=l=>l>2?l+4:l+1,costasDe=l=>{const n='mago'+figL(l)+'_c'")
r("E.fig:E.luta+1)","E.fig:figL(E.luta))")
r("E.fig:l+1)]","E.fig:figL(l))]")
r("FIG['mago'+(l+1)])Cena","FIG['mago'+figL(l)])Cena")
r("luta:E.pal===3?1:E.luta,","luta:E.pal===3?1:E.luta>2?0:E.luta,")
r("aspect-ratio:804/2016","aspect-ratio:804/3570")
r(".terra2.fe:nth-of-type(3)",".terra2.fe:nth-of-type(5)")
# o texto do cajado e da poção mostra o valor que vale naquele lugar
r("const poder=(k,l=1)=>ARMA[k][1](M.FCAJ[k][l-1],l)","const poder=(k,l=1)=>ARMA[k][1](M.FCAJ[k][l-1],l)+(k==='cacador'&&M.lugar.fera?`; +${M.lugar.fera} de dano aqui`:'')")
r("v=>`vencer cura ${Math.round(v*100)}% do dano`","v=>`vencer cura ${Math.round(v*100*(M.lugar.vamp||1))}% do dano`")
r("v=>`vencer envenena: ${v} por 3 rodadas`","v=>`vencer envenena: ${Math.round(v*(M.lugar.veneno||1))} por 3 rodadas`")
r("`vencer rouba ${v} de ouro; +${M.DUELM[l-1]} de dano`","`vencer rouba ${v*(M.lugar.roubo||1)} de ouro; +${M.DUELM[l-1]+(M.lugar.rouba||0)} de dano`")
r("v=>`+1 de dano a cada ${v}% de vida perdida`","v=>`+1 de dano a cada ${Math.round(v/(M.lugar.furia||1))}% de vida perdida`")
r("cura ${c.cura} de vida","cura ${M.cu(c.cura)} de vida")
t=t.replace("${M.CURA1}","${M.cu(M.CURA1)}").replace("${M.CURA2}","${M.cu(M.CURA2)}")
open(F,'w').write(t)
