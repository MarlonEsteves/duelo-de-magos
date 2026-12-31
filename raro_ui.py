# telas da raridade, da Couraça no corpo, do Selo do silêncio e do Arcanista que muda os dados de lugar
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)
def linha(ini,fim,novo):
    global t;assert t.count(ini)==1,(t.count(ini),ini);i=t.index(ini);k=t.index(fim,i);t=t[:i]+novo+t[k:]
# ---- nomes e valores ----
r("const niveisCaj=(k,at)=>","""// C 3, R 1, SR 5, EX
const GR=g=>g>15?'EX':`${M.CLN[M.classeR(g)]} ${M.nivelR(g)}`,GRb=g=>`<i class="rr r${M.classeR(g)}">${GR(g)}</i>`,emJ=()=>!!E?.eu?.jo,nvC=(X,g)=>X.jo?GR(g):`nível ${g}`;
const niveisCaj=(k,at)=>emJ()?`<span class="nvs">${[at,at+1,at+2].map(g=>g-Math.max(0,at-14)).map(g=>`<span class="${g===at?'at':''}"><b>${GR(g)}</b><u>+${M.BCG[g-1]} em todo golpe</u>${poder(k,g,true)}</span>`).join('')}</span>`:""")
r("mercenario:['Mercenário',(v,l)=>`vencer rouba ${v*(M.lugar.roubo||1)} de ouro; +${M.DUELM[l-1]+(M.lugar.rouba||0)} de dano`","mercenario:['Mercenário',(v,l,j)=>`vencer rouba ${v*(M.lugar.roubo||1)} de ouro; +${M.duelM({jo:j,nl:l})+(M.lugar.rouba||0)} de dano`")
r("const poder=(k,l=1)=>ARMA[k][1](M.FCAJ[k][l-1],l)","const poder=(k,l=1,j=emJ())=>ARMA[k][1]((j?M.FCG:M.FCAJ)[k][l-1],l,j)")
r("ARMA[X.arma][0]+(X.nl>1?` nível ${X.nl}`:'')","ARMA[X.arma][0]+(X.jo?` ${GR(X.nl)}`:X.nl>1?` nível ${X.nl}`:'')")
r("brilho:m.arma?.75+m.nl*.25:","brilho:m.arma?.75+(m.jo?1+M.classeR(m.nl):m.nl)*.25:")
r("'Couraça','metade do dano por uma rodada'","'Couraça',`aguenta ${M.courM(E?.eu)} de dano até quebrar`")
r("'Revide','escudo que devolve metade do golpe'","'Revide',`escudo que devolve ${pcR()} do golpe`")
r("`${M.PESC} montam um Selo contra um elemento`","`${M.PESC} silenciam um elemento dele por uma rodada`")
r("const item=c=>","const pcR=()=>{const v=M.volR(E?.eu);return v===.5?'metade':Math.round(v*100)+'%'};\nconst item=c=>")
r("const ESQ=['primo','refl','escudo'];","const ESQ=['primo','refl'];")
r("const ativos=m=>[m.selo!==null&&`<span class=\"e${m.selo}\">Selo de ${M.NOME[m.selo]}</span>`].filter(Boolean);","""// o que o Selo do outro calou neste mago
const ativos=m=>[m.selo!=null&&`<span class="e${m.selo}">sem ${M.NOME[m.selo]}</span>`].filter(Boolean);
// a Couraça segura o que passou dos outros escudos; quando chega a zero, quebra
async function cobriu(q,n){const X=E[q],[x,y]=ponto(q);bateEsc(q,'escudo');toca('escudo');onda(x,y,'#b8c7d9',100);numero(Math.max(100,Math.min(x,app.clientWidth-100)),y-50,X.cour?`Couraça −${n}`:'Couraça quebrou','#dbe6f2',1);vidas();if(!X.cour)msg(`<b>${q==='eu'?'Sua Couraça quebrou':'A Couraça dele quebrou'}</b>${q==='eu'?'Comprar outra conserta.':'Agora o dano vai direto na vida.'}`);await T(X.cour?300:800)}""")
r("...(q==='eu'?ativos(m):[])","...ativos(E[q==='eu'?'ele':'eu'])")
r("['escudo',{escudo:1},1,X.bag.escudo+(X===E.ele&&X.escudo?1:0)]","['escudo',{escudo:1},0,X.cour||0]")
r("`<i>${de?n+de:'×'+n}</i>`","`<i>${de?n+de:c==='escudo'?n:'×'+n}</i>`")
r("reduce((a,x)=>a+x[3],0),b=$('bag-'+q)","reduce((a,x)=>a+(x[0]==='escudo'?+(x[3]>0):x[3]),0),b=$('bag-'+q)")
r("const quando=(c,X)=>","const quando=(c,X)=>c==='escudo'?'Comprar outra conserta, sem somar.':")
r("Com ${M.PESC}, ele monta um Selo.`","Com ${M.PESC}, ele pode calar um elemento seu.`")
r(",arm:['Armadura','i_arm']};\nconst pedacos","};\nconst pedacos")
r("custoCaj(X,k)?`${X.ped[k]} de ${custoCaj(X,k)}`:`${X.ped[k]}`,ARMA[k][2]]","custoCaj(X,k)?`${X.ped[k]} de ${custoCaj(X,k)}`:`${X.ped[k]}`,ARMA[k][2]]")
r("""<small>${z.esc==='arm'?i?'pedaço':`${X.jo.parm} de ${M.custoA(X.jo)??X.jo.parm}`:z.pronto?'pronto!':'1 de 2'}</small>""","""<small>${X.jo?i?'cópia':`você tem ${z.esc==='pesc'?X.pesc:z.esc==='primo'?X.primos:X.bag[z.esc]}`:z.pronto?'pronto!':'1 de 2'}</small>""")
r("""cris=m=>`<div class="lin">""","""cris=m=>`<div class="lin">""");r("""${RAIO.repeat(m.cargas.length)}</span>`:''}</div>`;""","""${RAIO.repeat(m.cargas.length)}</span>`:''}${m.cour>0?`<span class="cou" aria-label="Couraça: aguenta ${m.cour}"><img src="arte/i_escudo.webp" alt="">${m.cour}</span>`:''}</div>`;""")
# ---- mercado ----
r("escudo:['escudo','Couraça','metade do dano']","escudo:['escudo','Couraça',M.inteira(A)?'está inteira':A.cour?'conserta':`aguenta ${M.courM(A)}`]")
r("refl:['refl','Revide','devolve metade']","refl:['refl','Revide','devolve '+pcR()]")
r("Escudo de espelho: devolve metade do golpe. Dura a rodada.'","Escudo de espelho: devolve '+pcR()+' do golpe. Dura a rodada.'")
r("'Ativada, todo golpe tira só metade. Dura a rodada.'","`Fica no corpo e aguenta ${M.courM(A)} de dano até quebrar. ${A.cour?`A sua ainda aguenta ${A.cour}. `:''}Comprar outra conserta, sem somar.`")
r("`${M.PESC} montam um Selo: apaga o maior ataque de um elemento.`","`${M.PESC} montam um Selo do silêncio: o outro mago fica uma rodada sem o elemento que você escolher.`")
r("const cabe=i=>vez&&(sel[i]!==null||total()+cs[i].v<=A.ouro);","const cabe=i=>vez&&(sel[i]!==null||total()+cs[i].v<=A.ouro&&!(cs[i].escudo&&M.inteira(A)));")
r("conta(nomeArte(cs[+q[0]]),'Falta ouro.')","conta(nomeArte(cs[+q[0]]),cs[+q[0]].escudo&&M.inteira(A)?'A sua está inteira.':'Falta ouro.')")
r("A.hoje?.[k]?'Já comprado nesta rodada.':","A.hoje?.[k]?'Já comprado nesta rodada.':k==='esc'&&M.VIT==='escudo'&&M.inteira(A)?'A sua está inteira.':")
r("${!ja&&total()+M.custa(q)<=A.ouro?'':'aria-disabled=\"true\"'}","${!ja&&total()+M.custa(q)<=A.ouro&&!(q==='esc'&&M.VIT==='escudo'&&M.inteira(A))?'':'aria-disabled=\"true\"'}")
r("esc?'Ele montou um Selo. Contra qual elemento? Você só descobre na luta.':","esc?'Ele montou um Selo do silêncio.':")
# ---- montar: Selo e cajado ----
r("(m.pesc>=M.PESC&&m.selo===null)","(m.pesc>=M.PESC&&m.selo===null&&!E.solo)")
r("`Selo de ${M.NOME[+x[1]]}`:ARMA[x][0]","`${M.NOME[+x[1]]} silenciado`:ARMA[x][0]")
r("'<b>Seu Selo está pronto</b>Contra qual elemento? Dura só esta rodada. Se não precisar, guarde.'","`<b>Usar o Selo do silêncio?</b>Escolha um elemento: ele não ataca com esse elemento nesta rodada.${M.selR(m)?` Os outros saem ${Math.round(M.selR(m)*100)}% mais fracos.`:''} Se não precisar, guarde.`")
r("`<b>Selo de ${M.NOME[+k[1]]}</b>Elimina o maior ataque de ${M.NOME[+k[1]]} dele nesta rodada. Ele não vê o elemento.`","`<b>Silenciar ${M.NOME[+k[1]]}</b>Ele não ataca com ${M.NOME[+k[1]]} nesta rodada. Ele vai saber antes de escolher as magias.`")
r("""<strong>Selo</strong>${[0,1,2,3].map(e=>""","""<strong>Silenciar</strong>${[0,1,2,3].map(e=>""")
r(":`Montar ${nm(k)}`,true)};tela();",":k[0]==='s'?`Silenciar ${M.NOME[+k[1]]}`:`Montar ${nm(k)}`,true)};tela();")
r("ha=()=>M.CAJADOS.some(k=>M.podeJ(j,k)||!m.arma&&M.podeD(j,k));","usa=x=>!m.arma||m.arma===x||(j.caj[x]||0)+1>=m.nl,ha=()=>M.CAJADOS.some(k=>m.arma?M.podeJ(j,k)&&usa(k):M.podeJ(j,k)||M.podeD(j,k));")
r("let k=null;const usa=x=>!m.arma||m.arma===x||(j.caj[x]||0)+1>=m.nl;","let k=null;")
r("`${n?`nível ${n}, `:''}${Math.min(c,j.ped[x]||0)} de ${c}`","c?`${n?`${GR(n)}, `:''}${Math.min(c,j.ped[x]||0)} de ${c}`:`${GR(n)}, vira ${M.CLN[M.classeR(n+1)]}`")
r("<b>${ARMA[k][0]}${n>1?` nível ${n}`:''}</b>${f?","<b>${ARMA[k][0]} ${GR(n)}</b>${f?")
r("j.arma=m.arma=k;m.nl=j.caj[k]}guardaJ()","j.arma=k;M.empunha(m,k)}guardaJ()")
r("j.caj[k]>1?`Nível ${j.caj[k]}`:ARMA[k][0],cor,1)","j.caj[k]>1?GR(j.caj[k]):ARMA[k][0],cor,1)")
# ---- prêmio do dragão ----
r("nk=x=>m.jo?Math.min(4,(m.jo.caj[x]||0)+1):n;","nk=x=>m.jo?M.sobeG(m.jo.caj[x]||0,(m.ped[x]||0)+M.CAJI)[0]:n;")
r("`Cajado raro do dragão${m.jo?'':`: nível ${n}`}`","`Cajado raro do dragão${m.jo?`: vale ${M.CAJI} cópias`:`: nível ${n}`}`")
r("${m.jo?`nível ${nk(x)}: `:''}","${m.jo?`${GR(nk(x))}: `:''}")
r("custoCaj(m,x)?`fica com ${nn(x)} de ${custoCaj(m,x)}`:'nível máximo'","m.jo?`você tem ${m.ped[x]||0}`:custoCaj(m,x)?`fica com ${nn(x)} de ${custoCaj(m,x)}`:'nível máximo'")
r("m.arma===k?Math.min(M.NLMAX,m.nl+1):1))}.`","m.jo?Math.max(1,m.jo.caj[k]||0):m.arma===k?Math.min(M.NLMAX,m.nl+1):1))}.`")
r("<b>${ARMA[k][0]} nível ${nk(k)}</b>${cap(poder(k,nk(k)))}. +${M.BCAJ[nk(k)]} em todo golpe.","<b>${ARMA[k][0]} ${nvC(m,nk(k))}</b>${cap(poder(k,nk(k)))}. +${m.jo?M.BCG[nk(k)-1]:M.BCAJ[nk(k)]} em todo golpe.")
r("`Nível ${n}`,cor,1);msg(`<b>Você pegou ${ARMA[k][0]} nível ${n}</b>${E.ele.arma&&!PV?`O outro mago está com ${ARMA[E.ele.arma][0]} nível ${E.ele.nl}.`","cap(nvC(m,n)),cor,1);msg(`<b>Você pegou ${ARMA[k][0]} ${nvC(m,n)}</b>${E.ele.arma&&!PV?`O outro mago está com ${ARMA[E.ele.arma][0]} ${nvC(E.ele,E.ele.nl)}.`")
# ---- bolsa da história ----
r("DEFJ={arm:['Armadura','i_arm'],escudo:['Couraça','i_escudo'],refl:['Revide','i_refl'],primo:['Primordial','i_primo']}","DEFJ={escudo:['Couraça','i_escudo'],refl:['Revide','i_refl'],primo:['Primordial','i_primo'],pesc:['Selo do silêncio','i_selo']}")
r("M.podeJ(j,k))||M.podeA(j)||['escudo','refl','primo'].some(k=>M.podeE(j,k)&&M.temE(j,k)>M.custoE(j,k)+1)}","M.podeJ(j,k))||Object.keys(DEFJ).some(k=>M.podeE(j,k)&&(k==='escudo'||!M.custoE(j,k)||M.temE(j,k)>M.custoE(j,k)+1))}")
linha("function textoJ(j,k){","function bolsaJ(){","""// o que o item faz naquele grau
const fazE=(k,g)=>{const x={jo:{mel:{[k]:g}}},pc=n=>Math.round(n*100)+'%';return k==='primo'?`golpe acima de ${M.limP(x)} não tira nada`:k==='refl'?`devolve ${pc(M.volR(x))} do golpe`:k==='escudo'?`aguenta ${M.courM(x)} de dano até quebrar`:`tira um elemento dele por uma rodada${M.selR(x)?` e deixa os outros ${pc(M.selR(x))} mais fracos`:''}`},
 fazC=(k,g)=>`${poder(k,g,true)}, +${M.BCG[g-1]} em todo golpe`;
function textoJ(j,k){const cj=!!ARMA[k],g=(cj?j.caj[k]:j.mel[k])||0,f=cj?fazC:fazE,c=cj?M.custoJ(j,k):M.custoE(j,k),nome=cj?ARMA[k][0]:DEFJ[k][0],a=f(k,g||1);let h=g+1;while(h<16&&f(k,h)===a)h++;
 const uso={escudo:'Você entra em toda luta com ela inteira.',refl:'Usar na luta gasta uma cópia.',primo:'Usar na luta gasta uma cópia.',pesc:`Usar na luta gasta ${M.PESC} cópias.`}[k];
 return[`${nome}${g?' '+GRb(g):''}`,`${g?cap(a):`Com 1 cópia, ${a}`}.${g&&c!=null&&f(k,h)!==a?` No ${GR(h)}, ${f(k,h)}.`:''}${uso?' '+uso:''}`,c]}
""")
r("`${n?`nível ${n}${c!=null?', ':''}`:''}${c!=null?`${Math.min(c,j.ped[k]||0)} de ${c}`:' máximo'}`,M.podeJ(j,k),j.arma===k)","subG(n,c,j.ped[k]||0),M.podeJ(j,k),j.arma===k)")
linha("df=Object.entries(DEFJ)","\n","df=Object.entries(DEFJ).map(([k,[n,i]])=>tile(k,n,i,'#ffd663',subG(j.mel[k]||0,M.custoE(j,k),M.temE(j,k)),M.podeE(j,k))).join('');")
r("function bolsaJ(){","""const subG=(g,c,n)=>`${g?GRb(g)+' ':''}${c==null?'máximo':c?n>=c?`tem ${n}`:`${n} de ${c}`:`vira ${M.CLN[M.classeR(g+1)]}`}`;
function bolsaJ(){""")
r("['Peça de selo',j.pesc],","");r(",...['escudo','refl','primo'].map(k=>['Meia '+DEFJ[k][0],j.pede[k]||0])","")
r("selJ==='arm'?M.podeA(j):M.podeE(j,selJ)","M.podeE(j,selJ)")
r("<h3>Cajados</h3>",'<p class="rrs"><i class="rr r0">C</i> comum <i class="rr r1">R</i> raro <i class="rr r2">SR</i> super raro <i class="rr r3">EX</i> extremamente raro</p><h3>Cajados</h3>')
r("ok?tem||selJ!=='arm'&&!caj||selJ==='arm'&&j.arm?'Melhorar':'Montar':caj||selJ==='arm'?`Faltam ${s[2]-(caj?j.ped[selJ]||0:j.parm)}${tem?'':' pedaços'}`:`Faltam ${s[2]-M.temE(j,selJ)}`","ok?s[2]===0?`Evoluir para ${M.CLN[M.classeR((caj?j.caj:j.mel)[selJ]+1)]}`:tem||!caj&&j.mel[selJ]?'Melhorar':'Montar':(n=>`${n>1?'Faltam':'Falta'} ${n} ${n>1?'cópias':'cópia'}`)(s[2]-(caj?j.ped[selJ]||0:M.temE(j,selJ)))")
r("k==='arm'?M.melhoraA(j):M.melhoraE(j,k)","M.melhoraE(j,k)")
r("arm:'Pedaço de armadura'","arm:'Couraça'");r("icoA(DEFJ[k][1],'')","icoA((DEFJ[k]||DEFJ.escudo)[1],'')")
# ---- a luta ----
r("$(quem);toca('b'+e);impacto","$(quem);if(!(d>0))return;toca('b'+e);impacto")
linha("  for(const q of['eu','ele'])if(r['bar_'+q]){","\n","  for(const q of['eu','ele'])if(r['cou_'+q])await cobriu(q,r['cou_'+q]);")
r("const p=Math.min(r.leva,X.vida),[A,B]=ponto(q),vv=M.tira(X,r.leva)","if(r.cou){X.cour-=r.cou;await cobriu(q,r.cou)}const p=Math.min(r.leva,X.vida),[A,B]=ponto(q),vv=M.tira(X,r.leva)")
r("numero(A,B-10,'−'+p,COR[el]);","if(p)numero(A,B-10,'−'+p,COR[el]);")
r("r=M.sofre(X,f),q=QS[k],[x,y]=ponto(q),p=Math.min(r.leva,X.vida);","r=M.sofre(X,f),q=QS[k],[x,y]=ponto(q),p=Math.min(r.leva,X.vida);if(r.cou){X.cour-=r.cou;bateEsc(q,'escudo');numero(Math.max(100,Math.min(x,app.clientWidth-100)),y-50,X.cour?`Couraça −${r.cou}`:'Couraça quebrou','#dbe6f2',1)}")
r("else numero(x,y-10,'−'+p,d.cor)","else if(p)numero(x,y-10,'−'+p,d.cor)")
r("X.salvo=X.primo=X.refl=X.escudo=false","X.salvo=X.primo=X.refl=false")
# Selo do silêncio
r("const danoMag=e=>","""// elemento que o Selo do outro mago calou nesta rodada
const mudoE=e=>!E.mon&&!E.final&&M.calado(E.eu,E.ele,e);
async function calou(){const e=E.ele.selo;if(e==null)return;const[x,y]=ponto('eu');toca('v2');for(const z of[60,100,140])onda(x,y,COR[e],z);numero(Math.max(110,x),y-20,`sem ${M.NOME[e]}`,COR[e],1);vidas();msg(`<b style="color:${COR[e]}">Ele silenciou ${M.NOME[e]}</b>Nesta rodada você ataca com os outros três elementos.`);await T(1500)}
const danoMag=e=>""")
r('data-e="${e}" ${es&&E.sel>=0?\'\':\'disabled\'}>','data-e="${e}" ${es&&E.sel>=0&&!mudoE(e)?\'\':\'disabled\'}>')
r("const dicaMag=e=>{","const dicaMag=e=>{if(mudoE(e))return'<small class=\"mal\">silenciado</small>';")
r("if(E.rod===1)setTimeout(todosM,2500);rola()}","if(E.rod===1)setTimeout(todosM,2500);if(!E.final)await calou();rola()}")
r("else if(E.bon)msg(`<b>Força do dragão:","else if(E.ele.selo!=null&&!E.final)msg(`<b style=\"color:${COR[E.ele.selo]}\">Seu ${M.NOME[E.ele.selo]} está silenciado</b>Só nesta rodada.`);else if(E.bon)msg(`<b>Força do dragão:")
r("const vt=E.dados.map(v=>v+E.bon),aE=M.alvo(E.eu,E.ele,vt,E.meu,E.dele,E.soltaEle),aR=M.alvo(E.ele,E.eu,vt,E.dele,E.meu,E.solta);\n","")
r("E.eu.seloOn=i===aE;E.ele.seloOn=i===aR;const v=E.dados[i]+E.bon,","const v=E.dados[i]+E.bon,vb=E.dadosE[i]+E.bon,")
r("if(r.bEu||r.bEle||r.peu||r.pele){const tx=[r.bEu&&`Seu Selo eliminou o maior ataque de ${M.NOME[b]}`,r.bEle&&`O Selo dele eliminou seu maior ataque de ${M.NOME[a]}`,","if(r.peu||r.pele){const tx=[")
r("['eu',r.bEu,r.peu,b],['ele',r.bEle,r.pele,a]","['eu',0,r.peu,b],['ele',0,r.pele,a]")
r("r.bEle||r.pele?['p','Ele segurou']:r.bEu||r.peu?","r.pele?['p','Ele segurou']:r.peu?")
# ---- Arcanista: a ordem dos dados ----
r("function colunas(){","""// dd = dados que saíram, iguais para os dois; dados = na ordem de quem joga; dadosE = na ordem do outro
function poeD(l){E.dd=[...l];E.dados=[...l];E.dadosE=[...l];E.ord=l.map((v,i)=>i);E.mv=false}
const ordE=l=>E.dd.length===3&&M.podeOrd(E.ele)?M.ordem(l).map(i=>E.dd[i]):[...E.dd],podeM=()=>E.fase==='escolhe'&&M.podeOrd(E.eu)&&E.dados.length===3&&!E.final;
// o dado vai com a magia, a carga e o que estiver nele
function trocaD(i,j){if(!podeM()||i===j)return;for(const l of[E.ord,E.dados,E.meu])[l[i],l[j]]=[l[j],l[i]];const z=k=>k===i?j:k===j?i:k;E.solta=z(E.solta);E.sac=z(E.sac??-1);E.sel=E.meu[j]===null?j:E.meu.indexOf(null);E.mv=false;toca('dado');msg('<b>Dados trocados de lugar</b>A magia de cada um foi junto.');colunas();botao();for(const k of[i,j])$('d'+k)?.animate([{transform:`translateX(${(k===i?j-i:i-j)*60}px)`},{transform:'none'}],{duration:calmo?1:240,easing:'ease-out'})}
let arra=null;app.addEventListener('pointerdown',ev=>{const b=ev.target.closest('.dado[data-d]');if(b&&podeM()&&ev.isPrimary)arra={b,x:ev.clientX,i:+b.dataset.d,m:0,id:ev.pointerId}});
addEventListener('pointermove',ev=>{if(!arra||ev.pointerId!==arra.id||!arra.b.isConnected)return;const d=ev.clientX-arra.x;if(Math.abs(d)>12)arra.m=1;if(arra.m){arra.b.style.cssText=`transform:translateX(${d}px) scale(1.05);z-index:3;position:relative`}});
addEventListener('pointerup',ev=>{const z=arra;arra=null;if(!z||!z.m||ev.pointerId!==z.id)return;const pr=ev=>{ev.stopImmediatePropagation();ev.preventDefault()};app.addEventListener('click',pr,{capture:true,once:true});setTimeout(()=>app.removeEventListener('click',pr,true),60);z.b.style.cssText='';if(!podeM())return;const l=[...app.querySelectorAll('.dado[data-d]')].map(b=>{const r=b.getBoundingClientRect();return Math.abs(r.left+r.width/2-ev.clientX)}),j=l.indexOf(Math.min(...l));if(j>=0&&j!==z.i)trocaD(z.i,j)});
addEventListener('pointercancel',()=>{if(arra)arra.b.style.cssText='';arra=null});
function colunas(){""")
r("E.dados=E.tut?[...E.tut.d]:(f=>Array.from({length:n},()=>M.rolaD(f)))(sorteP('dados'));","poeD(E.tut?E.tut.d:(f=>Array.from({length:n},()=>M.rolaD(f)))(sorteP('dados')));")
r("E.dados=l.d;fs=l.f;","poeD(l.d);fs=l.f;")
r("E.dados=[1,1,1];E.meu=[null,null,null];E.dele=[4,4,4]","poeD([1,1,1]);E.meu=[null,null,null];E.dele=[4,4,4]")
r("E.dados=dados3('dragao'+n);","poeD(dados3('dragao'+n));")
r("await troca('magias',{m:E.meu,s:E.solta,k:E.sac});","await troca('magias',{m:E.meu,s:E.solta,k:E.sac,o:E.ord});E.dadosE=ordE(o.o);")
r("const z=M.especial(E.ele,E.eu,E.dados.map(v=>v+E.bon),E.dele,null,E.rod,riv().n);","const z=M.especial(E.ele,E.eu,E.dd.map(v=>v+E.bon),E.dele,null,E.rod,riv().n);")
r("M.sacSo(E.ele,E.eu,E.dados.map(v=>v+E.bon),z.m,riv().n);","M.sacSo(E.ele,E.eu,E.dd.map(v=>v+E.bon),z.m,riv().n);if(E.visto<0&&!E.espia){const w=M.ordSo(E.ele,E.dd,z.m,z.s);z.m=E.dele=w.m;z.s=w.s;E.dadosE=w.o.map(i=>E.dd[i])}")
r("if(b<4&&M.seis(v,E.ele))","if(b<4&&M.seis(vb,E.ele))")
r("M.aplica(v,a,b,E.eu,E.ele,ca,cb)","M.aplica(v,a,b,E.eu,E.ele,ca,cb,vb)")
r("conta1(E[q],E[o],e,v,eu?ca:cb)","conta1(E[q],E[o],e,eu?v:vb,eu?ca:cb)")
r("uma carga: dado ${v}.","uma carga: dado ${q==='eu'?vb:v}.")
r("M.guarda(E.ele,E.dele,vs)}","M.guarda(E.ele,E.dele,E.dadosE.map(v=>v+E.bon))}")
r("${E.vez>=i||E.visto===i||E.mon?selo(E.dele[i]):","${E.vez>=i||E.visto===i||E.mon?selo(E.dele[i])+(E.vez>=i&&(!E.mon||E.mon.dr)&&E.dadosE[i]!==E.dados[i]?`<em class=\"ddv\">dado ${E.dadosE[i]}</em>`:''):")
r("""c.innerHTML=`<div class="tres" ${u?""","""c.innerHTML=`<div class="tres${podeM()?' mov':''}${E.mv?' mvd':''}" ${u?""")
r("<small>${E.sac>=0?'não gastar':`−${M.custoSac(X)}, +${M.forcaSac(X)}`}</small></span></button>`:''}","<small>${E.sac>=0?'não gastar':`−${M.custoSac(X)}, +${M.forcaSac(X)}`}</small></span></button>`:''}${podeM()?`<button class=\"mover\" data-c=\"mover\" aria-pressed=\"${!!E.mv}\"><span>${E.mv?'Desistir':'Mover'}<small>${E.mv?'não mover':'muda o dado'}</small></span></button>`:''}")
r("const c=b.dataset.c;if(c==='ali'){","const c=b.dataset.c;if(c==='mover'){E.mv=!E.mv;toca('toque');msg(E.mv?E.sel>=0?`<b>Trocar o dado ${E.dados[E.sel]} com qual?</b>Toque em outro dado. Também dá para arrastar.`:'<b>Mover qual dado?</b>Toque nele e depois no lugar para onde ele vai.':'');colunas();return}if(c==='ali'){")
r("if(b.dataset.d!==undefined){E.sel=+b.dataset.d;","if(b.dataset.d!==undefined&&E.mv){const d=+b.dataset.d;if(E.sel<0){E.sel=d;toca('toque');msg(`<b>Trocar o dado ${E.dados[d]} com qual?</b>Toque em outro dado.`);colunas();return}if(d===E.sel){E.mv=false;colunas();return}trocaD(E.sel,d);return}if(b.dataset.d!==undefined){E.sel=+b.dataset.d;")
# monstro e dragão
r("const lg={m:[...E.meu],s:E.solta,","const lg={m:[...E.meu],s:E.solta,o:[...E.ord],")
r("z=q?{m:tres5(q.m),s:de3(q.s)}:M.especial(E.ele,E.eu,E.dados,M.cacador(E.dados,E.ele,m2,riv().n),m2,E.rod,riv().n);","z=q?{m:tres5(q.m),s:de3(q.s)}:(k=>M.ordSo(E.ele,E.dd,k.m,k.s,m2))(M.especial(E.ele,E.eu,E.dados,M.cacador(E.dados,E.ele,m2,riv().n),m2,E.rod,riv().n));E.dados=q?ordE(q.o):z.o.map(i=>E.dd[i]);")
r("await troca('dragao',{m:E.meu,s:E.solta,c:E.apo});","await troca('dragao',{m:E.meu,s:E.solta,c:E.apo,o:E.ord});E.dadosE=ordE(o.o);")
r("X.arma==='critico'&&E.dados[i]===6)await critico(q);const dn=M.caca(E.dados[i],e,9.5,X,1,sc).dano;","X.arma==='critico'&&[E.dados,E.dadosE][k][i]===6)await critico(q);const dn=M.caca([E.dados,E.dadosE][k][i],e,9.5,X,1,sc).dano;")
r("M.guarda(B,z.m.slice(0,i+1),E.dados)","M.guarda(B,z.m.slice(0,i+1),E.dadosE)")
r("l=>`estratégia: cada carga bate +${M.ARC[l]}`","l=>`estratégia: muda os dados de lugar; cada carga bate +${M.ARC[l]}`")
r("Joga na estratégia. Cada carga que você solta bate +${M.ARC[l]}.","Joga na estratégia. É o único que muda os dados de lugar. Cada carga que você solta bate +${M.ARC[l]}.")
r(".replace(/^[^:]*: /,'agora com ')",".replace(/^[^:]*: (muda os dados de lugar; )?/,'agora com ')")
# ---- PVP ----
r("VERP=2","VERP=3");r("'refl','escudo','bag',","'refl','cour','bag',")
# a parte da caça leva os 9 primeiros campos: a Couraça está entre eles
# ---- textos ----
r("Um escudo corta metade de todo golpe dele, mas não segura o veneno.","Ele usa uma Couraça enorme, mas o veneno passa por ela.")
r("{mina:5,v:15},{escudo:true,v:15}]","{mina:5,v:15},{escudo:true,v:10}]")
r("['escudo','<b>Couraça</b>','Corta metade de todo golpe da rodada.']","['escudo','<b>Couraça</b>','']")
r("else A.bag[k]=1;await luta([6],[1],{s:0});","else if(k==='escudo')M.poeC(A);else A.bag[k]=1;await luta([6],[1],{s:0});")
r("   await faz(n?`Ele carregou outra vez. Abra a bag: agora é o ${nm}.`.replace('o <b>Couraça','a <b>Couraça'):","   if(k==='escudo')await fala(`A <b>Couraça</b> é diferente: não precisa ativar. Fica no seu corpo desde a compra e aguenta ${M.courM(A)} de dano. O número está no alto da tela.`,{baixo:1});else{await faz(n?`Ele carregou outra vez. Abra a bag: agora é o ${nm}.`:")
r("`[data-ativa=\"${k}\"]`,()=>A[k]);","`[data-ativa=\"${k}\"]`,()=>A[k])}")
r("await faz('Está na sua frente. Lance qualquer magia.'","await faz(k==='escudo'?'Ele vem com três cargas. Lance qualquer magia.':'Está na sua frente. Lance qualquer magia.'")
r("'A Couraça é a mais simples das três.'","A.cour?`Ela segurou tudo e ainda aguenta ${A.cour}.`:'Ela segurou o que podia e quebrou. O resto do golpe passou. Para consertar, compre outra.'")
r("Os escudos aparecem no mercado e duram uma rodada. Escolha bem a hora.","Os três aparecem no mercado. Primordial e Revide duram uma rodada: escolha bem a hora. A Couraça fica até quebrar.")
r("p:'Quanto tempo dura um escudo ativado?'","p:'Quanto tempo dura o Escudo primordial ativado?'")
i=t.index('</style>');t=t[:i]+""".rr{font:700 15px/1 Teko,sans-serif;font-style:normal;display:inline-block;padding:3px 6px 1px;border-radius:6px;color:#06181e;background:#c5d3d6;white-space:nowrap;vertical-align:1px}.rr.r1{background:#6cc3ff}.rr.r2{background:#c79bff}.rr.r3{background:linear-gradient(90deg,#ffe68a,#ffb03a)}.ficha b .rr{font-size:19px}.rdb{top:min(104px,calc(100% - 36px))}.rrs{margin:10px -6px 0;font:500 clamp(11.5px,3.25vw,14px)/1.9 Barlow,sans-serif;color:#cfe0dc;text-align:center}.rrs .rr{margin-left:4px;font-size:14px;padding-inline:4px}
.cou{display:inline-flex;align-items:center;gap:4px;background:#06181ed0;border-radius:9px;padding:2px 8px 0 3px;font:700 19px/1 Teko,sans-serif;color:#dbe6f2}.cou img{width:21px;height:21px;border-radius:5px;object-fit:cover;margin-bottom:2px}.lin.ap{gap:4px}
.tres.mov .dado{touch-action:none}.tres.mvd .dado:not(.vez){outline:2px dashed #ffd663;outline-offset:2px}.ddv{display:block;font:700 15px/1 Teko,sans-serif;font-style:normal;color:#ffd663;text-align:center;margin-top:2px}
.extra button.mover{border-color:#c9f2e6;color:#c9f2e6}.extra button.mover[aria-pressed=true]{background:#c9f2e6;color:#06181e}.extra:has(.mover) .ico{display:none!important}@media (orientation:landscape) and (max-height:500px){.extra:has(.mover)>button{min-height:40px!important;padding-block:2px 0!important}.extra:has(.mover) small{font-size:10.5px!important}.extra:has(.mover) span{font-size:16px!important}.extra:has(.mover){margin-top:4px!important}}
"""+t[i:]
open(F,'w').write(t)
for x in["nível ${","BCAJ[","metade do golpe","'arm'","bEu","bEle","seloOn","E.dados[","armadura"]:
    import re
    for m in re.finditer(re.escape(x),t):
        print(x,'|',t[max(0,m.start()-70):m.start()+60].replace('\n',' '))
