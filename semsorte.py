import re
t=open('motor.js').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a); t=t.replace(a,b)
def sit(tit,ops,x=None):
    "troca as três opções de uma situação"
    global t
    i=t.index("t: '"+tit); k=t.index(' o: [',i); f=t.index("]] }",k)
    if x: 
        a=t.index("x: '",i); b=t.index("', o: [",a); t=t[:a]+"x: '"+x+t[b:]; k=t.index(' o: [',i); f=t.index("]] }",k)
    t=t[:k]+" o: [\n"+ops.strip()+"] }"+t[f+4:]
r("const receber = (s, v, dias, p, r, quem) => { s.receber.push({ d: s.dia + dias, v, p, ok: r < p, quem }); };","const receber = (s, v, dias, quem) => { s.receber.push({ d: s.dia + dias, v, quem }); };")
sit('Um hotel',"""      ['Aceitar tudo', 'Gasta R$ 900 agora. Recebe R$ 1.400 em 8 dias.', s => { gasta(s, 900); receber(s, 1400, 8, 'Hotel'); return 'Pedido do hotel entregue.'; }],
      ['Aceitar metade', 'Gasta R$ 450 agora. Recebe R$ 700 em 8 dias.', s => { gasta(s, 450); receber(s, 700, 8, 'Hotel'); return 'Metade do pedido do hotel entregue.'; }],
      ['Recusar', 'O caixa fica como está.', () => 'O hotel fechou com outro.']""",'Ele paga, mas só daqui a 8 dias.')
sit('O forno está falhando',"""      ['Consertar agora', 'R$ 350. Resolve de vez.', s => { gasta(s, 350); return 'Forno consertado.'; }],
      ['Fazer um remendo', 'R$ 80 agora e mais R$ 330 em 5 dias.', s => { gasta(s, 80); pagar(s, 330, 5, 'Conserto do forno'); return 'O remendo segura por 5 dias.'; }],
      ['Deixar assim', 'Quebra em 3 dias: R$ 450 e metade da produção por 2 dias.', s => { depois(s, 3, z => { mod(z, 'cap', .5, 2); gasta(z, 450); return 'O forno quebrou, como avisado. Conserto de R$ 450.'; }); return 'O forno continua falhando.'; }]""",'Ele veio usado e não vai durar assim.')
sit('Feira do bairro',"""      ['Montar uma barraca', 'Custa R$ 260. Rende R$ 480 amanhã, e a loja produz 25% menos.', s => { gasta(s, 260); depois(s, 1, z => { z.caixa += 480; mod(z, 'cap', .75, 1); return 'A barraca na feira rendeu R$ 480.'; }); return 'Barraca reservada.'; }],
      ['Levar uma mesa', 'Custa R$ 80. Rende R$ 170 amanhã, e a loja produz 10% menos.', s => { gasta(s, 80); depois(s, 1, z => { z.caixa += 170; mod(z, 'cap', .9, 1); return 'A mesa na feira rendeu R$ 170.'; }); return 'Mesa reservada.'; }],
      ['Não ir', 'Fica só na loja.', () => 'Você ficou na loja.']""",'Quem vai para a feira deixa de produzir na loja.')
sit('A primeira vistoria',"""      ['Instalar tudo agora', 'R$ 320. Passa direto e ganha 3% mais clientes.', s => { gasta(s, 320); fama(s, .03); return 'Tudo instalado. A vistoria vai aprovar.'; }],
      ['Instalar em duas etapas', 'R$ 100 agora e R$ 270 em 3 dias.', s => { gasta(s, 100); pagar(s, 270, 3, 'Resto da instalação'); return 'A primeira etapa está pronta.'; }],
      ['Não instalar nada', 'Multa de R$ 480 em 3 dias, já com a instalação.', s => { pagar(s, 480, 3, 'Multa da vistoria'); return 'A vistoria vai multar em 3 dias.'; }]""",'Toda padaria nova precisa instalar pia, telas e lixeiras.')
sit('Uma cliente reclamou',"""      ['Pedir desculpa e repor', 'R$ 70. 4% mais clientes daqui em diante.', s => { gasta(s, 70); fama(s, .04); return 'A cliente elogiou o atendimento.'; }],
      ['Só responder', 'De graça. 1% menos clientes.', s => { fama(s, -.01); return 'A resposta acalmou um pouco.'; }],
      ['Ignorar', 'De graça. 7% menos clientes.', s => { fama(s, -.07); return 'A reclamação se espalhou.'; }]""")
sit('Um influenciador',"""      ['Pagar pelo vídeo', 'R$ 180. 40% mais procura por 5 dias, a partir de amanhã.', s => { gasta(s, 180); mod(s, 'dem', 1.4, 5, 1); return 'O vídeo sai amanhã.'; }],
      ['Mandar uma cesta', 'R$ 70. 15% mais procura por 4 dias, a partir de amanhã.', s => { gasta(s, 70); mod(s, 'dem', 1.15, 4, 1); return 'Ele vai mostrar a cesta amanhã.'; }],
      ['Não participar', 'Movimento normal.', () => 'Você dispensou o influenciador.']""",'Só compensa se houver equipe e insumo para atender.')
sit('Encomenda para um casamento',"""      ['Fazer tudo', 'Gasta R$ 450. Recebe R$ 980 em 4 dias. Produção cai 30% por 2 dias.', s => { gasta(s, 450); mod(s, 'cap', .7, 2); receber(s, 980, 4, 'Casamento'); return 'A equipe está no bolo do casamento.'; }],
      ['Fazer só os doces', 'Gasta R$ 180. Recebe R$ 310 em 4 dias.', s => { gasta(s, 180); receber(s, 310, 4, 'Casamento'); return 'Doces encomendados.'; }],
      ['Recusar', 'Foco na loja.', () => 'Os noivos procuraram outro lugar.']""")
sit('Clientes pedem para',"""      ['Vender fiado para todos', 'Gasta R$ 220. Recebe R$ 360 em 7 dias. 3% mais clientes.', s => { gasta(s, 220); fama(s, .03); receber(s, 360, 7, 'Fiado'); return 'A caderneta foi aberta.'; }],
      ['Só para quem vem todo dia', 'Gasta R$ 80. Recebe R$ 140 em 7 dias. 1% mais clientes.', s => { gasta(s, 80); fama(s, .01); receber(s, 140, 7, 'Fiado'); return 'Fiado só para os fregueses de sempre.'; }],
      ['Não vender fiado', '2% menos clientes.', s => { fama(s, -.02); return 'Fiado, só amanhã.'; }]""")
sit('Goteira',"""      ['Consertar o telhado', 'R$ 240. Não molha nada.', s => { gasta(s, 240); return 'Telhado consertado.'; }],
      ['Cobrir com lona', 'R$ 60. Perde 20% do insumo que sobrar hoje.', s => { gasta(s, 60); depois(s, 1, z => molha(z, .2)); return 'Lona colocada.'; }],
      ['Não fazer nada', 'Perde 60% do insumo que sobrar hoje.', s => { depois(s, 1, z => molha(z, .6)); return 'O depósito vai molhar esta noite.'; }]""",'Vai chover forte esta noite. Quem tem pouco insumo perde pouco.')
sit('O vizinho reclama',"""      ['Isolar o som', 'R$ 280. Resolve.', s => { gasta(s, 280); return 'Vizinho satisfeito.'; }],
      ['Abrir mais tarde', '8% menos procura por 10 dias.', s => { mod(s, 'dem', .92, 10); return 'A padaria abre mais tarde.'; }],
      ['Ignorar', 'Multa de R$ 400 em 4 dias.', s => { pagar(s, 400, 4, 'Multa por barulho'); return 'O vizinho denunciou. A multa vence em 4 dias.'; }]""",'Ele vai denunciar se nada mudar.')
sit('O concorrente quer',"""      ['Cobrir a oferta', 'R$ 220 agora. Ele fica.', s => { gasta(s, 220); return 'O funcionário ficou.'; }],
      ['Dar uns dias de folga', 'Ele fica, mas a produção cai 15% por 4 dias.', s => { mod(s, 'cap', .85, 4); return 'O funcionário ficou e está de folga.'; }],
      ['Deixar ir', 'Você perde uma pessoa hoje, sem pagar rescisão.', s => { s.equipe.shift(); return 'Um funcionário saiu.'; }]""")
sit('Uma empresa quer',"""      ['Receber depois, valor cheio', 'Gasta R$ 300. Recebe R$ 640 em 10 dias.', s => { gasta(s, 300); receber(s, 640, 10, 'Empresa'); return 'Café da manhã entregue.'; }],
      ['Receber hoje, com desconto', 'Gasta R$ 300. Recebe R$ 480 agora.', s => { s.caixa += 180; return 'Café entregue e pago.'; }],
      ['Recusar', 'Foco na loja.', () => 'A empresa chamou outro.']""")
# efeitos que eram vagos agora têm número
for a,b in [("R$ 8 a mais por dia para cada um.","R$ 8 a mais por dia para cada um. Produção sobe 10% e volta aos poucos."),("R$ 90 por pessoa, agora.","R$ 90 por pessoa, agora. Produção sobe 4% e volta aos poucos."),("Ninguém gosta de ouvir não.","Produção cai 12% e volta aos poucos."),("'R$ 250 agora.'","'R$ 250. 5% menos procura por 5 dias, depois 4% mais clientes.'"),("Parte dos clientes vai experimentar o outro.","22% menos procura por 5 dias."),("R$ 0,20 a menos por pão, por 5 dias.","R$ 0,20 a menos por pão e 5% mais procura, por 5 dias."),("Produção normal, mas cansa a equipe.","De graça hoje. A produção cai 7% amanhã e volta aos poucos."),("R$ 150. Melhora bem a fama.","R$ 150. 7% mais clientes daqui em diante."),("R$ 60. Melhora um pouco a fama.","R$ 60. 2% mais clientes daqui em diante."),("Melhora a fama.', s => { tira(s, 150)","5% mais clientes daqui em diante.', s => { tira(s, 150)"),("R$ 550. Melhora muito a fama.","R$ 550. 11% mais clientes daqui em diante."),("R$ 170. Melhora a fama.","R$ 170. 4% mais clientes daqui em diante."),("A fama cai um pouco.","3% menos clientes.")]: r(a,b)
r("s => { animo(s, -.07); return 'A equipe se desdobrou","s => { depois(s, 1, z => { animo(z, -.07); return 'A equipe amanheceu cansada.'; }); return 'A equipe se desdobrou")
i=t.index("  function molha(z)");j=t.index("  function roteiro")
t=t[:i]+"""  function molha(z, parte) { const q = estoque(z); z.rel.perdido += z.insumo.reduce((a, l) => a + l.q * l.u, 0) * parte; z.insumo.forEach(l => { l.q = Math.floor(l.q * (1 - parte)); }); return `Choveu: molhou insumo para ${q - estoque(z)} pães.`; }

"""+t[j:]
# joga: sem sorteio e sem pagamento incerto
r("const r = rng(s.sem + '/sorte/' + s.dia)(), op =","const op ="); r("op[2](s, r)","op[2](s)")
i=t.index("    const talvez = [];");j=t.index("    for (const x of s.pagar.filter(x => x.d === s.dia))")
t=t[:i]+"    for (const x of s.receber.filter(x => x.d === s.dia)) { s.caixa += x.v; linha('recebido', `${x.quem} pagou`); }\n"+t[j:]
r(", talvez, estraga: vq",", estraga: vq"); r("a + x.v * x.p, 0)","a + x.v, 0)"); r("calote: 0, ","")
r("  // previa: a opção pode estar vazia, e pagamento incerto de cliente fica fora da conta.","  // Não há sorte: a mesma decisão dá sempre o mesmo resultado. previa: a opção pode estar vazia.")
r("mesmas situações e mesma sorte para","mesmas situações para")
assert not re.search(r'\d%\'|Paga: |Fica: |Quebra: |Molha: |Aprova: |Denuncia: |Dá certo|Sol: ',t), re.findall(r".*(?:Paga: |Fica: |Aprova: |Dá certo).*",t)
open('motor.js','w').write(t)
h=open('index.html').read()
def q(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a); h=h.replace(a,b)
i=h.index(" ${u.talvez.length?");j=h.index("\n",i)
h=h[:i]+" ${S.receber.length?`<p class=\"vence\"><b>Vai entrar:</b> ${S.receber.map(x=>`${x.quem} ${brl(x.v)} ${x.d===S.dia?'hoje':'no dia '+x.d}`).join(' · ')}</p>`:''}"+h[j:]
q("['Calotes',r.calote,brl(r.calote)],",""); q("A receber, pela chance de pagamento","Clientes que vão pagar")
q("<li>Todos recebem as mesmas situações, opções e sorte.</li>","<li>Não há sorte. Todos recebem as mesmas situações, e cada opção mostra a consequência antes do clique.</li>")
q("'partida2'","'partida3'",3)
open('index.html','w').write(h)