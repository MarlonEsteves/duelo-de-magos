# telas dos três prêmios; executado dentro de liga_gl.py (usa s)
s("const nomeMon=mo=>","""// prêmio de cada tipo: cor, nome e como escrever
const PRE={cri:['Cristais',n=>`+${n} ${n>1?'cristais':'cristal'}`,'#fff'],ouro:['Ouro',n=>`+${n} de ouro`,'#ffd663'],xp:['Experiência',n=>`+${n} de exp.`,'#7dffa8']},agora=mo=>PRE[mo.tipo][1](mo.t[M.faixa(mo.h)]);
const nomeMon=mo=>""")
s("<strong>${nomeMon(mo)}</strong><em>nível ${b.nivel}</em><span>${mo.vida} de vida</span><span>bate ${mo.dano+1} a ${mo.dano+6}</span><u>${mo.ouro} ouro</u><u class=\"x\">${mo.xp} exp.</u>","<strong>${nomeMon(mo)}</strong><em class=\"pt\" style=\"color:${b.tipo==='cri'?COR[el]:PRE[b.tipo][2]}\">${b.tipo==='cri'?`${IC[el]}Cristais`:b.tipo==='xp'?'Experiência':'Ouro'}</em><span class=\"fx\"><i>ataques</i><b></b>${['até 3','4 ou 5','6 ou +'].map((f,z)=>`<i>${f}</i><b>+${b.t[z]}</b>`).join('')}</span>")
s("<b>Qual nível você encara?</b>","<b>Qual prêmio você quer?</b>")
s("'A luta vai até um dos dois cair ou você fugir.'","`Os três têm ${M.monstro(0,el,E.rod).vida} de vida e batem ${M.BICHOS[0].dano+1} a ${M.BICHOS[0].dano+6}. Quanto menos ataques, maior o prêmio.`")
s("'Escolha o nível':","'Escolha o monstro':")
s("<b>${Math.max(0,mo.vida)} de vida</b>","<b>${Math.max(0,mo.vida)} de vida${mo.vida>0?` · ${agora(mo)}`:''}</b>")
s("<b>Vale ${m1.ouro} de ouro e ${m1.xp} de experiência</b>A cada magia ele ataca de volta: força ${m1.dano+1} a ${m1.dano+6}.","<b>Até 3 ataques: ${agora(m1)}</b>Depois o prêmio cai. Ele revida cada um: ${m1.dano+1} a ${m1.dano+6}.")
s("const mo=E.mon,{q,el}=mo,k=","const mo=E.mon;mo.h++;placa(mo);const{q,el}=mo,k=")
s("`<b>Ele escolheu o nível ${m2.nivel}</b>Os dados","`<b>Ele foi atrás de ${PRE[m2.tipo][0].toLowerCase()}</b>Os dados")
s("Ele fugiu do ${m2.nome}","Ele fugiu de ${nomeMon(m2)}")
s("`Você tem ${E.eu.vida}. Cada golpe dele tem força ${m1.dano+1} a ${m1.dano+6}.`","`Você tem ${E.eu.vida}. Se cair ${m1.h<5?'nos próximos 2 ataques':'agora'}: ${PRE[m1.tipo][1](m1.t[M.faixa(m1.h+1)])}.`")
s("E[q].ouro+=pr[i].ouro;up[i]=M.ganhaXp(E[q],pr[i].xp)","up[i]=M.recebe(E[q],pr[i],par[i].el,i?'atk':'solto')")
s("numero(x,y,`+${pr[i].ouro} ouro`,'#ffd663',1);","numero(x,y,`+${pr[i].ouro} ouro`,'#ffd663',1);if(pr[i].cri)setTimeout(()=>numero(x,y+26,PRE.cri[1](pr[i].cri),COR[par[i].el],1),250);")
i=t.index(" msg(`<b>${up[0]?`Você subiu para o level");j=t.index("\n",i)
t=t[:i]+""" const lista=(g,mo)=>[`${g.ouro} de ouro`,g.xp&&`${g.xp} de experiência`,g.cri&&`${g.cri} ${g.cri>1?'cristais':'cristal'} de ${M.NOME[mo.el]}`].filter(Boolean).join(', ').replace(/, ([^,]*)$/,' e $1');
 msg(`<b>${up[0]?`Você subiu para o level ${E.eu.level}: +${up[0]*M.VIDAL} de vida e +${up[0]*M.LVD} em cada dado`:`Você ganhou ${lista(pr[0],m1)}`}</b>${up[0]?`Ganhou ${lista(pr[0],m1)}. `:''}Ele ganhou ${lista(pr[1],m2)}${up[1]?` e subiu para o level ${E.ele.level}`:''}.`);go('Ir ao mercado',true);await escolhe(false)}"""+t[j:]
s("'Escolha o elemento. O nível, ele escolhe.'","'Derrotado, ele pode dar cristais desse elemento.'")
s("</style>",".niv .pt{display:flex;align-items:center;justify-content:center;gap:3px;font:700 19px/1 Teko,sans-serif;font-style:normal}.niv .pt svg{width:17px!important;height:17px!important}.niv .fx{display:grid;grid-template-columns:1fr auto;gap:2px 6px;width:100%;padding:0 6px;align-items:baseline}.niv .fx i{font:600 13px/1.1 Barlow,sans-serif;text-align:left;color:#b9d2cc}.niv .fx b{font:700 21px/1 Teko,sans-serif;text-align:right;color:#fff}</style>")
