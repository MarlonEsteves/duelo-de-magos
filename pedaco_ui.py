F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("m.nl<M.NLMAX&&m.pecas>=M.PECAS&&!M.podeSubir(m)","m.nl<M.NLMAX&&M.jun(m,m.arma)>=M.PECAS&&!M.podeSubir(m)")
# bag: pedaços guardados
r("const quando=(c,X)=>","""const NESC={escudo:['Couraça','i_escudo'],refl:['Revide','i_refl'],primo:['Primordial','i_primo'],pesc:['Selo','i_selo']};
const pedacos=X=>{const l=[...M.CAJADOS.filter(k=>X.ped[k]).map(k=>[ARMA[k][0],'caj'+k,`${X.ped[k]} de ${M.PECAS}`,ARMA[k][2]]),...Object.keys(X.pede).filter(k=>X.pede[k]).map(k=>[NESC[k][0],NESC[k][1],`${X.pede[k]} de 2`,'#ffd663'])];return l.length?`<div class="pdc"><strong>Pedaços</strong>${l.map(([n,i,q,c])=>`<span style="--c:${c}">${icoA(i,/^caj/.test(i)?'zc':'')}<b>${n}</b><small>${q}</small></span>`).join('')}</div>`:''};
const quando=(c,X)=>""")
r("""'Ainda está vazia. O que for comprado fica guardado aqui.'}</p>""","""'Ainda está vazia. O que for comprado fica guardado aqui.'}</p>${pedacos(X)}""")
# mercado
r("['peca','Peça',`${A.pecas} de ${M.PECAS}`]","['peca','Peça',`${Math.min(M.PECAS,A.arma?M.jun(A,A.arma):M.junta(A))} de ${M.PECAS}`]")
r("[`Peça de cajado (${A.pecas} de ${M.PECAS})`,`${M.PECAS} montam um cajado: +${M.BCAJ[1]} em todo golpe e um poder.`]","[`Peça de cajado: você tem ${A.pecas}`,`Serve em qualquer cajado e completa os pedaços que os monstros soltam. ${M.PECAS} montam um.`]")
# montar
r("while((m.pecas>=M.PECAS&&!pulo)||","while((M.junta(m)>=M.PECAS&&!pulo)||")
r("const caj=m.pecas>=M.PECAS&&!pulo","const caj=M.junta(m)>=M.PECAS&&!pulo")
r("${m.arma===x&&!M.podeSubir(m)?'disabled':''} aria-pressed=\"${k===x}\">${figCaj(x)}","${(m.arma===x?!M.podeSubir(m):M.jun(m,x)<M.PECAS)?'disabled':''} aria-pressed=\"${k===x}\">${figCaj(x)}")
r(":'nível máximo':poder(x,",":m.nl<M.NLMAX?`${M.jun(m,x)} de ${M.PECAS} peças`:'nível máximo':M.jun(m,x)<M.PECAS?`${M.jun(m,x)} de ${M.PECAS} peças`:poder(x,")
r("<b>Você juntou ${M.PECAS} peças</b>","<b>Você já tem peças para um cajado</b>")
# prêmio do monstro
r(";pinta();vidas();['eu','ele'].forEach((q,i)=>{const[x,y]=ponto(q);faisca(x,y,'#ffd663',pr[i].xp?40:12,10)",";const esp=[m1,m2].map((mo,i)=>mo.vida<=0?M.espolio(E[i?'ele':'eu']):null);pinta();vidas();['eu','ele'].forEach((q,i)=>{const[x,y]=ponto(q);faisca(x,y,'#ffd663',pr[i].xp?40:12,10)")
r("`:''}.`);go('Ir ao mercado',true);await escolhe(false)}\n// caminhos","`:''}.`);if(esp[0]||esp[1]){$('passos').innerHTML='<li aria-current=\"step\" style=\"grid-column:1/-1\">Pedaços que os monstros soltaram</li>';$('cols').className='';$('cols').innerHTML=espolioH(esp)}go('Ir ao mercado',true);await escolhe(false)}\n// caminhos")
r("async function caca(){","""// o que caiu do monstro: um pedaço de cajado e um de escudo para cada mago
const espolioH=esp=>`<div class="esp">${esp.map((z,i)=>{const X=E[i?'ele':'eu'];return `<div class="${i?'':'meu'}"><strong>${i?'Ele':'Você'}</strong>${z?`<span class="${M.deClasse(z.caj)?'raro':''}" style="--c:${ARMA[z.caj][2]}">${icoA('caj'+z.caj,'zc')}<b>${ARMA[z.caj][0]}</b><small>${[M.deClasse(z.caj)&&'raro',i?'':`${Math.min(M.PECAS,M.jun(X,z.caj))} de ${M.PECAS}`].filter(Boolean).join(', ')||'pedaço'}</small></span>${z.esc?`<span style="--c:#ffd663">${icoA(NESC[z.esc][1],'')}<b>${NESC[z.esc][0]}</b><small>${z.pronto?'pronto!':'1 de 2'}</small></span>`:''}`:`<em>${i?'O monstro dele não caiu':'Seu monstro não caiu'}</em>`}</div>`}).join('')}</div>`;
async function caca(){""")
r("Todos dão os três. Vença em até 3 ataques: depois o prêmio maior diminui.","Todos dão os três, mais um pedaço de cajado e um de escudo. Vença em até 3 ataques: depois o prêmio maior diminui.")
r("</style>",""".esp{display:grid;grid-template-columns:1fr 1fr;gap:10px;width:100%}.esp>div{display:flex;flex-direction:column;gap:8px;padding:10px;border-radius:14px;background:#06222a;min-width:0}.esp>div.meu{box-shadow:0 0 0 2px #ffd663}.esp strong{font-size:15px;text-align:center}.esp em{font-style:normal;opacity:.75;text-align:center;margin:auto;font-size:14px}.esp span{display:grid;grid-template-columns:44px 1fr;column-gap:8px;align-items:center;background:color-mix(in srgb,var(--c) 14%,transparent);border-radius:10px;padding:6px}.esp span.raro{box-shadow:0 0 12px var(--c),inset 0 0 0 1.5px var(--c)}.esp img{width:44px;height:44px;object-fit:contain;grid-row:1/3}.esp b{color:var(--c);font-size:15px;align-self:end;line-height:1.1}.esp small{font-size:12px;align-self:start;line-height:1.15}
.pdc{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:8px 0}.pdc strong{flex-basis:100%;text-align:center;font-size:14px}.pdc span{display:grid;grid-template-columns:26px auto;column-gap:6px;align-items:center;background:#0004;border-radius:9px;padding:4px 8px}.pdc img{width:26px;height:26px;object-fit:contain;grid-row:1/3}.pdc b{font-size:12.5px;color:var(--c);line-height:1.05}.pdc small{font-size:11.5px;line-height:1.05}
.esp img.zc,.pdc img.zc{object-fit:cover;object-position:50% 4%}.esp span{min-width:0}.esp b{overflow-wrap:anywhere}
@media(orientation:landscape) and (max-height:500px){.pdc{margin:3px 0;gap:4px}.pdc strong{display:none}.pdc span{grid-template-columns:20px auto;padding:2px 6px}.pdc img{width:20px;height:20px}.esp span{grid-template-columns:34px 1fr;column-gap:6px;padding:5px}.esp img{width:34px;height:34px}.esp b{font-size:13.5px}.esp>div{padding:7px;gap:6px}}
</style>""")
open(F,'w').write(t)
