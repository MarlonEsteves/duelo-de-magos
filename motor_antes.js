// Regras do jogo. Tudo é calculado a partir de (semente, lista de decisões):
// mesma semente = mesmas situações e mesma sorte para todos os jogadores.
(function (g) {
  const DIAS = 30, LIMITE = -3000, VALIDADE = 5;
  const LOTES = [{ q: 200, v: 100 }, { q: 600, v: 270 }, { q: 1200, v: 480 }];
  const brl = v => (v < 0 ? '−' : '') + 'R$\u00a0' + Math.abs(Math.round(v)).toLocaleString('pt-BR');

  function hash(t) { let h = 2166136261; for (const c of t) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }
  function rng(t) {
    let a = hash(t);
    return () => { a = a + 0x6D2B79F5 | 0; let x = Math.imul(a ^ a >>> 15, 1 | a); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; };
  }

  // ajudantes dos efeitos
  const mod = (s, k, x, dias, de = 0) => { s.mods.push({ k, x, de: s.dia + de, ate: s.dia + de + dias - 1 }); };
  const depois = (s, dias, f) => { s.fila.push({ d: s.dia + dias, f }); };
  const receber = (s, v, dias, p, r, quem) => { s.receber.push({ d: s.dia + dias, v, p, ok: r < p, quem }); };
  const pagar = (s, v, dias, quem) => { s.pagar.push({ d: s.dia + dias, v, quem }); };
  const gasta = (s, v) => { s.caixa -= v; };
  const insumo = (s, q, v) => { s.insumo.push({ q, u: v / q, ate: s.dia + VALIDADE }); s.caixa -= v; };
  const fama = (s, x) => { s.fama = Math.max(.5, Math.min(1.7, s.fama + x)); };
  const animo = (s, x) => { s.animo = Math.max(.6, Math.min(1.15, s.animo + x)); };

  // Em toda situação, a última opção é a que vale se o tempo acabar.
  const RUMO = {
    t: 'Que padaria você quer ser?', x: 'Só dá para seguir um caminho, e a decisão não volta.', o: [
      ['Artesanal', 'Preço sobe 25%. Menos clientes e produção mais lenta.', s => { s.rumo = 'art'; return 'A padaria virou artesanal.'; }],
      ['Volume', 'Preço cai 6%. Mais clientes e insumo 15% mais barato.', s => { s.rumo = 'vol'; return 'A padaria aposta em volume.'; }],
      ['Continuar como está', 'Nada muda.', () => 'Você seguiu sem se especializar.']]
  };
  const SIT = [
    { de: 5, ate: 30, t: 'Um hotel quer fazer um pedido grande', x: 'Ele paga só daqui a 8 dias.', o: [
      ['Aceitar tudo', 'Gasta R$ 900 agora. Recebe R$ 1.700. Paga: 80%', (s, r) => { gasta(s, 900); receber(s, 1700, 8, .8, r, 'Hotel'); return 'Pedido do hotel entregue.'; }],
      ['Aceitar metade', 'Gasta R$ 450 agora. Recebe R$ 850. Paga: 80%', (s, r) => { gasta(s, 450); receber(s, 850, 8, .8, r, 'Hotel'); return 'Metade do pedido do hotel entregue.'; }],
      ['Recusar', 'O caixa fica como está.', () => 'O hotel fechou com outro.']] },
    { de: 6, ate: 26, t: 'O forno está falhando', x: 'Ele veio usado. Se quebrar, a produção cai pela metade por 2 dias.', o: [
      ['Consertar direito', 'R$ 350. Resolve.', s => { gasta(s, 350); return 'Forno consertado.'; }],
      ['Fazer um remendo', 'R$ 80. Quebra: 50%', (s, r) => { gasta(s, 80); if (r < .5) depois(s, 2, z => { mod(z, 'cap', .5, 2); return 'O remendo não segurou: o forno quebrou.'; }); return 'Forno remendado.'; }],
      ['Deixar assim', 'De graça. Quebra: 80%', (s, r) => { if (r < .8) depois(s, 2, z => { mod(z, 'cap', .5, 2); gasta(z, 250); return 'O forno quebrou. O reparo de emergência custou R$ 250.'; }); return 'Você ignorou o forno.'; }]] },
    { de: 9, ate: 18, t: 'Aparece um forno usado à venda', x: 'Cada forno assa até 400 pães por dia.', o: [
      ['Comprar à vista', 'R$ 1.200 agora.', s => { gasta(s, 1200); s.fornos++; s.equip += 1150; return 'Forno novo instalado.'; }],
      ['Comprar em 3 parcelas', 'R$ 450 agora, em 7 e em 14 dias.', s => { gasta(s, 450); pagar(s, 450, 7, 'Parcela do forno'); pagar(s, 450, 14, 'Parcela do forno'); s.fornos++; s.equip += 1150; return 'Forno comprado a prazo.'; }],
      ['Não comprar', 'Fica com os fornos que tem.', () => 'O forno foi vendido para outro.']] },
    { de: 13, ate: 22, t: 'A equipe pede aumento', x: 'O movimento cresceu desde a abertura. Equipe animada produz mais. Desanimada, menos.', o: [
      ['Dar o aumento', 'R$ 8 a mais por dia para cada um.', s => { s.salario += 8; animo(s, .1); return 'Aumento dado. A equipe se animou.'; }],
      ['Dar um bônus único', 'R$ 90 por pessoa, agora.', s => { gasta(s, 90 * s.equipe.length); animo(s, .04); return 'Bônus pago.'; }],
      ['Recusar', 'Ninguém gosta de ouvir não.', s => { animo(s, -.12); return 'A equipe ficou desanimada.'; }]] },
    { de: 7, ate: 26, t: 'Abriu um concorrente na rua', x: 'Ele está de promoção esta semana.', o: [
      ['Baixar o preço', 'R$ 0,20 a menos por pão, por 5 dias.', s => { mod(s, 'preco', -.2, 5); mod(s, 'dem', 1.05, 5); return 'Você segurou a clientela no preço.'; }],
      ['Investir em divulgação', 'R$ 250 agora.', s => { gasta(s, 250); mod(s, 'dem', .95, 5); fama(s, .04); return 'A divulgação segurou quase todos.'; }],
      ['Não fazer nada', 'Parte dos clientes vai experimentar o outro.', s => { mod(s, 'dem', .78, 5); return 'Alguns clientes foram para o concorrente.'; }]] },
    { de: 2, ate: 29, t: 'Feira do bairro amanhã', x: 'Se chover, não vende nada.', o: [
      ['Montar uma barraca', 'Custa R$ 260. Rende R$ 640. Sol: 70%', (s, r) => { gasta(s, 260); depois(s, 1, z => r < .7 ? (z.caixa += 640, 'Fez sol: a barraca rendeu R$ 640.') : 'Choveu na feira. Nada vendido.'); return 'Barraca reservada.'; }],
      ['Levar uma mesa', 'Custa R$ 80. Rende R$ 210. Sol: 70%', (s, r) => { gasta(s, 80); depois(s, 1, z => r < .7 ? (z.caixa += 210, 'Fez sol: a mesa rendeu R$ 210.') : 'Choveu na feira. Nada vendido.'); return 'Mesa reservada.'; }],
      ['Não ir', 'Fica só na loja.', () => 'Você ficou na loja.']] },
    { de: 1, ate: 5, t: 'A primeira vistoria sanitária é em 3 dias', x: 'Toda padaria nova passa por ela. Se reprovar, a multa é de R$ 600.', o: [
      ['Instalar tudo o que a norma pede', 'R$ 320. Aprova: 100%', s => { gasta(s, 320); fama(s, .03); depois(s, 3, () => 'A vigilância aprovou a cozinha.'); return 'Pia, telas e lixeiras instaladas.'; }],
      ['Instalar só o básico', 'R$ 100. Aprova: 65%', (s, r) => { gasta(s, 100); depois(s, 3, z => r < .65 ? 'A vigilância aprovou.' : (gasta(z, 600), 'Reprovada: multa de R$ 600.')); return 'Só o básico foi instalado.'; }],
      ['Não instalar nada', 'De graça. Aprova: 30%', (s, r) => { depois(s, 3, z => r < .3 ? 'A vigilância aprovou, por sorte.' : (gasta(z, 600), 'Reprovada: multa de R$ 600.')); return 'Você não se preparou.'; }]] },
    { de: 4, ate: 27, t: 'Uma cliente reclamou na internet', x: 'O pão estava duro, e muita gente viu.', o: [
      ['Pedir desculpa e repor', 'R$ 70 em produtos.', s => { gasta(s, 70); fama(s, .04); return 'A cliente elogiou o atendimento.'; }],
      ['Só responder', 'De graça.', s => { fama(s, -.01); return 'A resposta acalmou um pouco.'; }],
      ['Ignorar', 'De graça.', s => { fama(s, -.07); return 'A reclamação se espalhou.'; }]] },
    { de: 5, ate: 21, t: 'Uma escola quer pão todo dia', x: 'O movimento sobe, mas você precisa dar conta.', o: [
      ['Fechar por 10 dias', 'R$ 200 em caixas. 25% mais procura.', s => { gasta(s, 200); mod(s, 'dem', 1.25, 10); return 'Contrato com a escola fechado.'; }],
      ['Testar por 4 dias', 'R$ 60 em caixas. 25% mais procura.', s => { gasta(s, 60); mod(s, 'dem', 1.25, 4); return 'Teste com a escola começou.'; }],
      ['Recusar', 'Movimento normal.', () => 'A escola procurou outra padaria.']] },
    { de: 4, ate: 14, t: 'A conta de luz vai subir', x: 'As contas da loja vencem a cada 10 dias.', o: [
      ['Isolar o forno', 'R$ 380 agora. Contas R$ 170 menores.', s => { gasta(s, 380); s.contas -= 170; return 'O forno gasta menos energia.'; }],
      ['Ligar o forno menos tempo', 'Contas R$ 60 menores. Produção cai 8%.', s => { s.contas -= 60; s.prod *= .92; return 'O forno passou a ligar menos.'; }],
      ['Pagar mais', 'Contas R$ 90 maiores.', s => { s.contas += 90; return 'A conta de luz subiu.'; }]] },
    { de: 3, ate: 26, t: 'O fornecedor está de promoção', x: 'Lembre: insumo parado estraga em 5 dias.', o: [
      ['Levar 1.200', 'R$ 340 (normal: R$ 480).', s => { insumo(s, 1200, 340); return 'Estoque cheio.'; }],
      ['Levar 600', 'R$ 200 (normal: R$ 270).', s => { insumo(s, 600, 200); return 'Bom desconto no insumo.'; }],
      ['Não levar', 'Guarda o caixa.', () => 'Você deixou a promoção passar.']] },
    { de: 3, ate: 25, t: 'Um influenciador oferece um vídeo', x: 'Se der certo, a procura sobe 60% por 5 dias.', o: [
      ['Pagar pelo vídeo', 'R$ 180. Dá certo: 65%', (s, r) => { gasta(s, 180); depois(s, 1, z => r < .65 ? (mod(z, 'dem', 1.6, 5), 'O vídeo bombou!') : 'O vídeo não deu em nada.'); return 'Vídeo contratado.'; }],
      ['Mandar uma cesta', 'R$ 70. Dá certo: 25%', (s, r) => { gasta(s, 70); depois(s, 1, z => r < .25 ? (mod(z, 'dem', 1.6, 5), 'Ele postou a cesta e bombou!') : 'Ele agradeceu, mas não postou.'); return 'Cesta enviada.'; }],
      ['Não participar', 'Movimento normal.', () => 'Você dispensou o influenciador.']] },
    { de: 5, ate: 30, t: 'Um funcionário ficou doente', x: 'Sem ajuda, a produção de hoje cai 40%.', o: [
      ['Chamar um diarista', 'R$ 90. Produção normal.', s => { gasta(s, 90); return 'O diarista deu conta.'; }],
      ['Dividir o trabalho', 'Produção normal, mas cansa a equipe.', s => { animo(s, -.07); return 'A equipe se desdobrou e cansou.'; }],
      ['Produzir menos', 'A produção de hoje cai 40%.', s => { mod(s, 'cap', .6, 1); return 'Hoje se produziu menos.'; }]] },
    { de: 2, ate: 14, t: 'Os clientes pedem café', x: 'Quem investe cedo tem mais tempo para recuperar.', o: [
      ['Comprar uma máquina', 'R$ 700. Rende R$ 50 por dia.', s => { gasta(s, 700); s.equip += 300; s.extra += 50; return 'O café começou a vender.'; }],
      ['Usar garrafa térmica', 'R$ 90. Rende R$ 12 por dia.', s => { gasta(s, 90); s.extra += 12; return 'O café simples tem saída.'; }],
      ['Não vender café', 'Continua só com pão.', () => 'Sem café por aqui.']] },
    { de: 6, ate: 30, t: 'Encomenda para um casamento', x: 'O pagamento é na festa, daqui a 4 dias.', o: [
      ['Fazer tudo', 'Gasta R$ 450. Recebe R$ 1.150. Paga: 85%. Produção cai 30% por 2 dias.', (s, r) => { gasta(s, 450); mod(s, 'cap', .7, 2); receber(s, 1150, 4, .85, r, 'Casamento'); return 'A equipe está no bolo do casamento.'; }],
      ['Fazer só os doces', 'Gasta R$ 180. Recebe R$ 400. Paga: 85%', (s, r) => { gasta(s, 180); receber(s, 400, 4, .85, r, 'Casamento'); return 'Doces encomendados.'; }],
      ['Recusar', 'Foco na loja.', () => 'Os noivos procuraram outro lugar.']] },
    { de: 3, ate: 15, t: 'Vender por entrega?', x: 'Vale daqui até o fim.', o: [
      ['Entrar num aplicativo', 'R$ 100. 20% mais procura, R$ 0,05 a menos por pão.', s => { gasta(s, 100); s.dem *= 1.2; s.preco -= .05; return 'Pedidos chegando pelo aplicativo.'; }],
      ['Ter entrega própria', 'R$ 550. 15% mais procura.', s => { gasta(s, 550); s.dem *= 1.15; return 'A bicicleta de entrega está na rua.'; }],
      ['Só no balcão', 'Nada muda.', () => 'Quem quiser vem buscar.']] },
    { de: 9, ate: 30, t: 'Clientes pedem para pagar depois', x: 'O acerto é em 7 dias.', o: [
      ['Vender fiado para todos', 'Gasta R$ 220. Recebe R$ 520. Paga: 65%', (s, r) => { gasta(s, 220); fama(s, .03); receber(s, 520, 7, .65, r, 'Fiado'); return 'A caderneta foi aberta.'; }],
      ['Só para quem vem todo dia', 'Gasta R$ 80. Recebe R$ 180. Paga: 90%', (s, r) => { gasta(s, 80); fama(s, .01); receber(s, 180, 7, .9, r, 'Fiado'); return 'Fiado só para os fregueses de sempre.'; }],
      ['Não vender fiado', 'Alguns vão reclamar.', s => { fama(s, -.02); return 'Fiado, só amanhã.'; }]] },
    { de: 3, ate: 28, t: 'Goteira em cima do depósito', x: 'Vem chuva forte. Se molhar, metade do insumo se perde.', o: [
      ['Consertar o telhado', 'R$ 240. Resolve.', s => { gasta(s, 240); return 'Telhado consertado.'; }],
      ['Cobrir com lona', 'R$ 40. Molha: 35%', (s, r) => { gasta(s, 40); if (r < .35) depois(s, 1, molha); return 'Lona colocada.'; }],
      ['Torcer para não chover', 'De graça. Molha: 75%', (s, r) => { if (r < .75) depois(s, 1, molha); return 'Você arriscou.'; }]] },
    { de: 5, ate: 16, t: 'Um curso para a equipe', x: 'O ganho vale até o fim.', o: [
      ['Treinar todo mundo', 'R$ 280. Produção sobe 12%.', s => { gasta(s, 280); s.prod *= 1.12; return 'A equipe ficou mais rápida.'; }],
      ['Treinar uma parte', 'R$ 140. Produção sobe 5%.', s => { gasta(s, 140); s.prod *= 1.05; return 'Parte da equipe ficou mais rápida.'; }],
      ['Agora não', 'Nada muda.', () => 'O curso ficou para depois.']] },
    { de: 4, ate: 24, t: 'A farinha vai subir', x: 'A partir de amanhã, 30% mais cara por 6 dias.', o: [
      ['Estocar 1.200 hoje', 'R$ 480. Estraga em 5 dias.', s => { mod(s, 'farinha', 1.3, 6, 1); insumo(s, 1200, 480); return 'Estoque feito antes da alta.'; }],
      ['Estocar 600 hoje', 'R$ 270. Estraga em 5 dias.', s => { mod(s, 'farinha', 1.3, 6, 1); insumo(s, 600, 270); return 'Um pouco de estoque antes da alta.'; }],
      ['Não estocar', 'Compra depois, no preço novo.', s => { mod(s, 'farinha', 1.3, 6, 1); return 'A farinha subiu.'; }]] },
    { de: 3, ate: 27, t: 'A festa da cidade começa amanhã', x: 'São 3 dias de rua cheia.', o: [
      ['Fazer propaganda', 'R$ 90. 60% mais procura.', s => { gasta(s, 90); mod(s, 'dem', 1.6, 3, 1); return 'Todo mundo vai saber da padaria.'; }],
      ['Pôr uma placa', 'R$ 30. 35% mais procura.', s => { gasta(s, 30); mod(s, 'dem', 1.35, 3, 1); return 'Placa na calçada.'; }],
      ['Não fazer nada', '20% mais procura.', s => { mod(s, 'dem', 1.2, 3, 1); return 'A festa traz algum movimento.'; }]] },
    { de: 6, ate: 18, t: 'O banco oferece um empréstimo', x: 'O dinheiro entra hoje, e a dívida vence em 12 dias.', o: [
      ['Pegar R$ 3.000', 'Paga R$ 3.300.', s => { s.caixa += 3000; pagar(s, 3300, 12, 'Empréstimo'); return 'R$ 3.000 entraram no caixa.'; }],
      ['Pegar R$ 1.500', 'Paga R$ 1.630.', s => { s.caixa += 1500; pagar(s, 1630, 12, 'Empréstimo'); return 'R$ 1.500 entraram no caixa.'; }],
      ['Não pegar', 'Sem dívida nova.', () => 'Você dispensou o banco.']] },
    { de: 4, ate: 26, t: 'O vizinho reclama do barulho', x: 'Se denunciar, a multa é de R$ 600.', o: [
      ['Isolar o som', 'R$ 280. Resolve.', s => { gasta(s, 280); return 'Vizinho satisfeito.'; }],
      ['Abrir mais tarde', '8% menos procura por 10 dias.', s => { mod(s, 'dem', .92, 10); return 'A padaria abre mais tarde.'; }],
      ['Ignorar', 'De graça. Denuncia: 45%', (s, r) => { if (r < .45) depois(s, 3, z => { gasta(z, 600); return 'O vizinho denunciou: multa de R$ 600.'; }); return 'Você ignorou o vizinho.'; }]] },
    { de: 5, ate: 27, t: 'Fazer uma promoção?', x: 'Só compensa se houver equipe e insumo.', o: [
      ['Desconto grande', '50% mais procura e R$ 0,15 a menos por pão, por 4 dias.', s => { mod(s, 'dem', 1.5, 4); mod(s, 'preco', -.15, 4); fama(s, .03); return 'Promoção na vitrine.'; }],
      ['Desconto pequeno', '20% mais procura e R$ 0,08 a menos por pão, por 4 dias.', s => { mod(s, 'dem', 1.2, 4); mod(s, 'preco', -.08, 4); fama(s, .01); return 'Promoção leve na vitrine.'; }],
      ['Manter o preço', 'Nada muda.', () => 'Preço mantido.']] },
    { de: 2, ate: 14, t: 'Embalagem com a sua marca', x: 'Quem vê a sacola na rua lembra da padaria.', o: [
      ['Sacola de papel', 'R$ 150. Melhora bem a fama.', s => { gasta(s, 150); fama(s, .07); return 'As sacolas estão pela cidade.'; }],
      ['Adesivo', 'R$ 60. Melhora um pouco a fama.', s => { gasta(s, 60); fama(s, .02); return 'Adesivos nos pacotes.'; }],
      ['Embalagem comum', 'Nada muda.', () => 'Embalagem comum mesmo.']] },
    { de: 11, ate: 28, t: 'O concorrente quer um funcionário seu', x: 'Você pode tentar segurar.', o: [
      ['Cobrir a oferta', 'R$ 220 agora. Ele fica.', s => { gasta(s, 220); return 'O funcionário ficou.'; }],
      ['Conversar', 'De graça. Ele responde amanhã. Fica: 55%', (s, r) => { depois(s, 1, z => { if (r < .55) return 'A conversa bastou: o funcionário ficou.'; z.equipe.shift(); return 'O funcionário foi para o concorrente.'; }); return 'Ele vai responder amanhã.'; }],
      ['Deixar ir', 'Você perde uma pessoa.', s => { s.equipe.shift(); return 'Um funcionário saiu.'; }]] },
    { de: 4, ate: 30, t: 'O que fazer com insumo que sobra?', x: 'Dá para aproveitar 150 do estoque.', o: [
      ['Doar para um abrigo', 'Usa 150 do estoque. Melhora a fama.', s => { tira(s, 150); fama(s, .05); return 'A doação foi bem recebida.'; }],
      ['Fazer torradas', 'Usa 150 do estoque. Rende R$ 160.', s => { const q = tira(s, 150); s.caixa += Math.round(q * 1.07); return 'As torradas venderam.'; }],
      ['Não mexer', 'O estoque fica como está.', () => 'Estoque intacto.']] },
    { de: 6, ate: 30, t: 'Uma empresa quer café da manhã', x: 'Você escolhe como receber.', o: [
      ['Receber depois, valor cheio', 'Gasta R$ 300. Recebe R$ 780 em 10 dias. Paga: 80%', (s, r) => { gasta(s, 300); receber(s, 780, 10, .8, r, 'Empresa'); return 'Café da manhã entregue.'; }],
      ['Receber hoje, com desconto', 'Gasta R$ 300. Recebe R$ 500 agora.', s => { s.caixa += 200; return 'Café entregue e pago.'; }],
      ['Recusar', 'Foco na loja.', () => 'A empresa chamou outro.']] },
    { de: 1, ate: 4, t: 'Pouca gente nota a padaria', x: 'Ela é nova na rua e ainda não tem letreiro.', o: [
      ['Letreiro iluminado', 'R$ 550. Melhora muito a fama.', s => { gasta(s, 550); s.equip += 200; fama(s, .11); return 'O letreiro chama atenção até de noite.'; }],
      ['Pintar o nome na parede', 'R$ 170. Melhora a fama.', s => { gasta(s, 170); fama(s, .04); return 'O nome da padaria está na parede.'; }],
      ['Ficar sem letreiro', 'A fama cai um pouco.', s => { fama(s, -.03); return 'Muita gente continua passando direto.'; }]] },
    { de: 4, ate: 30, t: 'Um pedido de última hora', x: 'Uma festa precisa de 150 pães hoje, pagando o dobro.', o: [
      ['Atender', 'Usa 150 do estoque. Rende R$ 3 por pão.', s => { const q = tira(s, 150); s.caixa += q * 3; mod(s, 'cap', .7, 1); return q ? `Você vendeu ${q} pães para a festa.` : 'Sem insumo, não deu para atender.'; }],
      ['Atender metade', 'Usa 75 do estoque. Rende R$ 3 por pão.', s => { const q = tira(s, 75); s.caixa += q * 3; mod(s, 'cap', .85, 1); return q ? `Você vendeu ${q} pães para a festa.` : 'Sem insumo, não deu para atender.'; }],
      ['Recusar', 'Prioriza quem está na fila.', () => 'A festa se virou de outro jeito.']] },
  ];
  SIT.at(-1).o[0][1] += ' A produção da loja cai 30% hoje.'; SIT.at(-1).o[1][1] += ' A produção da loja cai 15% hoje.';

  function tira(s, q) { // usa primeiro o que vence antes
    let falta = q; s.insumo.sort((a, b) => a.ate - b.ate);
    for (const l of s.insumo) { const u = Math.min(l.q, falta); l.q -= u; falta -= u; }
    s.insumo = s.insumo.filter(l => l.q > 0); return q - falta;
  }
  function molha(z) { const q = estoque(z); z.rel.perdido += z.insumo.reduce((a, l) => a + l.q * l.u, 0) / 2; z.insumo.forEach(l => { l.q = Math.floor(l.q / 2); }); return `Choveu dentro: você perdeu ${q - estoque(z)} de insumo.`; }

  function roteiro(sem) {
    // Cada situação só aparece na janela de dias em que faz sentido (de..ate).
    const r = rng(sem + '/roteiro'), falta = [...SIT], out = [];
    for (let d = 1; d <= DIAS; d++) {
      if (d === 8) { out.push(RUMO); continue; }
      let pode = falta.filter(e => e.de <= d);
      // se um prazo está apertado, sorteia só entre as situações desse prazo
      for (let p = d; p < DIAS; p++) {
        const grupo = falta.filter(e => e.ate <= p), vagas = p - d + 1 - (d < 8 && p >= 8 ? 1 : 0), g = grupo.filter(e => e.de <= d);
        if (g.length && grupo.length >= vagas) { pode = g; break; }
      }
      const e = pode[Math.floor(r() * pode.length)]; falta.splice(falta.indexOf(e), 1); out.push(e);
    }
    return out;
  }
  function novo(sem) {
    return { sem, rot: roteiro(sem), dia: 1, caixa: 5400, insumo: [{ q: 600, u: .5, ate: 1 + VALIDADE }], equipe: [-9, -9, -9], salario: 60, devido: 0, contas: 500,
      fornos: 1, equip: 4300, preco: 1.9, dem: 1, prod: 1, fama: 1, animo: 1, extra: 0, rumo: null, mods: [], fila: [], receber: [], pagar: [], quebrou: 0,
      hist: [10000], rel: { equipe: 0, insumo: 0, vencido: 0, perdido: 0, juros: 0, calote: 0, vendidos: 0, salarios: 0 }, ult: null };
  }
  const fator = (s, k, soma) => s.mods.filter(m => m.k === k && s.dia >= m.de && s.dia <= m.ate).reduce((a, m) => soma ? a + m.x : a * m.x, soma ? 0 : 1);
  const estoque = s => s.insumo.reduce((a, l) => a + l.q, 0);
  const semana = [1.2, .95, .95, 1, 1.05, 1.15, 1.3];
  function procura(s) {
    const ruido = .9 + rng(s.sem + '/dem/' + s.dia)() * .2;
    return Math.round(230 * (1 + s.dia * .012) * semana[s.dia % 7] * ruido * s.fama * s.dem * fator(s, 'dem') * ({ art: .76, vol: 1.38 }[s.rumo] || 1));
  }
  function capacidade(s) {
    const n = s.equipe.reduce((a, d) => a + (s.dia - d >= 3 ? 100 : 50), 0) * ({ art: .85 }[s.rumo] || 1);
    return Math.round(Math.min(n * s.animo * s.prod, s.fornos * 400) * fator(s, 'cap'));
  }
  const preco = s => Math.round(((s.preco + fator(s, 'preco', true)) * ({ art: 1.25, vol: .94 }[s.rumo] || 1)) * 100) / 100;
  const lote = (s, i) => ({ q: LOTES[i].q, v: Math.round(LOTES[i].v * fator(s, 'farinha') * (s.rumo === 'vol' ? .85 : 1)) });
  function partes(s) {
    const aReceber = s.receber.reduce((a, x) => a + x.v * x.p, 0);
    const dividas = s.devido + s.pagar.reduce((a, x) => a + x.v, 0) + Math.max(0, -s.caixa);
    return { caixa: Math.max(0, s.caixa), estoque: s.insumo.reduce((a, l) => a + l.q * l.u, 0), equip: s.equip, aReceber, dividas };
  }
  const valor = s => { const p = partes(s); return Math.round(p.caixa + p.estoque + p.equip + p.aReceber - p.dividas); };

  // Decisão vinda da rede não é confiável: tudo é limitado aqui.
  const num = (v, max) => Math.max(0, Math.min(max, Math.floor(+v || 0)));
  const limpa = d => { const b = Array.isArray(d?.b) ? d.b : []; return { o: num(d?.o ?? 2, 2), c: num(d?.c, 3), x: num(d?.x, 9), b: [num(b[0], 5), num(b[1], 5), num(b[2], 5)] }; };

  // Joga um dia. Cada movimento do caixa vira uma linha do extrato, e a soma fecha exata.
  // previa: a opção pode estar vazia, e pagamento incerto de cliente fica fora da conta.
  function joga(s, d, previa) {
    if (s.quebrou || s.dia > DIAS) return s;
    const semOpcao = previa && d.o == null; d = limpa(d);
    const antes = s.hist.at(-1), msgs = [], ext = [], ini = s.caixa; let marca = s.caixa;
    // c = nome curto (conta na tela), t = nome completo (extrato)
    const linha = (c, t) => { const v = Math.round(s.caixa - marca); s.caixa = marca + v; if (v) ext.push({ c, t, v }); marca = s.caixa; return v; };
    const vez = s.fila.filter(x => x.d === s.dia); s.fila = s.fila.filter(x => x.d !== s.dia);
    const novas = vez.map(x => { const m = x.f(s); if (!linha('novidade', m)) msgs.push(m); return m; });
    const r = rng(s.sem + '/sorte/' + s.dia)(), op = s.rot[s.dia - 1].o[d.o];
    if (!semOpcao) { msgs.push(op[2](s, r)); linha('sua escolha', op[0]); }
    const sai = Math.min(d.x, s.equipe.length);
    for (let i = 0; i < sai; i++) { s.equipe.pop(); s.caixa -= 300; animo(s, -.06); } linha('demissão', `Demitir ${sai}`);
    for (let i = 0; i < d.c; i++) { s.equipe.push(s.dia); s.caixa -= 150; } linha('contratação', `Contratar ${d.c}`);
    if (d.c) msgs.push('Nos 3 primeiros dias, cada novato faz metade dos pães.');
    let comprou = 0; d.b.forEach((n, i) => { for (let k = 0; k < n; k++) { const l = lote(s, i); insumo(s, l.q, l.v); comprou += l.q; } });
    linha('insumo', `Insumo para ${comprou.toLocaleString('pt-BR')} pães`);
    const dem = procura(s), cap = capacidade(s), est = estoque(s), vend = Math.min(dem, cap, est), pr = preco(s);
    tira(s, vend); s.caixa += vend * pr; linha('vendas', `${vend} pães a R$\u00a0${pr.toFixed(2).replace('.', ',')}`);
    s.caixa += s.extra; linha('café', 'Café');
    const falta = dem - vend, motivo = !falta ? '' : est <= cap ? 'insumo' : 'equipe';
    if (motivo) s.rel[motivo] += falta; s.rel.vendidos += vend;
    fama(s, falta > dem * .15 ? -.012 : falta ? 0 : .01); animo(s, (1 - s.animo) * .06);
    const talvez = [];
    for (const x of s.receber.filter(x => x.d === s.dia)) {
      if (previa) talvez.push(x);
      else if (x.ok) { s.caixa += x.v; linha('recebido', `${x.quem} pagou`); }
      else { s.rel.calote += x.v; msgs.push(`${x.quem} não pagou os ${brl(x.v)}.`); }
    }
    for (const x of s.pagar.filter(x => x.d === s.dia)) { s.caixa -= x.v; linha(x.quem.toLowerCase(), x.quem); }
    s.receber = s.receber.filter(x => x.d > s.dia); s.pagar = s.pagar.filter(x => x.d > s.dia);
    s.devido += s.salario * s.equipe.length; s.rel.salarios += s.salario * s.equipe.length;
    if (s.dia % 7 === 0) { s.caixa -= s.devido; linha('salários', 'Salários da semana'); s.devido = 0; }
    if (s.dia % 10 === 0) { s.caixa -= s.contas; linha('aluguel', 'Aluguel e contas'); }
    const v = s.insumo.filter(l => l.ate <= s.dia), vq = v.reduce((t, l) => t + l.q, 0);
    if (vq) { s.rel.vencido += v.reduce((t, l) => t + l.q * l.u, 0); s.insumo = s.insumo.filter(l => l.ate > s.dia); msgs.push(`Insumo para ${vq} pães estragou.`); }
    if (s.caixa < 0) { s.caixa += s.caixa * .02; s.rel.juros -= linha('juros', 'Juros do caixa negativo'); }
    s.equip = Math.max(0, s.equip - 15 * s.fornos);
    if (s.caixa < LIMITE) { s.quebrou = s.dia; msgs.push('A dívida passou do limite. A padaria fechou.'); }
    s.hist.push(valor(s)); s.ult = { dia: s.dia, op: op[0], msgs, novas, ext, ini, fim: s.caixa, talvez, estraga: vq, dem, cap, est, vend, falta, motivo, var: s.hist.at(-1) - antes };
    s.dia++; return s;
  }
  // Contas que ainda vão vencer, da mais próxima para a mais distante.
  function vencem(s) {
    const L = [], d7 = Math.ceil(s.dia / 7) * 7, d10 = Math.ceil(s.dia / 10) * 10;
    if (d7 <= DIAS) L.push({ d: d7, t: 'salários', v: s.devido + s.salario * s.equipe.length * (d7 - s.dia + 1) });
    L.push({ d: d10, t: 'aluguel', v: s.contas });
    for (const x of s.pagar) if (x.d <= DIAS) L.push({ d: x.d, t: x.quem.toLowerCase(), v: x.v });
    return L.sort((a, b) => a.d - b.d);
  }
  const refaz = (sem, log) => { const s = novo(sem); for (const d of log.slice(0, DIAS)) joga(s, d); return s; };
  g.Motor = { DIAS, LIMITE, brl, novo, joga, vencem, refaz, valor, partes, procura, capacidade, estoque, preco, lote, limpa, rng, SIT, RUMO };
})(globalThis);
