import re
D = '/home/user/duelo/'
S = '/tmp/claude-0/s/806285010649/scratchpad/'


def s(t, a, b, n=1):
    assert t.count(a) == n, (t.count(a), a)
    return t.replace(a, b)


r = open(D + 'regras.js').read()
r = s(r, "VPECA:10,PERF:0,", "VPECA:5,")
r = s(r, "+(X.arma==='perfurante'?this.PERF:0)", "")
r = s(r, "ROUBO:3", "ROUBO:6")
r = s(r, "VENENO:2", "VENENO:3")
r = s(r, "VIDA:60", "VIDA:75")

t = open(D + 'index.html').read()
t = s(t, "[ARMA[c.arma][3],CAJ,...ARMA[c.arma]]", "['b6',CAJ,'Peça de cajado',`${M.PECAS} montam um cajado`]")
t = s(t, "item(c)[2].toLowerCase()", "c.peca?'uma peça':item(c)[2].toLowerCase()")
t = s(t, "m.escudo?'<span>escudo</span>':'',", "m.escudo?'<span>escudo</span>':'',m.pecas?`<span>${m.pecas} de ${M.PECAS} peças</span>`:'',")
# compra da peça e escolha do computador
t = s(t, "dele.forEach(m=>M.compra(B,cs[m.i],m.op,m.onde));", "dele.forEach(m=>M.compra(B,cs[m.i],m.op,m.onde));const fez=M.montaSo(B,A);")
t = s(t, "${oc?'Qual elemento? Você só descobre na luta.':''}", "${fez?`Ele montou o ${ARMA[B.arma][0].toLowerCase()}: ${ARMA[B.arma][1].replace('dele','sua')}.`:oc?'Qual elemento? Você só descobre na luta.':''}")
# montagem do cajado
t = s(t, "const m=E.eu;if(!m.solto.some(v=>v))return;E.fase='monta';passo(1);pinta();",
"""const m=E.eu;if(m.pecas>=M.PECAS){E.fase='monta';passo(1);pinta();$('cols').className='';$('cols').innerHTML=`<div class="magias caj">${M.CAJADOS.map(k=>`<button class="mag" style="color:${ARMA[k][2]}" data-p="${k}">${CAJ}<span>${ARMA[k][0].replace('Cajado de ','').replace('Cajado ','').replace(/^./,x=>x.toUpperCase())}<small>${ARMA[k][1]}</small></span></button>`).join('')}</div>`;msg(`<b>Suas ${M.PECAS} peças viraram um cajado</b>${m.arma?'Escolha qual montar. Ele troca o atual.':'Escolha qual montar.'}`);go('Escolha um cajado',false);const k=await escolhe();M.monta(m,k);pinta();vidas();const[x,y]=ponto('orbe-eu');toca('ganhou');onda(x,y,ARMA[k][2],120);faisca(x,y,ARMA[k][2],50,10);numero(Math.max(110,x-30),y-20,ARMA[k][0],ARMA[k][2],1);await T(700)}
 if(!m.solto.some(v=>v))return;E.fase='monta';passo(1);pinta();""")
t = s(t, ".mag:disabled{", ".caj .mag{grid-template-columns:28px 1fr;min-height:92px}.caj .mag small{font-size:15px;margin-top:3px}.mag:disabled{")
# o cajado cresce com as peças
a = '<path d="M72 150V-34" stroke="#6b4320" stroke-width="9"/><path d="M58-34q-6-34 14-40 20 6 14 40l-14 10z" fill="none" stroke="#6b4320" stroke-width="7"/><circle id="orbe-${id}" cx="72" cy="-48"'
b = '''<path d="M72 150V${alt}" stroke="#6b4320" stroke-width="9"/>${m.arma?'<path d="M58-34q-6-34 14-40 20 6 14 40l-14 10z" fill="none" stroke="#6b4320" stroke-width="7"/>':[0,1,2,3].slice(0,m.pecas||0).map(i=>`<path d="M65 ${64-i*22}h14" stroke="#ffd663" stroke-width="5"/>`).join('')}<circle id="orbe-${id}" cx="72" cy="${alt-14}"'''
t = s(t, a, b)
t = s(t, 'const s=tipo?-1:1;return `<g transform="scale(${s} 1)">', 'const s=tipo?-1:1,alt=m.arma?-34:58-Math.min(4,m.pecas||0)*22;return `<g transform="scale(${s} 1)">')
t = s(t, '<circle cx="68" cy="-52" r="4" fill="#fff"/>', '<circle cx="68" cy="${alt-18}" r="4" fill="#fff"/>')
# explicação
t = s(t, "<li><b>10</b><span>+2 em um elemento, poção que cura 12 ou luneta para ver uma magia dele</span></li>",
      "<li><b>${M.VPECA}</b><span>Peça de cajado. Junte ${M.PECAS} e escolha: vampiro, mercenário, perfurante ou de veneno</span></li><li><b>10</b><span>+2 em um elemento, poção que cura 12 ou luneta para ver uma magia dele</span></li>")
i = t.index("<li><b>25</b>")
j = t.index("</li>", i) + 5
t = t[:i] + t[j:]

m = open(S + 'mm.js').read()
m = s(m, "q('.enc')&&", "q('.caj .mag')?'cajado':q('.enc')&&")
m = s(m, "  if(s==='monta'){", "  if(s==='cajado'){await foto('caj');ev.montou=(ev.montou||0)+1;const k=await p.$$('.caj .mag');await k[Math.random()*4|0].click();await p.waitForTimeout(calmo?90:350);await foto('caj2');continue}\n  if(s==='monta'){")
m = m.replace("await foto('monta',9)", "await foto('monta',5)")
m = re.sub(r"if\(process\.argv\[3\]\)x=x\..*?;if\(VV\)", "if(process.argv[3])x=x.replace('NPECAS:16','NPECAS:70');if(VV)", m)
m = s(m, "'VIDA:60','VIDA:'", "'VIDA:75','VIDA:'").replace("'mercen','perfur','cristais'", "'mercen','perfur','cristais','peça'")
m = s(m, "(process.argv[3]?'x':'y')", "(process.argv[3]?'k':'j')")

open(D + 'regras.js', 'w').write(r)
open(D + 'index.html', 'w').write(t)
open(S + 'mm.js', 'w').write(m)
print('ok')
