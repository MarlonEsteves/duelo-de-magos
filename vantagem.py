# elemento dá VANTAGEM; vencer é só do duelo, da fase e do boss
import re
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t
    c=t.count(a);assert c==n,(c,a[:90]);t=t.replace(a,b)
def rx(a,b,n=None):
    global t
    t,c=re.subn(a,b,t);assert c and(n is None or c==n),(c,a)
N=r"\$\{M\.NOME\[[^\]]+\]\}"
# botões das magias e escolha do monstro
r("`<small>vence ${M.NOME[(e+1)%4]}${k}</small>`","`<small>${E.mon?'dobro':'+'+M.VEL} contra ${M.NOME[(e+1)%4]}${k}</small>`")
r("<small>vence ${M.NOME[(e+1)%4]}</small>","<small>dobro contra ${M.NOME[(e+1)%4]}</small>")
# durante a luta
r("['g','Venceu']:per?['p','Perdeu']","['g','Vantagem']:per?['p','Desvantagem']")
# resumo de cada dado: vence quem tirou mais vida, e ponto final (o elemento não entra)
r("r.men&&(r.g==='eu'?tomo>causo:causo>tomo)?['m',r.g==='eu'?`Cortou ${r.men}`:`Ele cortou ${r.men}`]:q0==='eu'?['g','Venceu']:q0?['p','Perdeu']:['m','Empate']","x>y?['g','Venceu']:y>x?['p','Perdeu']:['m','Empate']")
r("`${M.NOME[e]} vence ${M.NOME[el]}: dano dobrado`:per?`${M.NOME[el]} vence ${M.NOME[e]}: ","`Vantagem contra ${M.NOME[el]}: dano dobrado`:per?`Desvantagem contra ${M.NOME[el]}: ")
r("Seu elemento perde para o dele: ferida dobrada.","Seu elemento está em desvantagem: ferida dobrada.")
r("${M.NOME[(e+3)%4]} vence ${M.NOME[e]}.`);numero","${M.NOME[(e+3)%4]} tem vantagem contra ${M.NOME[e]}.`);numero")
r("'por vencer no elemento'","'pela vantagem de elemento'");r("'por perder no elemento'","'pela desvantagem de elemento'");r("'porque ninguém venceu'","'sem vantagem de elemento'")
r("${M.NOME[(p.e+3)%4]} vence ${M.NOME[p.e]}.","${M.NOME[(p.e+3)%4]} tem vantagem contra ${M.NOME[p.e]}.")
r("Vencer no elemento soma 25; perder tira 25.","A vantagem de elemento soma 25; a desvantagem tira 25.")
r("eu?'vence':ele?'perde para':'contra'","eu?'vantagem contra':ele?'desvantagem contra':'contra'")
r("`${M.NOME[eu?a:b]} vence ${M.NOME[eu?b:a]}: +${M.VEL} ${eu?'para você':'para ele'}`","`${eu?'Vantagem sua':'Vantagem dele'}: +${M.VEL}`")
r("${M.NOME[b]}: ninguém vence`","${M.NOME[b]}: sem vantagem`")
# na cena, a magia que chega inteira é a que tira mais vida, não a que tem vantagem
r("Promise.all([a===4?carga('eu'):voa(a,'eu',q0?eu?1:.45:b===4?1:.5,Math.max(3,r.ini.ele)),b===4?carga('ele'):voa(b,'ele',q0?eu?.45:1:a===4?1:.5,Math.max(3,r.ini.eu))]);\n  if(!q0&&a<4&&b<4)",
"Promise.all([a===4?carga('eu'):voa(a,'eu',b===4||r.ini.ele>r.ini.eu?1:r.ini.ele<r.ini.eu?.45:.5,Math.max(3,r.ini.ele)),b===4?carga('ele'):voa(b,'ele',a===4||r.ini.eu>r.ini.ele?1:r.ini.eu<r.ini.ele?.45:.5,Math.max(3,r.ini.eu))]);\n  if(r.ini.eu===r.ini.ele&&a<4&&b<4)")
# etapas, cajados, classes, animais
r("mais forte vencendo ou não.","mais forte com ou sem vantagem.");r("} e vencer ${EFE[me]}","} e a vantagem ${EFE[me]}");r("`Vencer ${EFE[me]}.`","`A vantagem ${EFE[me]}.`");r("O golpe sai inteiro mesmo sem vencer.","O golpe sai inteiro mesmo sem vantagem.")
r("`vencer cura ","`com vantagem, cura ");r("`vencer envenena: ","`com vantagem, envenena: ");r("`vencer rouba ${v*","`com vantagem, rouba ${v*")
r("bate mais quando perde no elemento","bate mais quando está em desvantagem");r("que vencer ou empatar até lá","sem desvantagem até lá")
r("se perder nele, o golpe cai","em desvantagem, o golpe cai",2)
r("Se ele ganhar no elemento, a anaconda","Se ele tiver a vantagem, a anaconda");r("Se perder no elemento, o","Em desvantagem, o",2)
r("vença no elemento para passar","ataque com vantagem para passar");r("Quando perde nesse elemento, o golpe","Em desvantagem com esse elemento, o golpe");r("em que você tem certeza de que vence no elemento","em que você tem certeza da vantagem")
# biblioteca
rx(r"\$\{b\((\d)\)\} vence \$\{b\((\d)\)\}",r"${b(\1)} tem vantagem contra ${b(\2)}",4)
r("['Vencer no elemento',`<p>Quem vence no elemento soma ${M.VEL} no golpe. Quem perde bate ${M.VEL} a menos, e pode não tirar nada.</p>","['Vantagem de elemento',`<p>Quem tem a vantagem soma ${M.VEL} no golpe. Quem está em desvantagem bate ${M.VEL} a menos, e pode não tirar nada.</p><p>A vantagem ajuda, mas não decide sozinha: vence quem tirar mais vida.</p>")
r("Se você vence o elemento dele, o seu dano dobra","Se você tem a vantagem de elemento, o seu dano dobra");r("cai pela metade. Se perde, o seu golpe vale metade.","cai pela metade. Em desvantagem, o seu golpe vale metade.")
# roda e aulas
r("</b> <small>vence</small> <b class","</b> <small>contra</small> <b class")
r("'Cada elemento vence o próximo da roda. Toque nos quatro para ver.'","'Cada elemento tem vantagem contra o próximo da roda. Toque nos quatro para ver.'")
r("`Quem vence no elemento bate com <b>${M.VEL} a mais</b>. Quem perde, com <b>${M.VEL} a menos</b>.`","`Com vantagem, o golpe sai com <b>${M.VEL} a mais</b>. Em desvantagem, com <b>${M.VEL} a menos</b>. Mas vence quem tirar mais vida.`")
r("Fogo contra Fogo ninguém vence, e o golpe sai fraco. Veja como é que se vence.","Fogo contra Fogo não dá vantagem, e o golpe sai fraco. Veja como conseguir a vantagem.")
r("Lance a que vence <b class","Lance a que tem vantagem contra <b class")
r("await fala('Três vitórias. Agora","await fala('Três golpes com vantagem. Agora")
r("O seu Fogo vence, e agora está mais forte.","O seu Fogo tem vantagem, e agora está mais forte.")
r("mas ele não vence Terra. Vencer no elemento soma <b>${M.VEL}</b> no golpe.","mas ele não tem vantagem contra Terra. A vantagem soma <b>${M.VEL}</b> no golpe.")
r("Agora a magia que vence <b class","Agora a magia com vantagem contra <b class",2)
rx(r"[Qq]uem vence (Água|Fogo|Ar|Terra) é",r"Quem tem vantagem contra \1 é")
rx(r"Qual vence(?: (?:Água|Fogo|Ar|Terra))?\?","Qual tem vantagem?")
r("Qual magia vence <b","Qual magia tem vantagem contra <b");r("Qual magia vence?","Qual magia tem vantagem?")
r("Vencer o elemento dele dobra o dano e corta a ferida pela metade.","Com vantagem, o seu dano dobra e a ferida cai pela metade.")
r("${M.NOME[(e+3)%4]} vence ${M.NOME[e]}.`}),","${M.NOME[(e+3)%4]} tem vantagem contra ${M.NOME[e]}.`}),")
r("p:'O que acontece com quem vence no elemento?',o:['Bate mais forte',","p:'O que a vantagem de elemento faz?',o:['Deixa o golpe mais forte',")
r("x:`Quem vence no elemento bate com ${M.VEL} a mais.`","x:`A vantagem soma ${M.VEL} no golpe.`")
r("d:'Qual elemento vence qual, e como lançar.'","d:'A vantagem de cada elemento, e como lançar.'")
r("VERP=52","VERP=54") if "VERP=52" in t else None
# trava: nenhum texto pode voltar a dizer que elemento vence
P=r"(?i)(venc\w*|perd\w*|ganh\w*) (?:n?o elemento|"+N+r"|<b class=\"e\d|\$\{b\(|Água\b|Fogo\b|Ar\b|Terra\b)|elemento (?:vence|perde)"
s=[t[max(0,m.start()-50):m.end()+30].replace('\n','⏎') for m in re.finditer(P,t)];assert not s,s
# trava: nenhum texto pode usar um número das regras que não existe mais (aparecia "undefined")
g=open('/home/user/duelo/regras.js').read()+t.replace('Level LVCJ','')
sem=[x for x in set(re.findall(r"\bM\.([A-Z][A-Z0-9]{1,8})\b",t)) if not re.search(r"(?<![\w.])"+x+r"\s*[:=(]|(?:M|this)\."+x+r"\s*=[^=]|(?:get|async) "+x+r"\b",g)];assert not sem,('sem valor nas regras',sem)
open(F,'w').write(t)
