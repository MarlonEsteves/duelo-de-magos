F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:100]);t=t.replace(a,b)
# cada luta da história tem um cajado que rende mais
r("const LIC=FASES.filter(","""const DUEL=FASES.filter(f=>f.t==='aluno'||f.t==='mestre'),lugarF=f=>DUEL.indexOf(f),
 // na ordem das lutas: o que muda ali e qual cajado aproveita
 JEITO=[['Aqui o dado 6 sai mais.','critico'],['O manto dele segura todos os elementos.','perfurante'],['Ele anda com muito ouro, e o Mercenário rouba bem mais.','mercenario'],['Ele estudou você: bate mais forte quando você usa o seu elemento principal.','oculto'],['Aqui o veneno é muito mais forte.','veneno'],['O calor tira vida dos dois em toda rodada, e a Fúria cresce em dobro.','furia']],
 fortF=f=>f?.t==='caca'?'cacador':JEITO[lugarF(f)]?.[1],chipF=f=>{const k=fortF(f);return k?`<div class="fte" style="--c:${ARMA[k][2]}">${icoA('caj'+k,'zc')}<span>Cajado forte aqui<b>${ARMA[k][0]}</b></span></div>`:''};
const LIC=FASES.filter(""")
r("`Duelo curto, com ${VALUNO} de vida para cada um.`:`O mestre ${REINO[f.k].do}. Vença e ganhe a insígnia do reino.`","`Duelo curto, com ${VALUNO} de vida para cada um. ${JEITO[lugarF(f)][0]}`:`${JEITO[lugarF(f)][0]} Vença e ganhe a insígnia do reino.`")
r("${ab?textoF(f):","${ab?textoF(f)+'</p>'+chipF(f)+'<p hidden>':")
r("else if(f.n===1)E.ele.ia=M.IAD;pinta();vidas();rodada()}","else if(f.n===1)E.ele.ia=M.IAD;M.poeLugar(lugarF(f),E.eu,E.ele);pinta();vidas();rodada()}")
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
open(F,'w').write(t)
