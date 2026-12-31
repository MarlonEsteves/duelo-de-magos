# telas das cinco classes novas e dos monstros que mudam de elemento
import re,os,json
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
NOV=['xama','alquimista','necromante','cronomante','bruxo','b0','b1','b2','b3']
r('const ARTI=new Set([','const ARTI=new Set(['+''.join('"%s", '%n for n in NOV))
# ---- textos
r("se não estiver quase sem vida.`]},gr=X=>","""se não estiver quase sem vida.`],xama:['Xamã',l=>'duas vidas: quando cai, volta no corpo de um animal','#ffc861',l=>`Tem menos vida, mas duas. Quando cai, escolhe um animal da floresta e volta no corpo dele. O animal só ataca com o seu elemento, mas tem um dom. Lobo (Fogo) bate mais quando perde no elemento, urso (Terra) aguenta o golpe, águia (Ar) desvia do primeiro, anaconda (Água) aperta quem ganha dela. O cajado Caçador bate um pouco mais nele.`],alquimista:['Alquimista',l=>`transmutação: os quatro elementos batem com a força do seu mais forte, e cada poção dá +${M.ALQ[l]} no próximo golpe`,'#ffab4d',l=>`Muda de elemento quando quer. Os quatro elementos batem com a força do seu mais forte, sem gastar nada. As poções curam 25% a mais nele, e cada uma deixa o próximo golpe com +${M.ALQ[l]}.`],necromante:['Necromante',l=>`companhia: um espírito bate ${M.NEC[l]} no fim de cada rodada`,'#7df0b0',l=>`Traz de volta o espírito de uma criatura morta. Ele ataca junto: depois dos três dados, tira ${M.NEC[l]} do outro mago.`],cronomante:['Cronomante',l=>`tempo: +${M.CRO0} em todo golpe, e +${M.CROK} a cada rodada`,'#9fc4ff',l=>`Joga com o tempo. Todo golpe bate +${M.CRO0}, e a cada rodada que passa soma mais ${M.CROK}, até +${M.CROM}.`],bruxo:['Bruxo',l=>`maldição: dados de 10 lados, e ${M.MALD[l]} em quem usar o elemento amaldiçoado`,'#c78bff',l=>`Joga três dados de dez lados. A cada rodada, amaldiçoa um elemento: se o outro mago usar esse elemento, perde ${M.MALD[l]} de vida, uma vez por rodada.`]},ESPS=[['Anaconda','a anaconda','da anaconda'],['Lobo','o lobo','do lobo'],['Águia','a águia','da águia'],['Urso','o urso','do urso']],apC=()=>{const n=insigDe(H.f);return M.CAMINHOS.filter(c=>{const k=Object.values(M.CAMR).indexOf(c);return k<0||k<n})},curtaC=(c,l)=>cap(CAM[c][1](l).split(':')[0]),gr=X=>""")
r("const afim=c=>`","const afim=c=>c==='xama'?`Usa qualquer elemento, mas é melhor no do animal em que virar: se perder nele, o golpe cai ${M.VELC} em vez de ${M.VEL}. Cajado: ${ARMA[M.CAJCL[c]][0]}.`:`")
r("(X=>X.cam&&M.AFEL[X.cam]===(eu?b:a)?M.VELC:M.VEL)","(X=>X.cam&&M.af(X)===(eu?b:a)?M.VELC:M.VEL)")
# cartões das classes: nove
r("<small>${CAM[x][1](gr(m))}</small></span></button>`}).join('')}</div>`;\n  msg(k?`<b>${CAM[k][0]}","<small>${curtaC(x,gr(m))}</small></span></button>`}).join('')}</div>`;\n  msg(k?`<b>${CAM[k][0]}")
i=t.index("<div class=\"magias caj cam\">${M.CAMINHOS.map(x=>`<button");j=t.index("</div>",i)
t=t[:i]+"""<div class="magias caj cam">${M.CAMINHOS.map(x=>{const ok=apC().includes(x),q=Object.values(M.CAMR).indexOf(x);return`<button class="mag${pint(x)[0]}" style="color:${CAM[x][2]}${ARTI.has(x)?`;--a:url(arte/i_${x}.webp)`:''}" data-cj="${x}" ${j.cam===x||!ok?'disabled':''} aria-pressed="${k===x}"><span>${CAM[x][0]}<small>${j.cam===x?'sua classe hoje':ok?curtaC(x,l):`vença ${REINO[q].mestre}`}</small></span></button>`}).join('')}"""+t[j:]
r("M.viraJ(H.j,selC)","M.viraJ(H.j,selC,apC())")
r("Vencer um mestre novo dá uma troca.","Vencer um mestre novo ensina a classe dele e dá uma troca.")
r("${tcn?'<p>Você pode trocar de classe uma vez, na bolsa.</p>'","${med&&novo&&M.CAMR[pJ(f)]?`<p>Você aprendeu a classe <b style=\"color:${CAM[M.CAMR[pJ(f)]][2]}\">${CAM[M.CAMR[pJ(f)]][0]}</b>.${tcn?' Você pode trocar de classe uma vez, na bolsa.':jc?.cam?'':' Ela vai estar na lista quando você escolher a sua.'}</p>`:tcn?'<p>Você pode trocar de classe uma vez, na bolsa.</p>'")
# ---- escolha antes dos dados: espírito do Xamã e maldição do Bruxo
r("async function eleVirou(c){","""async function preparo(){const X=E.eu;if(E.final||E.tut||X.cam!=='bruxo')return;const l=gr(X);let k=X.mal;if(k==null){const a=M.visto(E.ele).atk;k=a.indexOf(Math.max(...a))}E.fase='carta';jogada();pinta();vidas();
 $('passos').innerHTML=`<li aria-current="step" style="grid-column:1/-1">Maldição</li>`;
 const tela=()=>{$('cols').className='';$('cols').innerHTML=`<div class="magias mons">${[0,1,2,3].map(e=>`<button class="mag e${e}" data-p="${e}" aria-pressed="${k===e}">${icoA('i_e'+e)}<span>${M.NOME[e]}<small>${M.visto(E.ele).atk[e]>0?'ele já usou':'ele ainda não usou'}</small></span></button>`).join('')}</div>`;
  msg(`<b style="color:${COR[k]}">Amaldiçoar ${M.NOME[k]}</b>Se ele usar ${M.NOME[k]} nesta rodada, perde ${M.MALD[l]} de vida, uma vez só. Ele vai saber antes de escolher.`);go(`Amaldiçoar ${M.NOME[k]}`,true)};tela();
 for(;;){const v=await escolhe();if(v==='go')break;k=+v;toca('toque');tela()}
 X.mal=k;$('cols').innerHTML='';pinta();vidas();const[x,y]=ponto('ele');toca('bom');for(const z of[60,110,160])onda(x,y,COR[k],z);faisca(x,y,COR[k],36,9);numero(Math.max(90,Math.min(x,app.clientWidth-90)),y-20,`${M.NOME[k]} amaldiçoad${k===0||k===3?'a':'o'}`,COR[k],1);await T(700)}
// o Xamã caiu: escolhe o animal e volta no corpo dele
const DOMA=['Se ele ganhar no elemento, a anaconda aperta: o golpe seguinte dele sai pela metade.',`Se perder no elemento, o lobo não enfraquece: bate com tudo e mais ${M.ACUADO}.`,'Voa e desvia do primeiro golpe de cada rodada.',`Se perder no elemento, o couro do urso segura os ${M.VEL} de dano a mais.`];
async function escolheB(){const X=E.eu,c=$('cols'),ps=$('passos'),f0=E.fase,m0=[...c.childNodes],p0=[...ps.childNodes],k0=c.className,g=$('msg')?.innerHTML;let k=X.esp;const q=E.mon?-1:M.visto(E.ele).atk,mx=q<0?0:Math.max(...q),z=mx>0?q.indexOf(mx):-1;E.fase='carta';jogada();ps.innerHTML='<li aria-current="step" style="grid-column:1/-1">Escolha o seu animal</li>';
 const tela=()=>{c.className='';c.innerHTML=`<div class="magias caj cam esps">${[1,3,2,0].map(e=>`<button class="mag pint" style="color:${COR[e]};--a:url(arte/i_b${e}.webp)" data-p="${e}" aria-pressed="${k===e}"><span>${ESPS[e][0]}<small>${M.NOME[e]}: ${X.atk[e]} de ataque</small></span></button>`).join('')}</div>`;msg(`<b style="color:${COR[k]}">Voltar no corpo ${ESPS[k][2]}</b>${X.vida} de vida, só ataca com ${M.NOME[k]}. ${DOMA[k]}${z>=0?` Ele investe em ${M.NOME[z]}.`:''}`);go(`Virar ${ESPS[k][1].slice(2)}`,true)};tela();
 for(;;){const v=await escolhe();if(v==='go')break;k=+v;toca('toque');tela()}
 X.esp=k;E.fase=f0;ps.replaceChildren(...p0);c.className=k0;c.replaceChildren(...m0)}
async function trocaC(){const n=['eu','ele'].filter(q=>E[q].pel&&!E['pv'+q]);if(!n.length)return;for(const q of n){E['pv'+q]=1;const[x,y]=ponto(q);toca('b3');faisca(x,y,'#ffc861',40,9);msg(`<b style="color:#ffc861">${q==='eu'?'Você caiu':'O Xamã caiu'}</b>${q==='eu'?'Mas ainda não acabou: você tem um segundo corpo.':'Mas ele volta no corpo de um animal.'}`);await T(1300);if(q==='eu')await escolheB()}
 if(PV){if(E.mon&&!E.mon.dr){if(n[0]==='ele')E.ele.esp=de4(E.lo?.x?.esp)}else{const o=await troca('corpo',{p:E.eu.esp},false);if(n.includes('ele'))E.ele.esp=de4(o.p)}}
 for(const q of n){const X=E[q],e=X.esp,l=E.mon&&!E.mon.dr?E.meu:q==='eu'?E.meu:E.dele;if(Array.isArray(l))for(let i=Math.max(0,E.vez+1);i<l.length;i++)if(l[i]!=null&&l[i]<4)l[i]=e;pinta();vidas();colunas();botao();const[x,y]=ponto(q);toca('ganhou');toca('v'+e);for(const z of[70,120,170])onda(x,y,COR[e],z);faisca(x,y,COR[e],50,10);parte(e,x,y,12,60);msg(`<b style="color:${COR[e]}">${q==='eu'?'Você voltou':'Ele voltou'} no corpo ${ESPS[e][2]}</b>${X.vida} de vida. Agora só ataca com ${M.NOME[e]}. ${M.NOME[(e+3)%4]} vence ${M.NOME[e]}.`);numero(Math.max(100,Math.min(x,app.clientWidth-100)),y-20,ESPS[e][0],COR[e],1);await T(q==='eu'?1500:2200)}}
async function eleVirou(c){""")
r("await montar();if(PV){","await montar();await preparo();if(PV){")
# o que fica à vista em cada mago
r("sem ${M.NOME[m.selo]}</span>`]","sem ${M.NOME[m.selo]}</span>`,m.cam==='bruxo'&&m.mal!=null&&!m.jaM&&`<span class=\"e${m.mal}\">maldição em ${M.NOME[m.mal]}</span>`]")
r("veneno ${m.veneno}</span>`:'',","veneno ${m.veneno}</span>`:'',m.cam==='xama'&&m.pel?`<span style=\"color:${COR[m.esp]}\">no corpo ${ESPS[m.esp][2]}</span>`:'',m.cam==='cronomante'?`<span style=\"color:${CAM.cronomante[2]}\">tempo +${M.forcaCl(m)}</span>`:'',m.buf?`<span style=\"color:${CAM.alquimista[2]}\">próximo golpe +${M.pcl(m,M.ALQ)}</span>`:'',")
# maldição e espírito do Necromante depois do golpe
r("  for(const[q,o,d,e]of[['eu','ele',r.volta.eu,a]","""  for(const[q,o]of[['eu','ele'],['ele','eu']]){const md=r['mal_'+o],nc=r['nec_'+o],[x,y]=ponto(o),e=o==='eu'?a:b;if(md){msg(`<b style="color:#c78bff">A maldição pegou</b>${o==='eu'?'Você usou':'Ele usou'} ${M.NOME[e]}: −${md} de vida.`);toca('b2');for(const z of[60,100,140])onda(x,y,'#c78bff',z);faisca(x,y,'#c78bff',34,8);numero(x,y-20,'−'+md,'#c78bff');vidas();await T(760)}
   if(nc){msg(`<b style="color:#7df0b0">O espírito ${q==='eu'?'que você trouxe':'do Necromante'} atacou</b>${o==='eu'?'Você perde':'Ele perde'} ${nc}.`);const[X,Y]=ponto(q);toca('v2');faisca(X,Y-30,'#7df0b0',26,8);await T(260);toca('b2');for(const z of[60,100,140])onda(x,y,'#7df0b0',z);faisca(x,y,'#7df0b0',34,8);numero(x,y-20,'−'+nc,'#7df0b0');treme(0);vidas();await T(760)}}
  for(const[q,o,d,e]of[['eu','ele',r.volta.eu,a]""")
r("const x=r.ele+r.volta.ele,y=r.eu+r.volta.eu,","const x=r.ele+r.volta.ele+(r.mal_ele||0)+(r.nec_ele||0),y=r.eu+r.volta.eu+(r.mal_eu||0)+(r.nec_eu||0),")
# poção do Alquimista
r("`Beber +${p}`","`Beber +${M.cu(p,X)}`")
r("p0=X.pos;X.pos=E.sel;try{return danoMg1(e,X)}finally{X.pos=p0}}","p0=X.pos,b0=X.buf;X.pos=E.sel;if(E.meu.slice(0,E.sel).some(z=>z!==4))X.buf=0;try{return danoMg1(e,X)}finally{X.pos=p0;X.buf=b0}}")
# ---- dado de dez lados
r("const cubo=v=>","const dez=v=>`<div class=\"cubo dez\"><svg viewBox=\"0 0 60 60\" aria-hidden=\"true\"><path d=\"M30 2L56 22 54 40 30 58 6 40 4 22Z\" fill=\"#3a1f5c\"/><path d=\"M30 2L46 34 30 44 14 34Z\" fill=\"#8a55d6\"/><path d=\"M30 2L56 22 46 34Z\" fill=\"#6a3cb0\"/><path d=\"M30 2L4 22 14 34Z\" fill=\"#a775ee\"/><path d=\"M46 34L54 40 30 58 30 44Z\" fill=\"#4b2a80\"/><path d=\"M14 34L6 40 30 58 30 44Z\" fill=\"#5d369a\"/><path d=\"M30 2L56 22 54 40 30 58 6 40 4 22Z\" fill=\"none\" stroke=\"#e3ccff\" stroke-width=\"1.5\" stroke-linejoin=\"round\"/></svg><b>${v}</b></div>`,ehDez=()=>!E.final&&!E.tut&&M.topo(E.mon?.q==='ele'?E.ele:E.eu)===10,cubo=v=>")
r("id=\"d${i}\">${cubo(v)}","id=\"d${i}\">${ehDez()?dez(v):cubo(v)}")
r("rotateX(${VIRA[v][0]+x}deg) rotateY(${VIRA[v][1]+y}deg)`;","rotateX(${VIRA[v][0]+x}deg) rotateY(${VIRA[v][1]+y}deg)`;if(c.classList.contains('dez'))return c.animate([{transform:`translate(${s*120}px,-260px) rotate(${s*700}deg)`,easing:'ease-in'},{transform:`translate(${s*18}px,0) rotate(${s*220}deg)`,offset:.55,easing:'ease-out'},{transform:`translate(${s*7}px,-34px) rotate(${s*80}deg)`,offset:.73,easing:'ease-in'},{transform:'none'}],{duration:720+i*100}).finished;")
r("function poeD(l){E.dd=[...l];E.dados=[...l];E.dadosE=[...l];","function poeD(l,k='x'){const z=X=>E.final||E.tut?[...l]:M.dz(X,l,sorteP('dez'+k));E.dd=z(E.eu);E.ddE=z(E.ele);E.dados=[...E.dd];E.dadosE=[...E.ddE];")
r("const ordE=l=>E.dd.length===3&&M.podeOrd(E.ele)?M.ordem(l).map(i=>E.dd[i]):[...E.dd]","const ordE=l=>E.ddE.length===3&&M.podeOrd(E.ele)?M.ordem(l).map(i=>E.ddE[i]):[...E.ddE]")
r("poeD(l.d);fs=l.f;","poeD(l.d,'caca'+n);fs=l.f;")
r("poeD(dados3('dragao'+n));","poeD(dados3('dragao'+n),'dragao'+n);")
r("M.magiasD(B,A,E.dados,mo","M.magiasD(B,A,E.ddE,mo")
r("M.pensa(E.dados.map(v=>v+E.bon),E.ele","M.pensa(E.ddE.map(v=>v+E.bon),E.ele")
r("E.dd.map(v=>v+E.bon)","E.ddE.map(v=>v+E.bon)",2)
r("M.ordSo(E.ele,E.dd,","M.ordSo(E.ele,E.ddE,",2)
r("z.o.map(i=>E.dd[i])","z.o.map(i=>E.ddE[i])",1);r("w.o.map(i=>E.dd[i])","w.o.map(i=>E.ddE[i])")
r("M.especial(E.ele,E.eu,E.dados,M.cacador(E.dados,E.ele,","M.especial(E.ele,E.eu,E.ddE,M.cacador(E.ddE,E.ele,")
r("&&E.dados[i]===6)","&&E.dados[i]===M.topo(X))")
r("[E.dados,E.dadosE][k][i]===6","[E.dados,E.dadosE][k][i]===M.topo(X)")
# ---- monstros
r("selo=e=>e===4?","selo=e=>e===5?'<span class=\"selo q\"><span>?</span></span>':e===4?")
r("mo.dr?M.DRAG[mo.dr].nome:CRIA[mo.nivel-1][mo.el]","mo.dr?M.DRAG[mo.dr].nome:CRIA[mo.nivel-1][mo.el0??mo.el]")
r("const i=mo.nivel-1,nb='m'+mo.el+i,","const i=mo.nivel-1,nb='m'+(mo.el0??mo.el)+i,")
r("E.res=[];E.meu=[null,null,null]};leva(0);","E.res=[];E.meu=[null,null,null];l.q=l.q||(f=>[f(),f(),f()])(sorteP('muda'+n));E.sq=l.q;verEl()};\n const verEl=()=>{const mo=E.mon;if(mo?.muda){mo.sq=[...E.sq];E.dele=[mo.el,5,5]}};leva(0);")
r("E.mon=Object.assign(mo,{q});E.dele=[el,el,el];","E.mon=Object.assign(mo,{q});E.dele=[el,el,el];verEl();")
r("(E.visto===i||E.tut?.v)&&es?","(E.visto===i||E.tut?.v||E.mon?.muda)&&es?")
r(" const golpe=async(i,rapido)=>{const mo=E.mon;"," const golpe=async(i,rapido)=>{const mo=E.mon;mo.nx=null;const f=await golpe1(i,rapido);if(mo.nx!=null&&mo.vida>0&&E[mo.q].vida>0){mo.el=mo.nx;if(i<2)E.dele[i+1]=mo.el;const[x,y]=ponto('mon');toca('v2');onda(x,y,COR[mo.el],110);parte(mo.el,x,y,8,40);numero(x,y-46,M.NOME[mo.el],COR[mo.el],1);placa(mo);pinta();$('est').innerHTML='';colunas();botao();await T(rapido?160:420)}return f};\n const golpe1=async(i,rapido)=>{const mo=E.mon;")
r("r=M.golpeia(E.dados[i],e,mo,X,f,sc),","r=M.golpeia(E.dados[i],e,mo,X,f,sc),_=mo.muda&&(mo.nx=mo.el,mo.el=el),")
r("const danoMag=e=>{","const cego=()=>E.mon?.muda&&E.sel>0,danoMag=e=>{")
r("M.caca(v,e,E.mon.el,X,1,c).dano","(b=>{const d=M.caca(v,e,cego()?e:E.mon.el,X,1,c).dano;X.buf=b;return d})(X.buf)")
r("k=f?` <u>+${f}</u>`:'';return E.mon?(","k=f?` <u>+${f}</u>`:'';return E.mon&&!cego()?(")

r("${el===null?'Derrotado, ele pode dar cristais desse elemento.':fraco(el)}","${el===null?'Se ele não derrubar, o prêmio vai para você.':`${fraco(el)} Se ele não derrubar, o prêmio vai para você.`}")
r("para você</b>${fraco(X)} O nível você escolhe na luta.","para você</b>${fraco(X)} Se você não derrubar, o prêmio vai para ele.")
r("Vença em até 3 ataques: depois o prêmio maior diminui.`):fraco(el)}","Vença em até 3 ataques: depois o prêmio maior diminui.`):`${fraco(el)} Bate de ${M.monstro(k,el,E.rod).dano+1} a ${M.monstro(k,el,E.rod).dano+6}.`}")
r("m1.rei?'Derrube a defesa do reino':'Vença em até 3 ataques'}</b>${m1.rei?'':'Depois o prêmio maior diminui. '}","m1.rei?'Derrube a defesa do reino':m1.muda?'Ele muda de elemento a cada golpe':'Vença em até 3 ataques'}</b>${m1.rei?'':m1.muda?'Você só vê o primeiro. ':'Depois o prêmio maior diminui. '}")
r("m1.h<5?'nos próximos 2 ataques':'agora'","m1.h<6?'nos próximos 3 ataques':'agora'")
r("`leva só ${M.premio(mo).ouro} de ouro`","`leva só ${M.premio(mo).ouro} de ouro${mo.dono?', e o prêmio vai para ele':''}`")
r("up[i]=M.recebe(E[q],pr[i],par[i].el,i&&!PV?'atk':'solto')})","up[i]=M.recebe(E[q],pr[i],par[i].el0??par[i].el,i&&!PV?'atk':'solto');const x=M.entrega(par[1-i]);if(x){M.recebe(E[q],x,par[1-i].el0,i&&!PV?'atk':'solto');pr[i].x=`${i?'Você não derrubou o seu: ele ganhou':'Ele não derrubou o monstro que você escolheu: você ganhou'} mais ${x.ouro} de ouro e ${x.cri} cristais de ${M.NOME[par[1-i].el0]}. `}})")
r("COR[par[i].el],1),250)","COR[par[i].el0??par[i].el],1),250)")
r("de ${M.NOME[mo.el]}`].filter(Boolean).join(', ').replace(/, ([^,]*)$/,' e $1');","de ${M.NOME[mo.el0??mo.el]}`].filter(Boolean).join(', ').replace(/, ([^,]*)$/,' e $1');")
r("${up[1]?` e subiu para o level ${nivelDe(E.ele)}`:''}.`);if(esp[0]","${up[1]?` e subiu para o level ${nivelDe(E.ele)}`:''}. ${pr[0].x||''}${pr[1].x||''}`);if(esp[0]")
r("PARTE=['vida',","PARTE=['buf','esp','pel','max','vida',");r("PARTE.slice(0,9)","PARTE.slice(0,13)")
r("VERP=7","VERP=13")
r("</style>",".cam:has(.pint),.clj .cam{grid-template-columns:repeat(3,minmax(0,1fr))!important}.cam .mag.pint,.clj .cam .mag{height:clamp(84px,14.5vh,150px)!important}.cam .mag.pint span{font-size:21px;line-height:1}.cam .mag.pint small{font-size:14px!important;line-height:1.1;display:block;white-space:normal}.esps:has(.pint){grid-template-columns:1fr 1fr!important}.esps .mag.pint{height:clamp(112px,19vh,180px)!important}@media (orientation:landscape) and (max-height:540px){.cam:has(.pint){grid-template-columns:repeat(5,minmax(0,1fr))!important}.cam .mag.pint{height:24vh!important;padding:3px 1px!important}.cam .mag.pint span{font-size:13.5px!important}.cam .mag.pint small{font-size:10px!important}.esps .mag.pint{height:44vh!important}.extra button>.ico{width:20px!important;height:20px!important}.extra button{font-size:15px!important;gap:2px!important}.esps:has(.pint){grid-template-columns:repeat(4,minmax(0,1fr))!important}.clj .cam{grid-template-columns:repeat(5,minmax(0,1fr))!important}}.dez{display:grid;place-items:center;filter:drop-shadow(0 5px 5px #0009)}.dez svg{position:absolute;inset:0;width:100%;height:100%}.dez b{position:relative;font:700 27px/1 Teko,sans-serif;color:#fff;text-shadow:0 2px 3px #000a;margin-top:1px}</style>",t.count("</style>"))
# ---- Xamã na luta
r("m=E[q==='al'?'ele':q],outro=mo&&mo.q!==q&&q!=='al';","m=E[q==='al'?'ele':q],outro=mo&&mo.q!==q&&q!=='al';if(!outro&&m?.pel&&FIG['an'+m.esp])return{img:'an'+m.esp+(q==='ele'?'':'c'),f:FIG['an'+m.esp+(q==='ele'?'':'c')],peso:.6,lado:1,manto:-2,rig:window.ANR?.['an'+m.esp+(q==='ele'?'':'c')],...(m.esp===2?{voa:.2,bate:5}:{}),bicho:1,esc:(E.mon?.dr?.6:q==='eu'?.74:q==='al'?.78:1.02)*(m.esp===2?.88:1),id:q==='al'?'ele':q,cor:COR[m.esp],brilho:0};")
r("return M.bate(v+E.bon,c,e,X,{def:[0,0,0,0],cam:null})}","return M.noAnimal(M.bate(v+E.bon,c,e,X,{def:[0,0,0,0],cam:null}),X,E.ele)}")
r("const mudoE=e=>!E.mon&&!E.final&&M.calado(E.eu,E.ele,e);","const mudoE=e=>!E.final&&(E.eu.pel?e!==E.eu.esp:!E.mon&&M.calado(E.eu,E.ele,e));")
r("const lo=PV&&await troca('caca',{l:LOG},false);","const lo=PV&&await troca('caca',{l:LOG},false);E.lo=lo;")
r("  for(const[q,o,d,e]of[['eu','ele',r.volta.eu,a]","""  for(const[q,o]of[['eu','ele'],['ele','eu']]){const X=E[q],w=X.pel&&!X.fin&&E['pv'+q]?r['desv_'+q]?'desviou':r['ape_'+q]?'apertou':r['dom_'+q]:0;if(w){const[x,y]=ponto(w==='apertou'?o:q),k=X.esp;toca('bom');for(const z of[60,100])onda(x,y,COR[k],z);numero(x,y-46,w,COR[k],1);await T(620)}}
  await trocaC();
  for(const[q,o,d,e]of[['eu','ele',r.volta.eu,a]""")
r("for(const q of['eu','ele'])if(f[q].vive)await segunda(q)}","for(const q of['eu','ele'])if(f[q].vive)await segunda(q);await trocaC()}")
r("await T(rapido?380:950);if(vv)await T(1200);","await T(rapido?380:950);if(vv)await T(1200);await trocaC();")
r("for(const k of[0,1])if(vv[k])await segunda(QS[k]);","for(const k of[0,1])if(vv[k])await segunda(QS[k]);await trocaC();")
r("x.h=H/s;x.y=Y(longe?chaoE:chaoP);","x.h=H/s;x.y=Y(x.bicho&&!longe?h*.985:longe?chaoE:chaoP);")
r("longe?Math.max(w*.23,l*.5+4):Math.max(w*.27,l*.4));x.orbe=null;","longe?Math.max(w*.23,l*.5+4):Math.max(w*.27,l*(x.bicho?.47:.4)));x.orbe=null;")
r("if(mudoE(e))return'<small class=\"mal\">silenciado</small>';","if(mudoE(e))return`<small class=\"mal\">${E.eu.pel?`só ${M.NOME[E.eu.esp]}`:'silenciado'}</small>`;")
r("const voa2=voa;voa=async function(e,de,q,forca,alvo){if(!Ef.ok||!usaGL()||calmo||de==='mon')return voa2(e,de,q,forca,alvo);",r"""const voa2=voa;
// juntas dos animais do Xamã: pescoço, cauda, asas
var ANR={
an0:[[.5,.3,.5,.93,.3,.07,1.1,0]],an0c:[[.5,.3,.52,.93,.3,.07,1.1,0]],
an1:[[.55,.7,.82,.48,.3,.03,1.1,0],[.24,.5,.04,.36,.15,.08,1.5,1]],an1c:[[.72,.62,.8,.95,.26,.03,1.1,0],[.36,.44,.05,.14,.22,.09,1.5,1]],
an2:[[.41,.63,.05,.92,.36,-.27,5,0,3],[.59,.63,.95,.92,.36,.27,5,0,3],[.22,.78,.03,.95,.26,-.16,5,-.9,3],[.78,.78,.97,.95,.26,.16,5,-.9,3],[.5,.28,.5,.02,.24,.05,1.3,0]],
an2c:[[.43,.63,.04,.9,.36,-.27,5,0,3],[.57,.63,.96,.9,.36,.27,5,0,3],[.23,.76,.02,.93,.26,-.16,5,-.9,3],[.77,.76,.98,.93,.26,.16,5,-.9,3],[.5,.28,.5,.02,.24,.05,1.3,0]],
an3:[[.5,.8,.48,.4,.3,.03,1,0]],an3c:[[.68,.7,.95,.52,.25,.035,1,0]]};
// ataque do animal do Xamã: ele recua, salta no alvo com o seu elemento e volta. Fogo do lobo, pedra do urso, vento da águia, água da anaconda
const CORPOE=[(x,y,h)=>{gota(x,y,3,h*.22);poe({k:'g',x:x+R(-h,h)*.15,y:y+R(-h,h)*.15,c:COR[0],w:h*.2,n:10})},(x,y,h)=>{for(let i=0;i<4;i++)P.push({k:'f',x:x+R(-h,h)*.24,y:y+R(-h,h)*.2,vx:R(-1,1),vy:R(-2.4,-.6),g:-.04,w:h*R(.05,.1),t:0,n:R(14,26)});brasa(x,y,3,h*.25);vai()},(x,y,h)=>{for(let i=0;i<2;i++)RASTRO[2](x+R(-h,h)*.2,y+R(-h,h)*.2,h*.12)},(x,y,h)=>{lascas(x,y+h*.3,1,.8);poeira(x,y+h*.4,1,h*.25)}],
 GOLPEE=[(x,y,h,f)=>{gota(x,y,44*f,30);poca(x,y+h*.4,h*.7,60);if(FX.fx_ia)anima(28,(p,k)=>pfx('fx_ia',x,y,h*.95*f*(1.3-k*.7),{a:Math.min(1,k*2)}))},(x,y,h,f)=>{brasa(x,y,44*f,34);for(let i=0;i<16;i++)P.push({k:'f',x:x+R(-h,h)*.3,y:y+R(.2,.5)*h,vx:R(-1.6,1.6),vy:R(-4,-1),g:-.05,w:h*R(.06,.13),t:0,n:R(20,36)});vai();},(x,y,h,f)=>{if(FX.fx_tornado){const F=FX.fx_tornado,H=h*1.15*f,w=H*F.width/F.height;anima(36,(p,k)=>pfx('fx_tornado',x+3*Math.sin(p.t*.6),y+h*.45,w*(1+.08*Math.sin(p.t*.6)),{h:H,ay:.97,an:.05*Math.sin(p.t*.4),a:Math.min(1,k*3,(1-k)*8)}))}parte(2,x,y,10*f,40)},(x,y,h,f)=>{const b=Math.min(y+h*.45,fimDaArena()-6);racha(x,b,h*.8,80);for(const[d,z]of[[-.36,.34],[.36,.36],[0,.5]])brota(x+d*h,b,h*z*f);lascas(x,b,6,1)}];
// três rasgos de garra que se abrem de cima para baixo, feitos do elemento do animal. No lobo pegam fogo
const RASGO={1:['#ff3a0a','#ff8a1e','#ffd84a','#fff6c8'],3:['#6b4316','#b9822c','#e8c06a','#fff0c4'],2:['#1f8f74','#4fd6b0','#a8f5dc','#ffffff']};
function garras(e,x,y,h,v){const C=RASGO[e],L=[-1,0,1].map(i=>({x0:x+(i*.24+.2)*h*v,y0:y-h*(.5-.05*Math.abs(i)),x1:x+(i*.24-.22)*h*v,y1:y+h*(.44-.08*Math.abs(i)),cx:x+(i*.24-.13)*h*v,cy:y-h*.12,d:(i+1)*.05,l:h*(i?.05:.062)*(e===1?1:.52)})),em=(c,k)=>{const j=1-k;return[j*j*c.x0+2*j*k*c.cx+k*k*c.x1,j*j*c.y0+2*j*k*c.cy+k*k*c.y1]};
 anima(46,(p,k)=>{const g=1-k,al=Math.min(1,k*2.4);ctx.save();soArena();ctx.lineJoin='round';for(const c of L){const f=sua(Math.max(0,Math.min(1,(g-c.d)*5.5)));if(f<=0)continue;const N=16,P0=[];for(let i=0;i<=N;i++){const u=i/N*f,[a,b]=em(c,u),[a2,b2]=em(c,Math.min(1,u+.02)),q=Math.hypot(a2-a,b2-b)||1;P0.push([a,b,-(b2-b)/q,(a2-a)/q,Math.pow(Math.sin(Math.min(1,i/N)*3.1416),.7)])}
   for(const[z,cor,a]of[[2.7,C[0],.22],[2.1,C[0],.4],[1.65,C[1],.9],[1,C[2],1],[.45,C[3],1]]){ctx.globalCompositeOperation=z>2?'lighter':'source-over';ctx.globalAlpha=al*a;ctx.fillStyle=cor;ctx.beginPath();const lado=(s,i)=>{const[a,b,nx,ny,w]=P0[i],t=e===1&&z>.9?1+.55*Math.sin(p.t*.9+i*2.1+z*3)*Math.sin(p.t*.53+i*1.3):1;return[a+nx*s*c.l*z*w*t,b+ny*s*c.l*z*w*t-(e===1&&s*ny<0?c.l*z*.5*w*Math.abs(Math.sin(p.t*.7+i*1.9)):0)]};const V=[];for(let i=0;i<=N;i++)V.push(lado(1,i));for(let i=N;i>=0;i--)V.push(lado(-1,i));ctx.moveTo(...V[0]);for(let i=1;i<V.length-1;i++)ctx.quadraticCurveTo(...V[i],(V[i][0]+V[i+1][0])/2,(V[i][1]+V[i+1][1])/2);ctx.closePath();ctx.fill()}
   if(k>.3)for(let n=0;n<(e===1?2:1);n++){const[a,b]=em(c,Math.random()*f);if(e===1){P.push({k:'f',x:a,y:b,vx:R(-.6,.6),vy:R(-3,-1.2),g:-.05,w:h*R(.04,.08),t:0,n:R(14,24)});if(Math.random()<.4)brasa(a,b,1,6)}else if(e===3){if(Math.random()<.3)lascas(a,b,1,.5)}else RASTRO[2](a,b,h*.05)}}
  ctx.restore()})}
async function boteA(e,de,q,forca,alvo){const meu=de==='eu',[x0,y0]=ponto(de),[x2,y2]=ponto(alvo||(meu?'ele':'eu')),s=Cena.escala()||1,nc=SOLTA[de]||0,f=(.85+Math.min(.45,forca*.02))*(1+.2*nc),ha=($(de)?.getBoundingClientRect().height||80)*2,ht=($(alvo||(meu?'ele':'eu'))?.getBoundingClientRect().height||80)*2,X=naTela(x0),v=meu?1:-1,D=.74*q,dx=(x2-x0)*D/s,dy=(y2-y0)*D/s,z1=meu?.78:1.28;SOLTA[de]=0;++vezCorpo;if(nc)noite(40+16*nc,.08+.05*nc);
 numero(x0,Math.max(120,y0-ha*.45),M.NOME[e],COR[e],1);toca('c'+e,X,1,1);
 await anda(300+130*nc,k=>{const z=saiR(k);Cena.desloca(de,-dx*.1*z,7*z,1-.03*z);if(Math.random()<.7)CORPOE[e](x0-dx*.1*z*s,y0,ha*.8);Cena.magia(x0,y0,COR[e],.5+k*1.6)});
 toca('garra',X);toca('v'+e,X,1,1);
 await anda(250,k=>{const z=k*k*(3-2*k),a=Math.sin(k*3.1416);Cena.desloca(de,dx*(-.1+1.1*z),7*(1-z)+dy*z-26*a,.97+(z1-.97)*z*q);CORPOE[e](x0+dx*s*(-.1+1.1*z),y0+(dy*z-26*a)*s,ha*(meu?.8-.25*z:.8));Cena.magia(x0+dx*s*z,y0+dy*s*z,COR[e],2.6)});
 const gx=x0+(x2-x0)*q,gy=y0+(y2-y0)*q;if(e)garras(e,gx,gy,ht*.95*f,v);GOLPEE[e](gx,gy,ht*.8,f);treme(forca>12?1:0);Cena.magia(0,0,COR[e],0);if(nc){CHOQ.n=nc;CHOQ.x=x2;CHOQ.t=performance.now()}
 const vo=anda(400,k=>{const z=1-ease(k);Cena.desloca(de,dx*z,dy*z-14*Math.sin(k*3.1416),1+(z1-1)*z*q)}).then(()=>Cena.desloca(de,0,0,1));if(q<1)await vo;else await T(90)}
voa=async function(e,de,q,forca,alvo){if(!Ef.ok||!usaGL()||calmo||de==='mon')return voa2(e,de,q,forca,alvo);if(E[de]?.pel&&e===E[de].esp&&e<4)return E.mon?.dr&&de==='ele'?voa2(e,de,q,forca,alvo):boteA(e,de,q,forca,alvo);""")
r("E.res[i]=[...(r.pele?","E.res[i]=[...(r.desv_eu?['g','Desviou']:r.desv_ele?['p','Ele desviou']:r.pele?")
r("`${M.NOME[el]} vence ${M.NOME[e]}: metade do dano`","`${M.NOME[el]} vence ${M.NOME[e]}: ${M.bicho(X,1)?'mas o lobo bate com tudo':'metade do dano'}`")
r("'Seu elemento perde para o dele: ferida dobrada.'","M.bicho(X,3)?'O couro do urso segurou o dano a mais.':r.desv||r.ape?'':'Seu elemento perde para o dele: ferida dobrada.'")
r("await bote(mo,q,r.leva);if(r.bl){","await bote(mo,q,r.leva);if(r.desv||r.ape){const[a,b]=ponto(q);toca('bom');onda(a,b,COR[X.esp],100);numero(a,b-46,r.desv?'desviou':'apertou',COR[X.esp],1)}if(r.bl){")
r("+${M.VEL} do elemento${r['sac_'+o]","${E[o].pel&&M.bicho(E[o],3)?'(o couro do urso segurou os '+M.VEL+' do elemento)':`+${M.VEL} do elemento`}${r['ape_'+o]?', pela metade porque a anaconda apertou':''}${r['sac_'+o]")
r(", −${(X=>X.cam&&M.af(X)===(eu?b:a)?M.VELC:M.VEL)(E[eu?'ele':'eu'])} ${eu?'para ele':'para você'}","${M.bicho(E[eu?'ele':'eu'],1)?', mas o lobo bate com tudo':`, −${(X=>X.cam&&M.af(X)===(eu?b:a)?M.VELC:M.VEL)(E[eu?'ele':'eu'])} ${eu?'para ele':'para você'}`}")
# a poção cura mais no Alquimista: a tela mostra o valor de quem joga
for a,n in(('M.CURA1',2),('M.CURA2',2),('c.cura',1)):
    r("M.cu("+a+")","M.cu("+a+",E?.eu)",n)
open(F,'w').write(t)
