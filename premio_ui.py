# os três prêmios aparecem sempre, com o foco maior. Roda depois do ritmo_ui.py
import re
p='/home/user/duelo/index.html';t=open(p).read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
s("agora=mo=>PRE[mo.tipo][1](mo.t[M.faixa(mo.h)]);","ganha=(b,z)=>['ouro','xp','cri'].map(k=>[k,{ouro:M.OUROM,xp:M.XPM,cri:M.CRIM}[k]+(b.tipo===k?b.t[z]:0)]),agora=mo=>ganha(mo,M.faixa(mo.h)).map(([k,n])=>`${n} ${{ouro:'ouro',xp:'exp.',cri:n>1?'cristais':'cristal'}[k]}`).join(', ');")
i=t.index('<em class="pt" style="color:${b.tipo===');j=t.index("</button>`}).join('')}</div>`;msg(`<b>Qual prêmio você quer mais?",i)
t=t[:i]+"""<span class="tres3">${ganha(b,0).map(([k,n])=>`<span class="${b.tipo===k?'foco':''}" style="--k:${k==='cri'?COR[el]:PRE[k][2]}"><i>${{ouro:'Ouro',xp:'Exp.',cri:'Cristais'}[k]}</i><b>+${n}</b></span>`).join('')}</span>"""+t[j:]
s("`Os três têm ${M.monstro(0,el,E.rod).vida} de vida e batem ${M.BICHOS[0].dano+1} a ${M.BICHOS[0].dano+6}. Quanto menos ataques, maior o prêmio.`","`Todos dão os três. Vença em até 3 ataques: depois o prêmio maior diminui.`")
s("`<b>Até 3 ataques: ${agora(m1)}</b>Depois o prêmio cai.","`<b>Vença em até 3 ataques</b>Depois o prêmio maior diminui.")
s("`<b>Ele foi atrás de ${PRE[m2.tipo][0].toLowerCase()}</b>","`<b>Ele escolheu ${nomeMon(m2)}: dá mais ${PRE[m2.tipo][0].toLowerCase()}</b>")
s("numero(x,y,`+${pr[i].ouro} ouro`,'#ffd663',1);","numero(x,y,`+${pr[i].ouro} ouro`,'#ffd663',1);if(pr[i].xp)setTimeout(()=>numero(x,y+52,`+${pr[i].xp} exp.`,'#7dffa8',1),500);")
s("</style>",""".niv .tres3{display:grid;gap:3px;width:100%;padding:3px 5px 0;font:inherit}.niv .tres3>span{display:flex;justify-content:space-between;align-items:center;border-radius:7px;padding:3px 7px 1px;background:#0003;color:var(--k);font:700 17px/1.1 Teko,sans-serif}.niv .tres3 i{font-style:normal}.niv .tres3 b{font-size:19px;line-height:1}.niv .tres3 .foco{background:var(--k);color:#06181e;font-size:18px;padding-inline:5px;padding-block:6px 3px}.niv .tres3 .foco b{font-size:25px;line-height:.9}.plc .vm b{white-space:nowrap;font-size:14px;letter-spacing:-.01em}@media(orientation:landscape) and (max-height:420px){.niv .tres3>span{padding:2px 5px 0;font-size:15px}.niv .tres3 .foco{font-size:14px}.niv .tres3 .foco b{font-size:20px}.plc .vm b{font-size:12.5px}}</style>""")
open(p,'w').write(t)
