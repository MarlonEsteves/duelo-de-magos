# loja nova na tela. Roda depois do dragao_ui.py
import re
p='/home/user/duelo/index.html';t=open(p).read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
s("cri:['e'+fe,M.NOME[fe],'+'+M.cri(A,fe,M.NCRL)],","esc:ESCS[M.VIT],")
s("const tela=(vez,novo)=>{const cabe","const ESCS={primo:['primo','Primordial',`barra mais de ${M.PRIMO}`],refl:['refl','Revide','devolve metade'],escudo:['escudo','Couraça','metade do dano'],pesc:['selo','Peça de selo',`${A.pesc%M.PESC} de ${M.PESC}`]},tela=(vez,novo)=>{const cabe")
i=t.index("if(r[0]==='l'){const q=r.slice(1)");j=t.index("}tela(true);continue}",i)
t=t[:i]+"if(r[0]==='l'){const q=r.slice(1);if(total()+M.custa(q)<=A.ouro&&M.pega(A,q)){toca('bom');vidas();const p=q==='peca',[x,y]=ponto(p?'orbe-eu':'eu');numero(Math.max(100,x),y-10,p?'+1 peça':q==='esc'?ESCS[M.VIT][1]:q==='p1'?'Fôlego':'Vigor','#ffd663',1)"+t[j:]
s("v=>v===1?'vencer cura o dano que causou':v>1?'vencer cura uma vez e meia o dano':'vencer cura 3/4 do dano'","v=>`vencer cura ${Math.round(v*100)}% do dano`")
s("v=>v===1?'cura tudo':v>1?'cura 1,5x':'cura 3/4'","v=>`cura ${Math.round(v*100)}%`")
s("<b>nível ${l}</b>","<b>nível ${l}</b><u>+${M.BCAJ[l]} em todo golpe</u>")
s("Peça, poções e um cristal do seu elemento mais forte ficam sempre à venda embaixo.","A loja embaixo sempre tem peça de cajado, poções e um escudo sorteado na rodada. Cajado montado bate +${M.BCAJ[1]} em todo golpe, e mais a cada nível.")
s("de dano, e o golpe que não vence sai com","de dano, +${M.NVCRI[2]} cristal em cada carta dele, e o golpe que não vence sai com")
# monstros: as três coisas em cada um
s("""${['até 3','4 ou 5','6 ou +'].map((f,z)=>`<i>${f}</i><b>+${b.t[z]}</b>`).join('')}</span></button>`""","""${['até 3','4 ou 5','6 ou +'].map((f,z)=>`<i>${f}</i><b>+${b.t[z]+{ouro:M.OUROM,xp:M.XPM,cri:M.CRIM}[b.tipo]}</b>`).join('')}</span><span class="mais3">${[['ouro',`+${M.OUROM} ouro`],['xp',`+${M.XPM} exp.`],['cri',`+${M.CRIM} cristal`]].filter(x=>x[0]!==b.tipo).map(x=>x[1]).join('<br>')}</span></button>`""")
s("<b>Qual prêmio você quer?</b>","<b>Qual prêmio você quer mais?</b>")
s("</style>",".nvs u{display:block;text-decoration:none;color:inherit;opacity:.9}.niv .mais3{font:600 12.5px/1.2 Barlow,sans-serif;color:#b9d2cc;border-top:1px solid #ffffff2b;width:92%;padding-top:3px;margin-top:2px}@media(orientation:landscape) and (max-height:480px){.niv .mais3{font-size:11px;line-height:1.1;padding-top:1px;margin-top:0}}</style>")
open(p,'w').write(t)
