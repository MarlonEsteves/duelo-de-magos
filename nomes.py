import re
S='/tmp/claude-0/s/806285010649/scratchpad/';t=open(S+'v13_antes_gl.html').read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)
for a,b in[('Cajado vampiro','Vampiro'),('Cajado de veneno','Víbora'),('Cajado mercenário','Mercenário'),('Cajado perfurante','Perfurante'),('Cajado caçador','Caçador'),('Cajado assassino','Assassino')]:s("['"+a+"'","['"+b+"'")
s("nomeCaj=X=>ARMA[X.arma][0].toLowerCase()","nomeCaj=X=>ARMA[X.arma][0]")
s("${ARMA[x][0].replace('Cajado de ','').replace('Cajado ','').replace(/^./,y=>y.toUpperCase())}","${ARMA[x][0]}")
s("montou o ${nomeCaj(B)}","montou o cajado ${nomeCaj(B)}");s("desmontou o ${ARMA[velho][0].toLowerCase()} e","desmontou ${ARMA[velho][0]} e")
s("O cajado dele subiu","O cajado dele subiu",0);s("Desmontar o ${nm}?","Desmontar ${nm}?");s("<small>o ${nm}</small>","<small>${nm}</small>")
s(":ARMA[x][0].toLowerCase();",":ARMA[x][0];")
# criaturas
s("const nomeMon=mo=>`${mo.nome} de ${M.NOME[mo.el]}`","""// cada criatura tem nome próprio: linha = nível, coluna = elemento
const CRIA=[['Sereia','Salamandra','Harpia','Basilisco'],['Hidra','Quimera','Grifo','Minotauro'],['Kraken','Fênix','Tifão','Behemoth']];
const nomeMon=mo=>CRIA[mo.nivel-1][mo.el]""")
s("`O ${m1.nome} ainda tem ${m1.vida} de vida`","`${nomeMon(m1)} ainda tem ${m1.vida} de vida`");s("O ${mo.nome} ainda tem","${nomeMon(mo)} ainda tem")
s("fim(false,`O ${m1.nome}`)","fim(false,nomeMon(m1))");s("`O ${m1.nome} caiu`:`Você fugiu do ${m1.nome}`","`${nomeMon(m1)} caiu`:`Você fugiu de ${nomeMon(m1)}`")
s("'Ele derrotou'} o ${nomeMon(mo)}","'Ele derrotou'} ${nomeMon(mo)}")
s("<strong>${b.nome}</strong><em>nível ${b.nivel}</em>","<strong>${nomeMon(mo)}</strong><em>nível ${b.nivel}</em>")
s("`Enfrentar ${M.BICHOS[k].nome} de ${M.NOME[el]}`","`Enfrentar ${CRIA[k][el]}`")
# itens
i=t.index("const item=c=>");j=t.index("\n",i)
t=t[:i]+"""const item=c=>c.mina?['b4','<b class="gr">+'+c.mina+'</b>','Veio de Ouro','de ouro em toda rodada']:c.cura?['b5',POCAO,c.cura===M.CURA1?'Fôlego':'Vigor',`poção: cura ${c.cura} de vida na luta`]:c.escudo?['b6',ESC2,'Couraça','metade do dano por uma rodada']:c.primo?['b4',ESC2,'Escudo primordial',`bloqueia golpes acima de ${M.PRIMO}`]:c.refl?['b5',ESC2,'Revide','escudo que devolve metade do golpe']:c.olho?['b7',OLHO,'Presságio','vê uma magia dele']:c.pesc?['b7',ESC2,'Peça de selo',`${M.PESC} montam um Selo contra um elemento`]:['b6',CAJ,'Peça de cajado',`${M.PECAS} montam um cajado`];"""+t[j:]
i=t.index("const CURTO={");j=t.index("\n",i);t=t[:i]+"const CURTO={primo:'Primordial',refl:'Revide',escudo:'Couraça',olho:'Presságio',p1:'Fôlego',p2:'Vigor',peca:'Cajado',pesc:'Selo'};"+t[j:]
i=t.index("const nomeCarta=");j=t.index("\n",i);t=t[:i]+"const nomeCarta=c=>c.ops?'cristais':c.peca?'uma peça de cajado':c.pesc?'uma peça de selo':item(c)[2];"+t[j:]
s("`Usar ${CURTO[k].toLowerCase()}`","`Usar ${CURTO[k]}`")
s("? `x`:`x`","",0)
for a,b in[("escudo de ${M.NOME[+x[1]]}","Selo de ${M.NOME[+x[1]]}"),("<strong>Escudo elemental</strong>","<strong>Selo</strong>"),("<b>Seu escudo está pronto</b>","<b>Seu Selo está pronto</b>"),("'Guardar o escudo'","'Guardar o Selo'"),("<b>Escudo de ${M.NOME[+k[1]]}</b>","<b>Selo de ${M.NOME[+k[1]]}</b>"),("Ele montou um escudo elemental.","Ele montou um Selo."),("ele monta um escudo.","ele monta um Selo."),(">barreira ativada<",">Couraça ativada<"),(">refletor ativado<",">Revide ativado<"),(">primordial ativado<",">primordial ativado<"),(">escudo de ${M.NOME[m.selo]}<",">Selo de ${M.NOME[m.selo]}<")]:s(a,b)
s("Peça de escudo: ${M.PESC} eliminam o maior ataque de um elemento, por uma rodada","Peça de selo: ${M.PESC} montam o Selo, que elimina o maior ataque de um elemento na rodada")
s("poção de ${M.CURA1} ou luneta. Escudo primordial: bloqueia","Fôlego (cura ${M.CURA1}). Escudo primordial: bloqueia")
s("ou barreira, que corta","ou Couraça, que corta");s("poção de ${M.CURA2} ou escudo refletor","Vigor (cura ${M.CURA2}) ou Revide, que devolve metade do golpe")
s("v=>v===1?'vencer cura todo o dano':v===.75?'vencer cura 3/4 do dano':'vencer cura metade do dano'","v=>v===1?'vencer cura o dano que causou':v>1?'vencer cura uma vez e meia o dano':'vencer cura 3/4 do dano'")
s("v=>v===1?'cura tudo':v===.75?'cura 3/4':'cura metade'","v=>v===1?'cura tudo':v>1?'cura 1,5x':'cura 3/4'")
s("['olho',{olho:1},1,X.bag.olho],",'')
for m in re.finditer(r".{30}(escudo refletor|refletor|barreira|primordial|escudo elemental|luneta|Luneta|vampiro|mercenário|Mercenário|O escudo|escudo dele|seu escudo).{30}",t):
    if 'ARMA' not in m[0] and '//' not in m[0]:print(m[0])
s("'Sua barreira cortou':'A barreira dele cortou'","'Sua Couraça cortou':'A Couraça dele cortou'");s("'barreira','#b8c7d9'","'Couraça','#b8c7d9'")
s("'Seu escudo refletor':'O escudo refletor dele'","'Seu Revide':'O Revide dele'")
s("Seu escudo primordial bloqueou","Seu escudo primordial bloqueou");s("O escudo dele eliminou","O Selo dele eliminou")
t=t.replace("Seu escudo eliminou","Seu Selo eliminou")
s("</style>",".lugares button span{font-size:15px;line-height:.95;white-space:normal;text-align:center}.niv strong{line-height:.95;font-size:21px}\n</style>")
# transmutação
TR='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9h13l-4-5M20 15H7l4 5"/></svg>'
s("const item=c=>","const TROCA='"+TR+"';\nconst item=c=>c.trans?['b7',TROCA,'Transmutação','troca o elemento dos seus cristais']:")
s("['p1',{cura:M.CURA1},0","['trans',{trans:1},1,X.bag.trans],['p1',{cura:M.CURA1},0")
s("const CURTO={","const CURTO={trans:'Transmutar',")
s("['primo','refl','escudo','olho'].includes(x)","['primo','refl','escudo','trans'].includes(x)")
s("msg(k?`<b>${item(itens(m)","msg(k==='trans'?'<b>Transmutação</b>Passa seus cristais de ataque de um elemento para outro. Você escolhe a seguir.':k?`<b>${item(itens(m)")
s("  if(!k)return;M.usa(m,k);","  if(!k)return;if(k==='trans'){await transmutar();continue}M.usa(m,k);")
s("async function usaBag(){",r"""// de qual elemento sai, para qual vai, e quanto custa
async function transmutar(){const m=E.eu;let a=-1,b=-1;const linha=(q,sel,trava,num)=>[0,1,2,3].map(e=>`<button class="enc e${e} ${sel===e?'cheio':''}" data-p="${q}${e}" aria-pressed="${sel===e}" aria-label="${M.NOME[e]}" ${trava(e)?'disabled':''}>${IC[e]}<b>${num(e)}</b></button>`).join('');
 const tela=()=>{const n=a<0?0:m.atk[a],c=M.custoT(n);$('cols').className='';$('cols').innerHTML=`<div class="quatro tq"><span>Sai de</span>${linha('a',a,e=>!m.atk[e]||M.custoT(m.atk[e])>m.ouro,e=>e===a&&b>=0?0:m.atk[e])}<span>Vai para</span>${linha('b',b,e=>a<0||e===a,e=>e===a&&b>=0?0:m.atk[e]+(e===b?n:0))}</div>`;
  msg(a<0?`<b>De qual elemento tirar?</b>Custa ${M.TROCAC} de ouro por cristal. Você tem ${m.ouro}.`:b<0?`<b>Para qual elemento?</b>${n>1?`Os ${n} cristais`:'O cristal'} de ${M.NOME[a]}: ${c} de ouro.`:`<b>${n} de ${M.NOME[a]} viram ${M.NOME[b]}</b>Seu nível em ${M.NOME[a]} fica onde está. Ele só descobre quando você atacar.`);go(b<0?'Voltar':`Pagar ${c} de ouro`,true)};tela();
 for(;;){const v=await escolhe();if(v==='go'){if(b<0)return;break}const e=+v[1];if(v[0]==='a'){a=a===e?-1:e;b=-1}else b=b===e?-1:e;toca('toque');tela()}
 M.transmuta(m,a,b);pinta();vidas();toca('ganhou');const[x,y]=ponto('orbe-eu');parte(a,x,y,8,30);await T(260);parte(b,x,y,12,60);onda(x,y,COR[b],120);numero(Math.max(110,x),y-20,M.NOME[b],COR[b],1);await T(600)}
async function usaBag(){""")
s("M.usaSo(B,A,riv().n);if(sel","M.usaSo(B,A,riv().n);M.transSo(B,A,riv().n);if(sel")
s("que devolve metade do golpe</span></li><li><b>30","que devolve metade do golpe, ou Transmutação, que muda seus cristais de elemento</span></li><li><b>30")
s("'Não dá para comprar agora. ':''}Próxima rodada:","'Não dá para comprar agora. ':''}${cs.some((c,i)=>c.trans&&sel[i]!==null)?`Na hora de usar, paga mais ${M.TROCAC} de ouro por cristal. `:''}Próxima rodada:")
open(S+'v14_nomes.html','w').write(t)
