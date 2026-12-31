# escola curta: duas aulas e prova de quatro perguntas. As outras aulas viram extras, abertas para quem quiser.
# Os números das fases não mudam (0 e 1 = aulas, 2 e 3 = extras, 4 = prova), para não mexer no progresso salvo.
import re
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
def entre(a,b,novo):
    global t;i=t.index(a);j=t.index(b,i);assert t.count(a)==1,a;t=t[:i]+novo+t[j:]
r('VERP=49','VERP=52')
# lista das fases
r("nome:'Magias e dados',d:'Qual elemento vence qual, e como lançar.'","nome:'Magias e dados',d:'Qual elemento vence qual, e como lançar.'")
r("nome:'Mercado e manto',d:'Comprar, montar o ataque e a defesa.'","nome:'Mercado',d:'Comprar e ficar mais forte.'")
r("{t:'licao',k:0,l:2,","{t:'licao',x:1,k:0,l:2,");r("{t:'licao',k:0,l:3,","{t:'licao',x:1,k:0,l:3,")
r("d:'Dez perguntas sobre as aulas. Com nota 7 ou mais, você é aprovado. Com menos, repete de ano.'","d:'Quatro perguntas sobre as duas aulas. Se errar, você refaz só o que errou.'")
# extras: sempre abertas, nunca contam no caminho
r("aberta=i=>i<=H.f||","pulaX=i=>{while(FASES[i]?.x)i++;return i},aberta=i=>!!FASES[i].x||i<=H.f||")
r("venceF=i=>{const f=FASES[i];if(feita(i)","venceF=i=>{const f=FASES[i];if(f.x||feita(i)")
r("else H.f=i+1;if(f.id)","else H.f=pulaX(i+1);if(f.id)")
r("const f=convF(o),CI=","const f=pulaX(convF(o)),CI=");r("H.rep=o.rep;","H.rep=0;")
r("H={f:o?.f||0,","H={f:pulaX(o?.f||0),");r("...(o?.rep?{rep:o.rep}:{}),","")
r("p=FASES[i+1];return f.t==='vila'","q=pulaX(i+1),p=FASES[q];return f.t==='vila'");r("i+1<H.f?''","q<H.f?''")
r("x.f<LIC?`Aula ${Math.min(LIC,x.f+1)}`","x.f<LIC?x.f<2?`Aula ${x.f+1}`:'Prova'")
# mapa: só as duas aulas e a prova, com a segunda aula no meio do caminho
r("const nos=FASES.map((f,n)=>{const ab","const nos=FASES.map((f,n)=>{if(f.x)return'';const ab")
r("[55.7, 99.59], [77.7, 99.21]","[77.7, 99.21], [77.7, 99.21]")
r("class=\"${aberta(n)?'on':''}\" d=","class=\"${(n===2?H.f>0:n===3?H.f>3:aberta(n))?'on':''}\" d=")
r("function mapa(sel){","function mapa(sel){if(FASES[sel]?.x)return escolaJ();")
r("?`Termine a aula ${FASES[i-1].l+1}`","?`Termine a aula ${FASES[i-1].x?2:FASES[i-1].l+1}`")
r("fig2('mestre',f.l>1)","fig2('mestre',f.l>0)",2);r("fig2('prof_festa',f.l>1)","fig2('prof_festa')")
r("""${g?'<button class="go" data-a="mapa">Ver o mapa</button>'""","""${g?f.x?'<button class="go" data-a="escola">Voltar à escola</button>':'<button class="go" data-a="mapa">Ver o mapa</button>'""")
# escola: aulas em cima, extras embaixo
r("${FASES.slice(0,LIC).map((f,i)=>{const ab=i<=H.f","${FASES.slice(0,LIC).map((f,i)=>{if(f.x)return'';const ab=i<=H.f")
i=t.index("function escolaJ()");j=t.index("</ul></div></div>${topC('cidade','Escola de Magia')}",i)
t=t[:j]+"</ul><h3>Aulas extras</h3><ul class=\"cacl aul\">${AULX.map(([l,n,d])=>`<li><img src=\"arte/${fig2('mestre',l<4)}.webp\" alt=\"\"><span><b>${n}</b><small>${d}</small></span><button class=\"go leve2\" data-aula=\"${l}\">Ver</button></li>`).join('')}"+t[j:]
r("function escolaJ(){","const AULX=[[4,'Manto e poção','Aguentar os golpes e se curar.'],[2,'Carga e escudos','O ataque carregado e os três escudos.'],[3,'Monstros e classe','Caçar, montar o cajado e virar classe.']];\nfunction escolaJ(){")
r("if(b.dataset.fase!==undefined){","if(b.dataset.aula){toca('toque');licao(2,+b.dataset.aula);return}if(b.dataset.fase!==undefined){")
entre("async function licao(i){","await AULA[f.l]();fimH(true)}","""async function licao(i,l=FASES[i].l){const f=FASES[i];gemeo=l>0&&l<4?1:0;if(!await abreArena({luta:0,pal:3,fs:i,fig:4,riv:{nome:'Aprendiz',n:0},tut:{},rod:1}))return;E.ele.ouro=0;E.ele.vida=E.ele.max=300;E.bar=M.baralho();pinta();vidas();$('passos').innerHTML=`<li aria-current="step" style="grid-column:1/-1">${f.x?AULX.find(x=>x[0]===l)[1]:`Aula ${l+1}: ${f.nome}`}</li>`;go('Preste atenção',false);""")
r("await AULA[f.l]();fimH(true)}","await AULA[l]();fimH(true)}")
# aula 1: menos conversa
r("Sou o professor ${PROF[0]}. Esta é a Escola de Magia. Num duelo, vence quem zerar a vida do outro.","Sou o professor ${PROF[0]}. Num duelo, vence quem zerar a vida do outro.")
r("São três dados, os mesmos para os dois. O número é a força do seu golpe.","São três dados. O número é a força do seu golpe.")
r("Só hoje você vê as magias dele, em cima dos dados. No primeiro ele lança <b class=\"e1\">Fogo</b>. Lance a que vence Fogo.","A magia dele está em cima do dado: <b class=\"e1\">Fogo</b>. Lance a que vence Fogo.")
r("No segundo ele lança <b class=\"e2\">Ar</b>. Qual vence Ar?","Agora <b class=\"e2\">Ar</b>. Qual vence Ar?")
r("E no terceiro, <b class=\"e3\">Terra</b>. Qual vence Terra?","E <b class=\"e3\">Terra</b>. Qual vence Terra?")
r("Três vitórias. Quem vence no elemento soma 25 no golpe. Quem perde bate 25 a menos, e pode não tirar nada.","Três vitórias. Quem vence no elemento bate bem mais forte.")
r("Num duelo de verdade você não vê as magias dele. Mas olhe a cor em volta do cajado: é o elemento em que ele mais investe.","Num duelo de verdade a magia dele fica escondida. A pista é a cor em volta do cajado.")
r("A dele é de <b class=\"e1\">Fogo</b>. Ele deve lançar Fogo em quase todos. Escolha as suas três.","A dele é de <b class=\"e1\">Fogo</b>. Escolha as suas três magias.")
r("Toque em um dado se quiser trocar. Depois, lance.","Agora lance.")
r("await fala('É assim que se duela: descobrir o que ele vai lançar e responder com o elemento que vence.')}","await fala(`É assim que se duela. A próxima aula é com o meu irmão, o professor ${PROF[1]}.`,{pose:'festa'})}")
# aula 2: só o mercado
i=t.index(" async()=>{const A=E.eu,B=E.ele;A.ouro=35;");j=t.index(" async()=>{const A=E.eu,B=E.ele;A.atk[0]=4;",i)
t=t[:i]+""" async()=>{const A=E.eu,B=E.ele;A.ouro=35;pinta();vidas();E.tut.cs=[{ops:[[1,4],[2,3]],v:20},{mina:5,v:15},{escudo:true,v:10}];M.VIT='primo';let p=oferta();await ate(()=>app.querySelector('.merc'));
  await fala(`Sou o professor ${PROF[1]}. Este é o mercado. Toda rodada você gasta o seu ouro aqui.`);
  await faz('Compre cristais de <b class="e1">Fogo</b>: segure o dedo na carta até encher.','.merc [data-p="00"]',()=>A.solto[1]>0);
  {let ok=0;p.then(()=>ok=1);await faz('Comprado. Siga em frente.','.pe .go',()=>ok)}await p;
  p=montar();await ate(()=>app.querySelector('.reparte'));
  await faz('Cristal no ataque deixa o golpe mais forte. Ponha tudo no <b>ataque</b>.','.reparte [data-p=ta]',()=>!A.solto.some(v=>v));{let ok=0;p.then(()=>ok=1);await faz('Vamos testar.','.pe .go',()=>ok)}
  await luta([5,4,3],[2,3,1],{v:true});await magia(0,1,'Ele lança <b class="e2">Ar</b>. O seu Fogo vence, e agora está mais forte.','Quem vence Ar é o Fogo.');await magia(1,2,'Agora <b class="e3">Terra</b>. Qual vence?','Quem vence Terra é o Ar.');await magia(2,0,'E <b class="e1">Fogo</b>. Qual vence?','Quem vence Fogo é a Água.');await lanca();
  await fala('Você já sabe o bastante para jogar. Falta só uma <b>prova</b> curta, de quatro perguntas.',{pose:'festa',bt:'Terminar'})},
"""+t[j:]
r("Sou o professor ${PROF[1]}. Vamos ver como guardar a força","Vamos ver como guardar a força")
r("As aulas acabaram. Agora falta a <b>prova</b>. Com nota 7 você é aprovado. Com menos, repete de ano.","Agora você já conhece as criaturas, os cajados, as classes e o dragão.")
# extra: manto e poção, que saíram da segunda aula
r("{bt:'Terminar'})}];\nasync function licao","""{bt:'Terminar'})},
 async()=>{const A=E.eu,B=E.ele;A.solto=[0,7,0,0];A.pocoes=[M.CURA1];pinta();vidas();let p=montar();await ate(()=>app.querySelector('.reparte'));await fala('Cristal no <b>ataque</b> aumenta o dano. Cristal no <b>manto</b> dá mais vida e um poder.');
  await faz('Ponha metade em cada um.','.reparte [data-p=tx]',()=>!A.solto.some(v=>v));A.def[1]=Math.max(A.def[1],M.MLV[0]);M.vigia(A);A.mm=1;pinta();vidas();await fala('Agora você tem um manto de Fogo. Cada golpe que você leva acende uma marca, e já há uma acesa. Na segunda, ele solta o poder sozinho.');
  {let ok=0;p.then(()=>ok=1);await faz('Vamos testar.','.pe .go',()=>ok)}B.atk[1]=6;B.va[1]=6;
  await luta([4],[1],{v:true});await magia(0,1,'Ele lança <b class="e1">Fogo</b>. Lance Fogo também e veja o manto trabalhar.','Desta vez é Fogo contra Fogo.',{luz:'.mag[data-e="1"]'});await lanca('Lance.');
  await fala('O manto de Fogo explodiu nele. O de Água cura, o de Terra enfraquece os golpes dele e o de Ar faz o seu golpe bater duas vezes.',{pose:'festa'});A.vida=Math.min(A.vida,A.max-60);
  await luta([5],[1]);await faz('Você está ferido. Beba a poção: não gasta a sua jogada. É uma por rodada.','.extra [data-c=pocao]',()=>!A.pocoes.length);await magia(0,0,'Agora a magia que vence <b class="e1">Fogo</b>.','Quem vence Fogo é a Água.');await lanca('Lance.');
  await fala('É isso: o manto trabalha sozinho, e a poção é você quem decide a hora.',{bt:'Terminar'})}];
async function licao""")
r("/* as quatro lições usam","/* as aulas usam")
r("else if(a==='capa')capa();","else if(a==='capa')capa();else if(a==='escola'&&app.querySelector('.fim')){toca('toque');escolaJ()}")
# o alvo cai no fim da aula, no golpe do aluno
r("if(E.tut){for(const X of[E.eu,E.ele])X.vida=Math.max(X.vida,30);","if(E.tut){E.eu.vida=Math.max(E.eu.vida,30);if(!E.tut.mata)E.ele.vida=Math.max(E.ele.vida,30);")
r("const AULA=[","""const alvo=v=>{E.ele.vida=E.ele.max=v;E.tut.mata=true},
 tomba=async()=>{const e=Math.max(0,forte(E.eu));msg('<b>Você venceu o duelo</b>');toca('ganhou');queda('ele',e);await T(2600)};
const AULA=[""")
r("B.vida=B.max=160;await luta([6,2,4],[1,1,0]);","alvo(80);await luta([6,2,4],[1,1,1]);")
r("await lanca('Agora lance.');\n  await fala(`É assim que se duela. A próxima","""await lanca('Agora lance.');
  if(B.vida){await fala('Ele ainda está de pé. Vamos terminar juntos: a cor dele é de <b class="e1">Fogo</b>.');await luta([5,4,6],[1,1,1]);await magia(0,0,'Qual magia vence <b class="e1">Fogo</b>?','Quem vence Fogo é a Água.');await magia(1,0,'De novo.','Quem vence Fogo é a Água.');await magia(2,0,'E a última.','Quem vence Fogo é a Água.');await lanca('Agora termine o duelo.')}
  await tomba();await fala(`Você venceu o seu primeiro duelo. A próxima""")
r("await luta([5,4,3],[2,3,1],{v:true});","alvo(85);await luta([5,4,3],[2,3,1],{v:true});")
r("  await fala('Você já sabe o bastante para jogar.","  await tomba();await fala('Mais um duelo vencido. Você já sabe o bastante para jogar.")
r("A.vida=Math.min(A.vida,A.max-60);\n  await luta([5],[1]);await faz('Você está ferido. Beba a poção: não","A.vida=Math.min(A.vida,A.max-60);alvo(25);\n  await luta([5],[1]);await faz('Você está ferido. Beba a poção: não")
r("  await fala('É isso: o manto","  await tomba();await fala('Duelo vencido. O manto")
# quem perde é derrubado de verdade na cena: perde as forças, a magia o cobre e ele some na luz. Vale para aulas e lutas
r("parte(e,x,y,14,90);faisca(x,y,COR[e],60,13);$(q).style.cssText='transition:all .7s;transform:translateY(110px) rotate(14deg);opacity:0';treme(1);if(E.fs!=null)return fimH","queda(q,e);if(E.fs!=null)return fimH")
r("async function cai(q){",open('/tmp/claude-0/s/806285010649/scratchpad/queda.js.txt').read()+"async function cai(q){")
r("async function abreArena(","async function abreArena(...z){if(usaGL())for(const q of['eu','ele'])Cena.desloca(q,0,0,1);return abreArena2(...z)}\nasync function abreArena2(")
r("calmo?0:med?1100:850)","calmo?0:f.t==='licao'?850:g?2500:1300)");r("focus()},calmo?0:950)}\nasync function lutar","focus()},calmo?0:g?2500:1300)}\nasync function lutar")
r("b.textContent=`Esperando ${n}`;const S=SALA;await troca('outra');if(SALA===S)comecaP()}},calmo?0:950)","b.textContent=`Esperando ${n}`;const S=SALA;await troca('outra');if(SALA===S)comecaP()}},calmo?0:g?2500:1300)")
# aula do mercado: o cristal comprado é usado em dois golpes, e no terceiro o professor explica por que o número maior do botão não é o maior golpe
r("""await luta([5,4,3],[2,3,1],{v:true});await magia(0,1,'Ele lança <b class="e2">Ar</b>. O seu Fogo vence, e agora está mais forte.','Quem vence Ar é o Fogo.');await magia(1,2,'Agora <b class="e3">Terra</b>. Qual vence?','Quem vence Terra é o Ar.');await magia(2,0,'E <b class="e1">Fogo</b>. Qual vence?','Quem vence Fogo é a Água.');""",
"""await luta([5,4,3],[2,2,3],{v:true});await magia(0,1,'Ele lança <b class="e2">Ar</b>. O seu Fogo vence, e agora está mais forte.','Quem vence Ar é o Fogo.');await magia(1,1,'<b class="e2">Ar</b> de novo. Use outra vez o seu cristal.','Quem vence Ar é o Fogo.');
  await fala(`Agora é <b class="e3">Terra</b>. O número do Fogo é maior, mas ele não vence Terra. Vencer no elemento soma <b>${M.VEL}</b> no golpe.`);await magia(2,2,'Então qual magia tira mais vida dele?','Quem vence Terra é o Ar.');""")
# roda com o 25 de vantagem, e a aula 1 começa com um dado só
r("""<b class="e${e}">${M.NOME[e]}</b><small>vence</small><b class="e${b}">${M.NOME[b]}</b>`;""","""<span><b class="e${e}">${M.NOME[e]}</b> <small>vence</small> <b class="e${b}">${M.NOME[b]}</b></span><em>+${M.VEL}</em><small>de dano</small>`;""")
r(".meio small{font:600 15px/1.1 Barlow,sans-serif;color:#cfe0db}",".meio small{font:600 15px/1.1 Barlow,sans-serif;color:#cfe0db}.ciclo2 .meio{inset:39% 24% 29%;font-size:clamp(17px,5vw,22px);line-height:1;row-gap:3px}.ciclo2 .meio span{white-space:nowrap;display:flex;gap:.22em;align-items:baseline}.ciclo2 .meio b{line-height:1.02;display:inline-block}.ciclo2 .meio small{font-size:12.5px;line-height:1}.meio em{font:700 2.3em/1.05 Teko,sans-serif;color:#ffd663;animation:palavra .3s}")
r("await fala('Decorou? A seta sempre aponta para quem perde. E o jogo lembra você, embaixo do nome de cada magia.',","await fala(`Quem vence no elemento bate com <b>${M.VEL} a mais</b>. Quem perde, com <b>${M.VEL} a menos</b>.`,")
r("""  await luta([5,3,4],[1,2,3],{v:true});await fala('São três dados. O número é a força do seu golpe.');await roda();
  await magia(0,0,'A magia dele está em cima do dado: <b class="e1">Fogo</b>. Lance a que vence Fogo.','Quem vence Fogo é a Água.');
  await magia(1,1,'Agora <b class="e2">Ar</b>. Qual vence Ar?','Quem vence Ar é o Fogo.');""",
"""  await luta([5],[1],{v:true});await fala('Este é o seu dado. O número é a força do golpe.');await fala('Em cima está a magia que ele vai lançar: <b class="e1">Fogo</b>. Você responde com uma das quatro.');
  await faz('Primeiro, responda igual. Toque em <b class="e1">Fogo</b>.','.mag[data-e="1"]',()=>E.meu[0]!==null);await lanca('Agora lance.');
  await fala('Fogo contra Fogo ninguém vence, e o golpe sai fraco. Veja como é que se vence.');await luta([5],[1],{v:true});await roda();
  await magia(0,0,'O mesmo dado, a mesma magia dele. Lance a que vence <b class="e1">Fogo</b>.','Quem vence Fogo é a Água.');await lanca('Agora lance.');
  await fala(`Mesmo dado, outro resultado: são os ${M.VEL} de vantagem.`,{pose:'festa'});
  A.xp=B.xp=0;await luta([5,3,4],[1,2,3],{v:true});await fala('No duelo são três dados por rodada, com uma magia para cada um.');
  await magia(0,0,'Ele lança <b class="e1">Fogo</b>. Qual vence?','Quem vence Fogo é a Água.');
  await magia(1,1,'Agora <b class="e2">Ar</b>. Qual vence Ar?','Quem vence Ar é o Fogo.');""")
r("await fala('Três vitórias. Quem vence no elemento bate bem mais forte.',{pose:'festa'});","await fala('Três vitórias. Agora vamos terminar o duelo.',{pose:'festa'});")
r("""'Ele lança <b class="e1">Fogo</b>. Lance Fogo também e veja o manto trabalhar.','Desta vez é Fogo contra Fogo.',{luz""","""'Ele lança <b class="e1">Fogo</b>. O manto só desperta se você levar um golpe. Só desta vez, responda com Fogo.','Desta vez é Fogo contra Fogo.',{leva:1,luz""")
# prova
r("/* prova: dez perguntas tiradas das quatro aulas. Nota 7 aprova; menos que isso volta para a primeira aula */","/* prova: duas perguntas de cada aula. Três certas aprovam; com menos, a pessoa revê a aula e refaz só o que errou */")
r("{l:0,p:'O que acontece com quem vence no elemento?',o:['Soma 25 no golpe','Ganha uma carga','Ganha ouro'],x:'Quem vence soma 25 no golpe. Quem perde bate 25 a menos.'}","{l:0,p:'O que acontece com quem vence no elemento?',o:['Bate mais forte','Ganha ouro','Joga de novo'],x:'Quem vence no elemento bate bem mais forte.'}")
r("p:'Onde você vê em qual elemento ele mais investe?'","p:'Onde está a pista da magia que ele vai lançar?'")
i=t.index(" {l:1,p:'Onde você põe o cristal");j=t.index("/* prova",0) if False else t.index("async function prova(i)",i)
t=t[:i]+""" {l:1,p:'Onde você põe o cristal para bater mais forte?',o:['No ataque','Na bag','Nos dados'],x:'No ataque. Cada cristal ali aumenta o dano.'},
 {l:1,p:'Como se compra uma carta?',o:['Segurando o dedo nela','Com um toque rápido'],x:'Segure o dedo até encher. O toque rápido só mostra o que ela faz.'},
 {l:1,p:'Para que serve o ouro?',o:['Comprar no mercado','Lançar magia','Ganhar vida'],x:'O ouro é para comprar no mercado, a cada rodada.'}]};
let REFAZ=null; // o que ficou para refazer: perguntas erradas e quantas já estavam certas
"""+t[j:]
r("pega=[0,1,2,3].flatMap(l=>sorteia(q.filter(x=>x.l===l)).slice(0,2)),resto=[[0,1],[2,3]].map(z=>sorteia(q.filter(x=>z.includes(x.l)&&!pega.includes(x)))[0]),ps=[...pega,...resto].sort((a,b)=>a.l-b.l);let nota=0;","rf=REFAZ,ps=rf?rf.q:[q[0],sorteia(q.filter(x=>!x.l&&!x.el))[0],...sorteia(q.filter(x=>x.l)).slice(0,2)],NT=4;REFAZ=null;let nota=rf?rf.n:0;const erq=[];")
r("await fala('São dez perguntas, metade minhas e metade do meu irmão. Desta vez ninguém ajuda. A nota para passar é 7.',{bt:'Começar'});","await fala(rf?ps.length>1?`Agora só as ${ps.length} que faltaram.`:'Agora só a que faltou.':'São quatro perguntas, duas minhas e duas do meu irmão. Acertando três, você passa.',{bt:'Começar'});")
r("if(x.l>1&&!gemeo)","if(x.l>0&&!gemeo)")
r("Pergunta ${n+1} de 10","Pergunta ${n+1} de ${ps.length}");r("Nota até aqui: ${nota}","Certas: ${nota} de ${NT}",2)
r("else{err.add(x.l);","else{err.add(x.l);erq.push(x);")
r("fechaBal();fimProva(i,nota,[...err].sort())}","fechaBal();fimProva(i,nota,[...err].sort(),erq)}")
r("function fimProva(i,nota,err){const ok=nota>=7,","function fimProva(i,nota,err,erq){const ok=nota>=3,")
r("else{H.f=0;H.rep=1}guardaH()}","guardaH()}if(!ok)REFAZ={q:erq,n:nota};")
r("<b>${nota}</b><small>nota</small>","<b>${nota}</b><small>de 4</small>")
r("${ok?'Aprovado':novo?'Repetiu de ano':'Reprovado'}","${ok?'Aprovado':'Falta pouco'}")
r("${ok?nota===10?`Nota máxima. ${PROF[0]} e ${PROF[1]} nunca viram isso.`:'Você já pode enfrentar o mundo dos magos.':`A nota para passar é 7.${novo?' Volte para a primeira aula.':''}`}","${ok?`${nota===4?'Você acertou tudo.':'Você já pode enfrentar o mundo dos magos.'} O resto está nas aulas extras, na Escola de Magia.`:'Para passar, acerte três. Você só vai refazer o que errou.'}")
i=t.index("${!ok&&err.length?`<p>Reveja:");j=t.index("${ok&&novo?novaR()",i);t=t[:i]+t[j:]
r("""<button class="go" data-a="mapa">${ok?'Ver o mapa':novo?'Voltar para a aula 1':'Voltar ao mapa'}</button>""","""${ok?'<button class="go" data-a="mapa">Ver o mapa</button>':`${err.map(l=>`<button class="go" data-fase="${l}">Rever a aula ${l+1}</button>`).join('')}<button class="go2" data-fase="${i}">Refazer o que errei</button><button class="leve" data-a="mapa">Voltar ao mapa</button>`}""")
# nas duas aulas básicas a tela mostra só o que a aula ensina
r("await AULA[l]();fimH(true)}","app.querySelector('.jogo').classList.toggle('basica',l<2);await AULA[l]();fimH(true)}")
r("</style>",".vito{position:absolute;z-index:9;translate:-50% -50%;pointer-events:none;display:grid;place-items:center;animation:vitoS .35s 1.95s both}.vito>*{grid-area:1/1}.vito b{font:700 clamp(76px,25vw,112px)/1 Teko,sans-serif;padding-top:.12em;letter-spacing:.01em;color:#ffe9a8;background:linear-gradient(#fffbe6 18%,#ffd663 52%,#c9851f 88%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 3px 0 #4a2205) drop-shadow(0 0 2px #2b1200) drop-shadow(0 6px 16px #000b);animation:vitoB .5s cubic-bezier(.2,1.6,.4,1) both}.vito i{width:var(--w);height:clamp(70px,20vw,100px);background:radial-gradient(closest-side,#1a0c02d9,#1a0c0299 55%,#0000);animation:vitoI .4s ease-out both}@keyframes vitoB{from{opacity:0;transform:scale(2.3)}60%{opacity:1}}@keyframes vitoI{from{opacity:0;transform:scaleX(.2)}}@keyframes vitoS{to{opacity:0}}@media(prefers-reduced-motion:reduce){.vito,.vito *{animation:none}}.jogo.basica .extra{display:none}.jogo.basica .merc .ct:has(.cb[data-p^=l]){display:none}.jogo.basica #msg{font-size:0}.jogo.basica #msg>b{font-size:22px}.nota b{line-height:1;padding-top:4px}.fim .go2{width:max-content;max-width:100%;padding-inline:22px}\n</style>")
r("x:'Quem vence no elemento bate bem mais forte.'","x:`Quem vence no elemento bate com ${M.VEL} a mais.`")
open(F,'w').write(t)
