import re,json
F='/home/user/duelo/index.html';t=open(F).read();J=json.load(open('mapa9.json'))
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:170]);t=t.replace(a,b)
def re1(p,b):
    global t;m=re.findall(p,t,re.S);assert len(m)==1,(len(m),p[:120]);t=re.sub(p,lambda _:b,t,flags=re.S)
r("VERP=38","VERP=40")
# fases
i=t.index(" {t:'caca',k:0,nome:'Lago'");j=t.index("];",i)
t=t[:i]+""" // vilas: em qualquer ordem. p = força da fase (0 a 19), rg = parte do mapa, cl = classe de quem está lá, lg = o que muda no duelo
 {t:'vila',rg:1,k:0,id:'vter',cl:'guardiao',nome:'Vila da Pedreira',quem:'Borin',fig:13,pal:8,n:0},{t:'vila',rg:1,k:0,id:'var',cl:'arcanista',nome:'Vila dos Moinhos',quem:'Liora',fem:1,fig:14,pal:9,n:0},{t:'vila',rg:1,k:0,id:'vfog',cl:'feiticeiro',nome:'Vila das Brasas',quem:'Ravel',fig:11,pal:6,n:0},{t:'vila',rg:1,k:0,id:'vagu',cl:'druida',nome:'Vila do Rio',quem:'Edda',fem:1,fig:12,pal:7,n:0},
 {t:'caca',rg:2,k:0,p:2,nome:'Floresta',el:[3,3,3]},{t:'cidade',rg:2,k:0,p:3,lg:0,id:'cfog',cl:'feiticeiro',nome:'Cidade da Fornalha',quem:'Darian',fig:6,pal:13,n:.2},
 {t:'caca',rg:2,k:1,p:4,nome:'Planície',el:[2,2,2]},{t:'cidade',rg:2,k:1,p:5,lg:2,id:'cagu',cl:'druida',nome:'Cidade do Porto',quem:'Selene',fem:1,fig:10,pal:11,n:.45},
 {t:'caca',rg:2,k:2,p:6,nome:'Colinas',el:[2,0,3]},{t:'cidade',rg:2,k:2,p:7,lg:6,id:'cter',cl:'guardiao',nome:'Cidade da Muralha',quem:'Aldren',fig:9,pal:10,n:.6},
 {t:'caca',rg:2,k:3,p:8,nome:'Penhasco',el:[2,2,2]},{t:'cidade',rg:2,k:3,p:9,lg:4,id:'car',cl:'arcanista',nome:'Cidade da Torre',quem:'Veyra',fem:1,fig:4,pal:12,n:.75},
 {t:'caca',rg:3,k:0,p:10,nome:'Lago',el:[0,0,0]},{t:'mestre',rg:3,k:0,p:11,lg:1,id:'r0',n:.9},
 {t:'caca',rg:4,k:1,p:12,nome:'Templo',el:[1,1,1]},{t:'mestre',rg:4,k:1,p:13,lg:3,id:'r1',n:1},
 {t:'caca',rg:5,k:2,p:14,nome:'Rio de lava',el:[1,1,1]},{t:'mestre',rg:5,k:2,p:15,lg:5,id:'r2',n:1},
 {t:'caca',rg:6,k:3,p:16,nome:'Geleira',el:[0,0,0]},{t:'mestre',rg:6,k:3,p:17,lg:7,id:'r3',n:1},
 {t:'caca',rg:7,k:4,p:17,nome:'Mina',el:[3,3,3]},{t:'caca',rg:7,k:4,p:18,nome:'Salão de Cristal',el:[1,3,2]},{t:'mestre',rg:7,k:4,p:19,lg:9,id:'r4',n:1}"""+t[j:]
r("const pJ=f=>FASES.indexOf(f)-LIC,FORTES=()=>FASES.filter(f=>f.t==='aluno'||f.t==='mestre').map(fortF),proxF=f=>f.t==='caca'?FASES[FASES.indexOf(f)+1]:f,",
"""const pJ=f=>f.t==='vila'?[0,0,1,1][Math.min(3,(H.vl||[]).filter(x=>x!==f.id).length)]:f.p??0,pF=n=>n<LIC?0:n<GF?(n-GV)>>1:FASES[Math.min(n,FASES.length-1)].p,FORTES=()=>JEITO.map(x=>x[1]),proxF=f=>f.t==='caca'?FASES.slice(FASES.indexOf(f)).find(x=>x.t!=='caca'):f,
 // GV a GF: as vilas, que podem ser feitas em qualquer ordem. feita = já venceu; aberta = dá para entrar
 HUMV=FASES.filter(f=>f.id),feita=i=>{const f=FASES[i];return f.t==='vila'?(H.vl||[]).includes(f.id):i<H.f&&!(H.pe||[]).includes(f.id)},aberta=i=>i<=H.f||FASES[i].t==='vila'&&H.f>=GV,faltaV=()=>{const n=FASES.findIndex((f,i)=>i>=Math.min(H.f,GV)&&aberta(i)&&!feita(i));return n<0?Math.min(H.f,FASES.length-1):n},feitasN=()=>FASES.filter((f,i)=>i>=LIC&&feita(i)).length,
 ehReino=f=>f.rg>2,ondeF=f=>f.rg===1?'Terra das Vilas':f.rg===2?'Estrada das Cidades':f.rg?REINO[f.k].nome:'Escola de Magia',classeF=f=>f.cl||M.CAMR[f.p],ehChefe=f=>f.t==='mestre'||f.t==='cidade',femF=f=>f.t==='mestre'?REINO[f.k].fem:f.fem,quemF=f=>f.quem||(f.t==='mestre'?REINO[f.k].mestre:nomeF(f)),figF=f=>f.fig||(f.k>2?f.k+4:f.k+1),
 tituloF=f=>`${f.t==='vila'?CAM[classeF(f)][0]:f.t==='cidade'?`${f.fem?'Mestra':'Mestre'} ${CAM[f.cl][0]}`:`${CAM[classeF(f)][0]} ${REINO[f.k].fem?'Anciã':'Ancião'}`}`,
 // marca a vitória e guarda o que a pessoa contou, para mostrar antes do mapa
 venceF=i=>{const f=FASES[i];if(feita(i)||!aberta(i))return false;if(f.t==='vila'){H.vl=[...(H.vl||[]),f.id];if(H.f<GF)H.f=GV+H.vl.length}else if(i<H.f)H.pe=H.pe.filter(x=>x!==f.id);else H.f=i+1;if(f.id)(H.fl=H.fl||[]).push(f.id);H.an=i;return true},
 // mapa antigo, de 20 fases: quem já tinha insígnias continua com elas, e as vilas e cidades ficam abertas para fazer
 convF=o=>{if(!Number.isInteger(o?.f))return 0;const q=o.f-LIC;return Math.max(0,Math.min(FASES.length,o.vg?o.f:q<=0?o.f:q>=20?FASES.length:q>3?ultima((q>>2)-1)+1:GV))},""")
r("H.j=H.f>LIC?M.jornadaDe(H.f-LIC,FORTES()):M.jornada()","H.j=H.f>GV?M.jornadaDe(pF(H.f),FORTES()):M.jornada()")
r("M.livro(j,c)})}return j}","M.livro(j,c)})}if(!j.pb&&FASES.some((f,i)=>ehChefe(f)&&feita(i)))j.pb=1;return j}")
r("const DUEL=FASES.filter(f=>f.t==='aluno'||f.t==='mestre'),lugarF=f=>DUEL.indexOf(f),","const lugarF=f=>f.lg??null,")
r("VALUNO=200,nomeF=f=>f.nome||(f.t==='mestre'?REINO[f.k].mestre:`Aprendiz de ${REINO[f.k].mestre}`),","GV=FASES.findIndex(f=>f.t==='vila'),GF=GV+FASES.filter(f=>f.t==='vila').length,VALUNO=200,nomeF=f=>f.nome||REINO[f.k].mestre,")
# textos da fase
r("return nv+(f.t==='mestre'?`Veste ${n===6?'o set completo':n+' peças do set'} ${SETN[c]}, ${GR(g)}.`:`Veste ${n} peças de um elemento, ${GR(g)}.`)}","return nv+(f.t==='vila'?'Ainda não veste nenhuma peça.':`Veste ${n===6?'o set completo':n+' peças do set'} ${SETN[c]}, ${GR(g)}.`)}")
r("`:f.t==='aluno'?`Duelo curto. ${JEITO[lugarF(f)][0]} ${trajeF(f)}`:`${JEITO[lugarF(f)][0]}${M.CAMR[pJ(f)]?` Classe: ${CAM[M.CAMR[pJ(f)]][0]}. ${trajeF(f)}`:''} Vença e ganhe a insígnia do reino.`)","`:f.t==='vila'?`${f.quem}, ${CAM[f.cl][0]} ${f.fem?'recém-formada':'recém-formado'}, está sob a maldição. ${DICAV[f.cl]} ${trajeF(f)}`:f.t==='cidade'?`${f.quem}, ${tituloF(f)}, tomou a cidade. ${JEITO[f.lg][0]} ${trajeF(f)}`:`${tituloF(f)}. ${JEITO[f.lg][0]} ${trajeF(f)} Vença e ganhe a insígnia do reino.`)")
r("const lugarF=f=>f.lg??null,","const DICAV={guardiao:'Segura parte de todo golpe: vença no elemento para passar.',arcanista:'Muda os dados de lugar, e o terceiro golpe é o mais forte.',feiticeiro:'Bate forte e gasta a própria vida para bater mais.',druida:'Se cura em toda rodada: ataque com tudo e não deixe a luta esticar.'},lugarF=f=>f.lg??null,")
# progresso guardado
r("const junta=o=>{if(o&&Number.isInteger(o.f)&&o.f>H.f&&o.f<=FASES.length){H.f=o.f;H.rep=o.rep;return true}};","""const junta=o=>{if(!o||!Number.isInteger(o.f))return;const f=convF(o),C=FASES.filter(x=>x.t==='cidade').map(x=>x.id),v=Array.isArray(o.vl)?o.vl.filter(x=>HUMV.some(y=>y.id===x)):[],pe=o.vg?Array.isArray(o.pe)?o.pe:[]:f>GF?C:[];H.vl=[...new Set([...(H.vl||[]),...v])];const ja=C.filter(x=>feita(FASES.findIndex(y=>y.id===x)));let n=false;if(f>H.f){H.f=f;H.rep=o.rep;H.pe=pe.filter(x=>!ja.includes(x));n=true}else H.pe=(H.pe||[]).filter(x=>pe.includes(x)||f<=FASES.findIndex(y=>y.id===x));if(H.f>=GV&&H.f<GF)H.f=GV+H.vl.filter(x=>x[0]==='v').length;return n};""")
r("const dadosH=()=>({f:H.f,","const dadosH=()=>({f:H.f,vg:1,...(H.vl?.length?{vl:H.vl}:{}),...(H.pe?.length?{pe:H.pe}:{}),")
r("await pl.set({nome:H.nome,f:H.f,","await pl.set({nome:H.nome,f:H.f,vg:1,")
r(".set({nome:H.nome,f:H.f,nv:",".set({nome:H.nome,f:H.f,vg:1,nv:")
r("f:H.f,gd:j.gd,m:j.moedas}","f:H.f,vg:1,gd:j.gd,m:j.moedas}")
r("f=Math.max(0,Math.min(FASES.length,Math.floor(+o.f)||0))","f=convF(o)")
r("f:Number.isInteger(x.f)?Math.max(0,Math.min(FASES.length,x.f)):0,","f:convF(x),")
r("{nome:s.nome,f:s.f,nv:","{nome:s.nome,f:s.f,vg:1,nv:");r("r:s.r,f:s.f,gd:","r:s.r,f:s.f,vg:1,gd:")
r("return{nome,r,f,v,j,cai:0,","return{nome,r,f:convF({f}),vg:1,v,j,cai:0,");r("if(s?.j)s.j=M.jornada(s.j);","if(s?.j){s.j=M.jornada(s.j);if(!s.vg){s.f=convF(s);s.vg=1}}")
r("(s.f-14)*.03","(pF(s.f)-9)*.03");r("p=Math.max(0,Math.min(19,s.f-LIC)),kr","p=pF(s.f),kr")
r("${f.t==='caca'?'a caça de '+nomeF(f):nomeF(f)}`)}else","${f.t==='caca'?'a caça de '+nomeF(f):quemF(f)}`)}else");r("${f.t==='caca'?'as criaturas de '+nomeF(f):nomeF(f)}`)}","${f.t==='caca'?'as criaturas de '+nomeF(f):quemF(f)}`)}")
r("faseB=f=>Math.max(0,Math.min(19,f-LIC))","faseB=f=>pF(f)")
r("f<=ultima(0)?1:f<=ultima(1)?2:3","f<=FASES.findIndex(x=>x.t==='cidade')?1:f<=ultima(0)?2:3")
r("':REINO[FASES[f].k].nome,","':ondeF(FASES[f]),")
r("function perfil(){sai();naConta?.();const n=Math.max(0,H.f-LIC)","function perfil(){sai();naConta?.();const n=feitasN()")
# mapa
i=t.index("const MAPH=444.0,NODO=");j=t.index("\n",i);t=t[:i]+f"const MAPH={J['h']},NODO={json.dumps(J['nodo'])},FAIXA={json.dumps(J['faixa'])},TRILHA={json.dumps(J['trilha'])},TITR={json.dumps(J['tit'])};"+t[j:]
r("aspect-ratio:804/3570","aspect-ratio:100/"+str(J['h']))
i=t.index("const retrato=f=>");j=t.index("\n",i);t=t[:i]+"const retrato=f=>f.t==='prova'?'hist2.webp':f.t==='licao'?fig2('mestre',f.l>1)+'.webp':f.t==='caca'?`m${f.el[2]}2.webp`:`r${figF(f)}.webp`;"+t[j:]
r("sai();musica(true);const i=sel??Math.min(H.f,FASES.length-1);voltaMapa=i;","if(H.fl?.length)return telaFala(H.fl.shift());sai();musica(true);const an=H.an;H.an=null;const i=sel??faltaV();voltaMapa=i;")
# a vitória e a classe: primeiro a fala, depois a escolha
r("function mapa(sel){if(H.j&&!adiouC","function mapa(sel){if(!H.fl?.length&&H.j&&!adiouC")
i=t.index(" const nos=FASES.map((f,n)=>{const ab=n<=H.f");j=t.index(" app.innerHTML=`<div class=\"mapa\"><div class=\"rolo\"><div class=\"terra\">",i)
t=t[:i]+r""" const nos=FASES.map((f,n)=>{const ab=aberta(n),ok=feita(n);return `<button class="no ${f.t}${ab?'':' fe'}${ok?' ok':''}${ab&&!ok?' vez':''}" style="left:${NODO[n][0]}%;top:${NODO[n][1]}%;--k:${f.cl?CAM[f.cl][2]:REINO[f.k].cor}" data-no="${n}" aria-pressed="${n===i}" aria-label="${nomeF(f)}${ab?ok?', vencida':'':', bloqueada'}"><span class="${f.t}" style="background-image:url(arte/${ok&&f.t==='mestre'?`b${f.k}.webp`:retrato(f)})"></span>${ab?ok&&f.t!=='mestre'?`<i>${CHK}</i>`:'':`<i>${CAD}</i>`}${f.rg?`<b>${nomeF(f)}</b>`:''}</button>`}).join('');
 // o caminho acende até onde você já chegou
 const cam=TRILHA.map(([n,d])=>`<path class="${aberta(n)?'on':''}" d="${d}"/>`).join('');
 // névoa escura sobre o que ainda está sob a maldição; some quando quem manda ali cai
 const nev=FAIXA.map(([n,x,y,w,h,ab])=>{const c=feita(n);return c&&an!==n?'':`<div class="nev${aberta(ab)?' rala':''}${c?' sai':''}${w<100?' nvr':''}${y<=0?' alto':''}" style="left:${x}%;top:${y}%;width:${w}%;height:${h}%"><i></i><i></i></div>`}).join('');
 const nomes=TITR.map(([nm,y,n,c,x])=>`<div class="nomer${aberta(n)?'':' fe'}" style="left:${x}%;top:${y}%;--k:${c}">${aberta(n)?'':CAD}${nm}</div>`).join(''),de=NODO[an??i];
"""+t[j:]
r("""${nev}<div class="nomer escola" style="left:26%;top:93.79%;--k:#ffe9a8">Escola de Magia</div><svg""","${nev}<svg")
r("${nomes}${nos}</div></div><div class=\"topo\">","${nomes}${nos}${H.f>=LIC?`<img class=\"viaj\" src=\"arte/${traje()}_f.webp\" alt=\"\" style=\"left:${de[0]}%;top:${de[1]}%\">`:''}</div></div><div class=\"topo\">")
r("aria-label=\"Ajustar o som\"></button>${H.f>=LIC?`<button class=\"cs bsb","aria-label=\"Ajustar o som\"></button>${H.f>=LIC?`<button class=\"cs\" data-a=\"mural\" aria-label=\"O que se sabe do inimigo\">${PCA}</button><button class=\"cs bsb")
r("v();app.querySelector('.terra img').addEventListener('load',v,{once:true})}","""v();app.querySelector('.terra img').addEventListener('load',v,{once:true});
 // a névoa só se mexe quando está na tela
 const io=new IntersectionObserver(l=>{for(const x of l)x.target.classList.toggle('movn',x.isIntersecting)},{root:r,rootMargin:'60px'});for(const x of app.querySelectorAll('.nev'))io.observe(x);
 for(const x of app.querySelectorAll('.nev.sai'))setTimeout(()=>x.classList.add('foi'),500);
 // o viajante anda até a próxima parada
 const vj=app.querySelector('.viaj');if(vj){const[x,y]=NODO[i];if(an!=null&&an!==i&&!calmo){vj.classList.toggle('vira',x<de[0]);setTimeout(()=>{vj.classList.add('anda');vj.style.left=x+'%';vj.style.top=y+'%'},1300)}else{vj.style.left=x+'%';vj.style.top=y+'%'}}}""")
r("arte/mapa.webp","arte/mapaw.webp")
# ficha
r("function fichaF(i){const f=FASES[i],ab=i<=H.f,ok=i<H.f,","function fichaF(i){const f=FASES[i],ab=aberta(i),ok=feita(i),")
r(":f.t==='mestre'?REINO[f.k].fem?'Mestra ':'Mestre ':''}${nomeF(f)}</b>",":''}${nomeF(f)}</b>")
r("i>primeira(f.k)||!f.k?`Bloqueada. ${FASES[i-1].t==='licao'","i<GV+1||f.rg===FASES[i-1].rg?`Bloqueada. ${FASES[i-1].t==='licao'")
r("`Vença ${nomeF(FASES[i-1])}`} para abrir.`:`Reino bloqueado. Conquiste ${REINO[f.k-1].nome} para abrir.`","`Vença ${quemF(FASES[i-1])}`} para abrir.`:f.rg===2?'Bloqueada. Liberte as quatro vilas para abrir a estrada.':f.rg===3?'Bloqueado. Liberte as quatro cidades para chegar aos reinos.':`Reino bloqueado. Conquiste ${REINO[f.k-1].nome} para abrir.`")
r("`Bloqueada. ${FASES[i-1].t==='licao'","`Bloqueada. ${f.rg===1?'Passe na prova':FASES[i-1].t==='licao'")
r("O frio enfraquece as poções, e o Vampiro","Atrás destas muralhas as poções curam menos, e o Vampiro")
r('Ele anda com muito ouro, e o Mercenário rouba bem mais.','Aqui corre muito ouro, e o Mercenário rouba bem mais.')
# lugares e níveis
r("${o.map(i=>FASES[i].nome).join(' e ')}, ${R.nome}.`","${o.map(i=>FASES[i].nome).join(' e ')}.`")
r("<b>${f.nome}</b><small>${REINO[f.k].nome}. ${","<b>${f.nome}</b><small>${ondeF(f)}. ${");r("(M.faixaR(f.k))}.</small>","(M.faixaR(pJ(f)>>2))}.</small>")
r("Object.assign(esp[0],M.caiPeca(E.eu.jo,FASES[E.fs].k,par[0].el0??par[0].el))","Object.assign(esp[0],M.caiPeca(E.eu.jo,FASES[E.fs].k,par[0].el0??par[0].el,pJ(FASES[E.fs])>>2))")
r("Object.assign(esp,M.caiPeca(X.jo,FASES[E.fs].k,mo.el));","Object.assign(esp,M.caiPeca(X.jo,FASES[E.fs].k,mo.el,pJ(FASES[E.fs])>>2));")
r("Áreas de caça: ${FASES.filter(f=>f.k===k&&f.t==='caca')","Áreas de caça: ${FASES.filter(f=>f.k===k&&ehReino(f)&&f.t==='caca')")
r("nomeF(fa)}, ${H.f<LIC?'Escola de Magia':REINO[fa.k].nome}","nomeF(fa)}, ${ondeF(fa)}")
r("`Você chegou ao Level ${j.nj}. A classe fica com você na história.`","'Você venceu o seu primeiro boss. A classe fica com você na história.'")
# lutas
r("const f=FASES[i];if(i>H.f)return;INV0","const f=FASES[i];if(!aberta(i))return;INV0")
r("const al=f.t==='aluno',R=REINO[f.k];if(!await abreArena({eu:M.veste(pegaJ()),ele:M.rivalJ(pJ(f)),","const al=f.t==='vila';if(!await abreArena({eu:M.veste(pegaJ()),ele:al?M.rivalV(f.cl,pJ(f)):M.rivalJ(pJ(f)),")
r("fig:al?f.k>2?f.k+6:4+f.k:0,riv:{nome:al?'Aprendiz':R.mestre,n:f.n}","fig:f.fig||0,riv:{nome:quemF(f),n:f.n}")
r("const palF=f=>f.k>2?f.k+1:undefined;","const palF=f=>f.pal??(f.k>2?f.k+1:undefined);")
r("function fimH(g,quem,como){","const proxT=i=>{const f=FASES[i],n=HUMV.filter(x=>x.t==='vila'&&!feita(FASES.indexOf(x))).length,p=FASES[i+1];return f.t==='vila'?n?`${n>1?`Faltam ${n} vilas`:'Falta uma vila'}.`:'As quatro vilas estão livres. A estrada das cidades abriu.':!p?'Você conquistou todos os reinos.':i+1<H.f?'':p.rg!==f.rg?p.rg===3?'As quatro cidades estão livres. O caminho dos reinos abriu.':`O reino ${REINO[p.k].nome} está aberto.`:`Abriu no mapa: ${nomeF(p)}.`};\nfunction fimH(g,quem,como){")
r("R=REINO[f.k],novo=g&&i===H.f,ge=GER;corre(false);","R=REINO[f.k],novo=g&&venceF(i),ge=GER;corre(false);")
r("lvc=g&&jc&&f.t==='mestre'?M.CAMR[pJ(f)]:null;if(lvc)M.livro(jc,lvc),M.recebeQ(jc,M.EQS[Math.floor(Math.random()*6)]+lvc,M.sorteR(f.k));","lvc=g&&jc&&ehChefe(f)?classeF(f):null;if(lvc){M.livro(jc,lvc);M.recebeQ(jc,M.EQS[Math.floor(Math.random()*6)]+lvc,M.sorteR(pJ(f)>>2));if(novo)jc.pb=1}")
r("if(f.t==='mestre')mFez(M.fezM(jc,'mestre'))}adiouC=false;if(novo)H.f=i+1;","if(ehChefe(f))mFez(M.fezM(jc,'mestre'))}adiouC=false;")
r("med?'Reino conquistado':g?","med?'Reino conquistado':g&&f.t==='vila'?'Vila libertada':g&&f.t==='cidade'?'Cidade libertada':g?")
r("`Você venceu ${R.mestre} e ganhou a insígnia ${R.do}.`:g?'':","`Você venceu ${R.mestre} e ganhou a insígnia ${R.do}.`:g?f.id?`Você venceu ${f.quem} e quebrou a maldição.`:'':")
r("`${quem||nomeF(f)} venceu`","`${quem||quemF(f)} venceu`")
r("${med&&novo&&f.k<2?novaR():''}","${novo&&(med&&!f.k||i===FASES.findIndex(x=>x.t==='cidade'))?novaR():''}")
r("${med&&novo&&M.CAMR[pJ(f)]?`","${med&&novo?`")
r("`<p>Você chegou ao Level ${jc.nj}. Agora pode escolher sua classe.</p>`","'<p>Você venceu o seu primeiro boss. Agora pode escolher sua classe.</p>'")
r("${pr&&novo?pr.k!==f.k?`O reino ${REINO[pr.k].nome} está aberto.`:`Abriu no mapa: ${nomeF(pr)}.`:!pr?'Você conquistou todos os reinos.':''}","${novo?proxT(i):''}")
r("if(ok){H.f=i+1;H.rep=0}","if(ok){H.f=i+1;H.rep=0;(H.fl=H.fl||[]).push('chamado')}")
r("Abriu no mapa: ${nomeF(FASES[i+1])}.</p>`:''}<button class=\"go\" data-a=\"mapa\">${ok?","Quatro vilas precisam de ajuda.</p>`:''}<button class=\"go\" data-a=\"mapa\">${ok?")
r("(E.fs<H.f||app.querySelector('.fim.rep'))","(feita(E.fs)||app.querySelector('.fim.rep'))")
r("return i+1<FASES.length&&i+1<=H.f?vai(i+1):para(","const pn=i+1<FASES.length&&FASES[i].t!=='vila'&&aberta(i+1)?i+1:faltaV();return !feita(pn)||pn===i+1?vai(pn):para(")
# sombra dos dragões: na história os dois ainda estão selados
r("mo.dr?M.DRAG[mo.dr].nome:CRIA","mo.dr?nomeD(mo.dr):CRIA");r("const nomeMon=mo=>","const nomeD=d=>E?.fs!=null?M.DRAG[d].nome.replace('Dragão','Sombra do'):M.DRAG[d].nome,nomeMon=mo=>")
r("${M.DRAG[E.drag].nome}</li>`;$('cols')","${nomeD(E.drag)}</li>`;$('cols')")
r("</b>Você e o outro mago lutam juntos. ${d.dica}`)","</b>${E.fs!=null?'O selo está fraco, e a sombra do dragão escapou. ':''}Você e o outro mago lutam juntos. ${d.dica}`)")
# a história em pedaços
r("function mapa(sel){",open('fala.js').read()+"function mapa(sel){")
r("else if(a==='perfil')voltaPf=","else if(a==='mural'){toca('toque');muralJ()}else if(a==='perfil')voltaPf=")
r("</style>",open('viagem.css').read()+"</style>")
open(F,'w').write(t)
