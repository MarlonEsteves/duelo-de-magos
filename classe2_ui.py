# telas da classe por experiência, da escolha na história e do Primordial que quebra
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
def corte(a,b,novo):
    global t;assert t.count(a)==1,(t.count(a),a);i=t.index(a);j=t.index(b,i);t=t[:i]+novo+t[j:]
# textos das classes
corte("const CAM={feiticeiro:","gr=X=>Math.max(0,X.level-3)","""const CAM={feiticeiro:['Feiticeiro',l=>`ataque: +${M.FEIA[l]} em todo golpe`,'#ff8f5a',l=>`Joga no ataque. Todo golpe bate +${M.FEIA[l]}. Uma vez por rodada, pode gastar vida para um golpe bem mais forte.`],guardiao:['Guardião',l=>`defesa: segura ${M.GUA[l]} de cada golpe`,'#e0b25a',l=>`Joga na defesa. Todo golpe contra ele vem ${M.GUA[l]} mais fraco.`],arcanista:['Arcanista',l=>`estratégia: muda os dados de lugar, e o terceiro bate +${M.ARC3[l]}`,'#c9f2e6',l=>`Joga na estratégia. É o único que muda os dados de lugar. O terceiro dado bate +${M.ARC3[l]}, e cada carga solta bate +${M.ARC[l]}.`],druida:['Druida',l=>`resistência: cura ${M.DRUC[l]} por rodada`,'#6cc3ff',l=>`Joga na resistência. A cada três dados, recupera ${M.DRUC[l]} de vida. Uma vez por partida, escapa de um golpe fatal com 1 de vida, se não estiver quase sem vida.`]},""")
i=t.index("forca2=X=>X.cam?");j=t.index("\nconst afim=",i)
t=t[:i]+"forca2=X=>X.cam?`${CAM[X.cam][0]}, ${CAM[X.cam][1](gr(X)).replace(/^[^:]*: /,'')}`:'';"+t[j:]
corte("const afim=c=>","\n","const afim=c=>`Usa qualquer elemento, mas é melhor em ${M.NOME[M.AFEL[c]]}: se perder nele, o golpe cai ${M.VELC} em vez de ${M.VEL}. Cajado: ${ARMA[M.CAJCL[c]][0]}.`;")
r("E.eu.cam&&E.eu.cam!=='druida'?","E.eu.cam?",2)
r("o?CAM[x][1](gr(m)):`precisa ser Mago d${ART[e]} ${M.NOME[e]}`","CAM[x][1](gr(m))")
r("const o=ab.includes(x),e=M.AFEL[x];return`","const o=ab.includes(x);return`")
r("Vale até o fim, e fica mais forte a cada level. Dá para esperar e escolher depois.","Vale até o fim da partida, e fica mais forte a cada level. Dá para esperar e escolher depois.")
r("m.atk.some((v,e)=>v>4&&e!==M.AFEL[k])?`A Transmutação leva seus cristais e o seu domínio para ${M.NOME[M.AFEL[k]]}.`:afim(k)","afim(k)")
r("caminhos: no level LVCAM cada mago escolhe o seu, uma vez só","no PVP e no duelo livre, a classe é escolhida na partida, no level LVCAM")
# quem perde no elemento da própria classe perde menos
r("−${M.VEL} ${eu?'para ele':'para você'}</b>","−${(X=>X.cam&&M.AFEL[X.cam]===(eu?b:a)?M.VELC:M.VEL)(E[eu?'ele':'eu'])} ${eu?'para ele':'para você'}</b>")
# Primordial: um golpe e quebra
r("`bloqueia golpes acima de ${M.limP(E?.eu||{})}`","`bloqueia um golpe acima de ${M.limP()}`")
r("`barra mais de ${M.limP(E?.eu||{})}`","'bloqueia 1 golpe'")
r("`Ativado, golpe acima de ${M.limP(E?.eu||{})} não tira nada. Dura a rodada.`","`Ativado, bloqueia um golpe acima de ${M.limP()} e quebra.${M.priR(A)?` Depois disso, os golpes da rodada vêm ${Math.round(M.priR(A)*100)}% mais fracos.`:''}`")
r("Nenhum golpe acima de ${M.limP(E?.eu||{})} entra nesta rodada. É o melhor contra ataque carregado.","Ele bloqueia um golpe acima de ${M.limP()} e quebra. É o melhor contra ataque carregado.")
r("`golpe acima de ${M.limP(x)} não tira nada`","`bloqueia um golpe acima de ${M.limP()} e quebra${M.priR(x)?`. Os outros golpes da rodada vêm ${pc(M.priR(x))} mais fracos`:''}`")
r("Não entrou nada. Guarde esse para quando ele estiver carregado.","Não entrou nada, e o escudo quebrou. Guarde esse para quando ele estiver carregado.")
r("Primordial e Revide duram uma rodada: escolha bem a hora.","O Primordial bloqueia um golpe só, e o Revide dura uma rodada: escolha bem a hora.")
r("{l:2,p:'Quanto tempo dura o Escudo primordial ativado?',o:['Uma rodada','O duelo inteiro','Três rodadas'],x:'Só uma rodada. Escolha bem a hora.'}","{l:2,p:'Quantos golpes o Escudo primordial bloqueia?',o:['Um, e quebra','Três','Todos os da rodada'],x:'Um golpe só, e quebra. Escolha bem a hora.'}")
r("`Seu escudo primordial bloqueou ${r.peu} de dano`","`Seu Primordial bloqueou ${r.peu} e quebrou`")
r("`O escudo primordial dele bloqueou ${r.pele} de dano`","`O Primordial dele bloqueou ${r.pele} e quebrou`")
r("'Os dois escudos seguraram'","'Os dois escudos seguraram e quebraram'")
r("<b>O Primordial segurou</b>O golpe passava de ${M.limP(X)}.","<b>O Primordial bloqueou e quebrou</b>O golpe passava de ${M.limP()}.")
r("if(r.bl){if(q==='eu')bateEsc('eu','primo');const","if(r.bl){if(q==='eu')bateEsc('eu','primo');M.quebra(X);const")
r("if(r.bl){if(!k)bateEsc('eu','primo');onda","if(r.bl){if(!k)bateEsc('eu','primo');M.quebra(X);onda")
# qual dado está batendo, para o Arcanista
r("f=mo.dano+fs[i],sc=E.solta===i?M.gasta(X,e):0,r=M.golpeia(","f=mo.dano+fs[i],sc=(X.pos=i,E.solta===i?M.gasta(X,e):0),r=M.golpeia(")
r("for(;i<3;i++){const e=E.meu[i];if(PV&&rapido","for(;i<3;i++){const e=E.meu[i];X.pos=i;if(PV&&rapido")
r("for(const k of od){const X=P[k],q=QS[k],e=","for(const k of od){const X=P[k],q=QS[k];X.pos=i;const e=")
r("const danoMag=e=>{const X=E.eu,v=E.dados[E.sel],c=E.solta===E.sel?M.carga(X,e):0;","const danoMag=e=>{const X=E.eu,p0=X.pos;X.pos=E.sel;try{return danoMg1(e,X)}finally{X.pos=p0}},danoMg1=(e,X)=>{const v=E.dados[E.sel],c=E.solta===E.sel?M.carga(X,e):0;")
# cura do Druida
r("M.fimLeva(X);vidas();$('est').innerHTML='';","{const g=M.fimLeva(X);if(g)cura(mo.q,g)}vidas();$('est').innerHTML='';")
r("for(const X of P)X.salvo=X.primo=X.refl=false;vidas();if(mo.vida<=0)break}","P.forEach((X,k)=>{X.salvo=X.primo=X.refl=false;const g=mo.vida>0?M.rega(X):0;if(g)cura(QS[k],g)});vidas();if(mo.vida<=0)break}")
r("for(const q of['eu','ele'])if(f[q].vive)await segunda(q)}","for(const q of['eu','ele'])if(f[q].cu)cura(q,f[q].cu);if(f.eu.cu||f.ele.cu){vidas();await T(420)}for(const q of['eu','ele'])if(f[q].vive)await segunda(q)}")
# aula 4
r("Digamos que você já é <b class=\"e0\">Mago da Água</b>, mas quer ser Feiticeiro, que é do <b class=\"e1\">Fogo</b>. Para isso existe a <b>Transmutação</b>.","Digamos que você já é <b class=\"e0\">Mago da Água</b>, mas quer lutar com <b class=\"e1\">Fogo</b>. Para isso existe a <b>Transmutação</b>.")
r("`Mago de um elemento, com level ${M.LVCAM}, pode seguir a classe dele. Cada classe tem um poder que cresce até o fim.`","`A classe vem com a experiência. No PVP e no duelo livre, você escolhe uma no level ${M.LVCAM} de cada partida. Na história, no Level ${M.LVCJ}, e ela fica com você.`")
r("await faz('Toque em <b class=\"e1\">Feiticeiro</b>.'","await fala('Qualquer classe usa os quatro elementos, mas é melhor no dela.');await faz('Toque em <b class=\"e1\">Feiticeiro</b>.'")
r(" {l:3,p:'Quem bate mais forte?'"," {l:3,p:'O que você precisa para ter uma classe?',o:['Experiência','Cristais de um elemento','Ouro'],x:'Experiência. Ao chegar no level certo, você escolhe a classe.'},\n {l:3,p:'Quem bate mais forte?'")
# mestre com classe avisa no mapa
r(":`${JEITO[lugarF(f)][0]} Vença e ganhe a insígnia do reino.`",":`${JEITO[lugarF(f)][0]}${M.CAMR[pJ(f)]?` Classe: ${CAM[M.CAMR[pJ(f)]][0]}.`:''} Vença e ganhe a insígnia do reino.`")
# escolha da classe na história
r("let selJ=null;","""let selJ=null,selC=null,adiouC=false;
// a classe da história: escolhida no Level LVCJ, fica até a próxima troca
function classeJ(){sai();musica(true);const j=pegaJ(),tr=!!j.cam,l=Math.max(0,M.grau(j.nj)-3),k=selC;
 app.innerHTML=`<div class="mapa bolsaj clj"><div class="rolo"><div class="corpoj"><h2>${tr?'Trocar de classe':'Escolha sua classe'}</h2><p class="pcl">${tr?'Você tem uma troca. Depois dela, só vencendo outro mestre.':`Você chegou ao Level ${j.nj}. A classe fica com você na história.`}</p><div class="magias caj cam">${M.CAMINHOS.map(x=>`<button class="mag${pint(x)[0]}" style="color:${CAM[x][2]}${ARTI.has(x)?`;--a:url(arte/i_${x}.webp)`:''}" data-cj="${x}" ${j.cam===x?'disabled':''} aria-pressed="${k===x}"><span>${CAM[x][0]}<small>${j.cam===x?'sua classe hoje':CAM[x][1](l)}</small></span></button>`).join('')}</div></div></div><div class="topo"><button data-a="${tr?'bolsa':'mapa'}" data-adia="1" aria-label="Voltar">${SETA}</button></div><div class="ficha"><div><b>${k?CAM[k][0]:'Toque em uma classe para ver'}</b><p>${k?`${CAM[k][3](l)} ${afim(k)}`:'Cada uma joga de um jeito, e todas ficam mais fortes com o level.'}</p></div><div class="dj"><button class="go leve2" data-a="${tr?'bolsa':'mapa'}" data-adia="1">${tr?'Ficar como está':'Decidir depois'}</button><button class="go" data-cjok="1" ${k?'':'disabled'}>${k?`Ser ${CAM[k][0]}`:'Escolher'}</button></div></div></div>`}
const cartaoC=j=>{const l=Math.max(0,M.grau(j.nj)-3),c=j.cam;return`<h3>Classe</h3><div class="clb"${c?` style="--c:${CAM[c][2]}"`:''}>${c?`<i style="background-image:url(arte/i_${c}.webp)"></i>`:''}<span><b>${c?CAM[c][0]:'Aprendiz'}</b><small>${c?`${cap(CAM[c][1](l).replace(/^[^:]*: /,''))}. ${j.tc?'Você pode trocar uma vez.':'Vencer um mestre novo dá uma troca.'}`:M.podeCamJ(j)?'Você já pode escolher sua classe.':`No Level ${M.LVCJ} você escolhe sua classe.`}</small></span>${M.podeCamJ(j)||c&&j.tc?`<button class="go" data-cja="1">${c?'Trocar':'Escolher'}</button>`:''}</div>`};""")
r("<h3>Cajados</h3><div class=\"gj\">${cj}</div>","${cartaoC(j)}<h3>Cajados</h3><div class=\"gj\">${cj}</div>")
r("function mapa(sel){sai();","function mapa(sel){if(H.j&&!adiouC&&M.podeCamJ(H.j)){selC=null;return classeJ()}sai();")
r("if(b.dataset.j){selJ=selJ===b.dataset.j?null","if(b.dataset.adia)adiouC=true;if(b.dataset.cja){selC=null;toca('toque');classeJ();return}if(b.dataset.cj){selC=selC===b.dataset.cj?null:b.dataset.cj;toca('toque');const y=app.querySelector('.rolo').scrollTop;classeJ();app.querySelector('.rolo').scrollTop=y;return}if(b.dataset.cjok){if(selC&&M.viraJ(H.j,selC)){H.j.t=Date.now();guardaH();toca('ganhou');selJ=null;bolsaJ()}return}if(b.dataset.j){selJ=selJ===b.dataset.j?null")
r("if(crd)E.eu.jo.cr[crd]+=M.CRD;","if(crd)E.eu.jo.cr[crd]+=M.CRD;const jc=E.eu.jo,tcn=g&&f.t==='mestre'&&jc?.cam&&!jc.tc&&(novo||i===FASES.length-1);if(tcn)jc.tc=1;adiouC=false;")
r("${med&&novo&&f.k<2?novaR():''}","${med&&novo&&f.k<2?novaR():''}${tcn?'<p>Você pode trocar de classe uma vez, na bolsa.</p>':jc&&M.podeCamJ(jc)?`<p>Você chegou ao Level ${jc.nj}. Agora pode escolher sua classe.</p>`:''}")
r("</style>",".pcl{text-align:center;margin:0 0 10px}.clj .cam{display:grid;grid-template-columns:1fr 1fr}.clj .cam .mag{height:clamp(132px,22vh,230px)}.clb{display:flex;align-items:center;gap:11px;padding:8px 10px;border-radius:12px;border:2px solid color-mix(in srgb,var(--c,#7dffa8) 45%,transparent);background:#06222ad9}.clb i{flex:0 0 58px;height:58px;border-radius:9px;background:50% 15%/cover}.clb span{flex:1;min-width:0;display:grid;gap:2px}.clb b{font:700 22px/1 Teko,sans-serif;color:var(--c,#7dffa8)}.clb small{font-size:14px;line-height:1.25}.clb .go{flex:0 0 auto;width:auto;padding-inline:14px}</style>",t.count("</style>"))
r("No ${GR(h)}, ${f(k,h)}.`","No ${GR(h)}, ${k==='primo'?`${Math.round(M.PRIMR[h-1]*100)}%`:f(k,h)}.`")
r("VERP=6","VERP=7")
open(F,'w').write(t)
