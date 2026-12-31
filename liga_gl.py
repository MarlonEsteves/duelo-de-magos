S='/tmp/claude-0/s/806285010649/scratchpad/';t=open(S+'v14_nomes.html').read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)
s('<script src="regras.js"></script>','<script src="regras.js"></script>\n<script src="cena.js"></script>\n<script src="ef/effekseer.js"></script>\n<script src="ef/efeitos.js"></script>')
s("function arena(){const L=LUGAR[E.luta]","""/* com a placa gráfica: a cena pintada fica no canvas e o SVG vira só um esqueleto invisível, que diz onde está cada um. orb = cristal na pintura (fração da largura e da altura a partir do chão), lar = largura/altura */
const FIG=/*FIG*/{}/*FIG*/;
const CORB=['#5cc4ff','#ff7a2a','#c9fff0','#ffc561'];
function quem(q){const mo=E.mon,m=E[q],outro=mo&&mo.q!==q;if(outro){const i=mo.nivel-1,nb='m'+mo.el+i,f=FIG[nb];return{img:nb,f,lado:q==='ele'?1:-1,manto:-1,esc:[.85,1,1.15][i],id:'mon',cor:COR[mo.el],brilho:0}}
 const nm=q==='eu'?raca+'_c':'mago'+(E.luta+1),ap=q==='ele'&&aposta(),e=ap?ap.e:forte(m);const f=FIG[nm],kj='caj'+(m.arma||0),k=FIG[kj];return{img:nm,f,caj:f&&k?{img:kj,f:k,pega:.5,mao:[(f.mao[0]-.5)*f.lar,f.mao[1],f.ang??-.06,q==='eu'?.62:.66]}:null,lado:1,manto:mantoDe(m),esc:1,id:q,cor:m.arma?ARMA[m.arma][2]:e<0?'#e8f4ff':CORB[e],brilho:m.arma?.75+m.nl*.25:e<0?.4:.7}}
function esqueleto(){const L={};for(const q of['eu','ele'])L[q]=quem(q);return L}
const usaGL=()=>window.Cena&&Cena.ok&&['eu','ele'].every(q=>quem(q).f);
// quem joga: só muda a aparência. _c = de costas na luta, _f = de frente na escolha
const RACAS=[['mago','Mago'],['maga','Maga']].filter(r=>FIG[r[0]+'_c']);
let raca='mago';try{const r=localStorage.getItem('duelo-raca');if(RACAS.some(x=>x[0]===r))raca=r}catch(e){}
function escolheMago(){if(RACAS.length<2||!window.WebGL2RenderingContext)return comoFunciona();app.innerHTML=`<div class="fim g quemsou"><h2>Quem é você?</h2><div class="racas" role="radiogroup" aria-label="Quem é você?">${RACAS.map(([k,n])=>`<button role="radio" aria-checked="${k===raca}" data-r="${k}"><img src="arte/${k}_f.webp" alt=""><b>${n}</b></button>`).join('')}</div><p>Muda só a aparência. Todos jogam igual.</p><button class="go" data-a="regras">Continuar</button></div>`}
// câmera atrás do seu mago: ele de costas, perto e grande, embaixo à esquerda; o outro de frente, ao longe, à direita. Tudo em pixels da arena e depois convertido para a cena
function arruma(st,w,h){const s=Math.max(w/400,h/400),X=p=>200+(p-w/2)/s,Y=p=>260-(h-p)/s,barras=app.querySelector('.vida'),topo=barras?76:10,chaoE=Math.max(h*.74,Math.min(h*.93,topo+120)),hE=Math.min((chaoE-topo-8)/1.12,w*.46),chaoP=h*(h<240?1.3:1.14),hP=Math.min((chaoP-topo-4)/1.03,w*.8,hE*2.1);
 st.fundo=[X(w/2),Y(chaoE-hE*.42),Math.max(w*1.06,(chaoE-hE*.42)*2.04,(h-chaoE+hE*.42)*2.04)/s];
 for(const q of['eu','ele']){const x=st[q],longe=q==='ele',H=(longe?hE:hP)*x.esc,l=H*x.f.lar;x.h=H/s;x.y=Y(longe?chaoE:chaoP);x.x=X(longe?w*.72:Math.max(w*.27,l*.4));x.orbe=null;
  if(x.caj){const[hx,hy,ang,tam]=x.caj.mao,k=x.caj.f,dx=(k.orb[0]-.5)*k.lar*tam,dy=(k.orb[1]-x.caj.pega)*tam,c=Math.cos(ang),z=Math.sin(ang);x.orbe=[x.x+(hx+c*dx-z*dy)*x.h*x.lado,x.y-(hy+z*dx+c*dy)*x.h]}
  const c=$(x.id),o=$('orbe-'+x.id);if(c)for(const[k,v]of[['x',x.x-24],['y',x.y-x.h*.75],['width',48],['height',x.h*.5]])c.setAttribute(k,v);if(o){const p=x.orbe||[x.x,x.y-x.h*.6];o.setAttribute('cx',p[0]);o.setAttribute('cy',p[1])}}}
function cenaGL(){const a=app.querySelector('.arena');if(!a)return;if(!usaGL()){a.querySelector('.gl')?.remove();return}const st=esqueleto();const e={luta:E.luta,...st,mede:(w,h)=>{arruma(st,w,h);e.fundo=st.fundo}};e.mede(a.clientWidth,a.clientHeight);Cena.poe(a,e)}
const imagens=l=>[`fundo${l}.webp`,...[raca+'_c','mago'+(l+1)].flatMap(n=>[n+'.webp',n+'m.webp']),...[0,...M.CAJADOS].filter(c=>FIG['caj'+c]).map(c=>`caj${c}.webp`)];
// os monstros da rodada chegam quando o elemento é escolhido
const traz=el=>{if(window.Cena&&Cena.ok)for(const i of[0,1,2])if(FIG['m'+el+i])for(const s of['.webp','m.webp'])Cena.carrega('m'+el+i+s).catch(()=>{})};
function prepara(l,n=99){if(window.Cena&&FIG['mago'+(l+1)])Cena.prepara(imagens(l).slice(0,n)).then(k=>{if(k&&E.luta===l&&app.querySelector('.arena>svg')){pinta();Ef.liga()}})}
document.addEventListener('cena',()=>{app.querySelector('.gl')?.remove();if(app.querySelector('.arena>svg'))pinta()});
function arena(){if(usaGL())return `<svg class="osso" viewBox="0 -140 400 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">${Object.values(esqueleto()).map(x=>`<rect id="${x.id}" class="lut" fill="none"/><circle id="orbe-${x.id}" r="9" fill="none"/>`).join('')}</svg>`;const L=LUGAR[E.luta]""")
s("const pinta=()=>{app.querySelector('.arena>svg').outerHTML=arena()}","const pinta=()=>{app.querySelector('.arena>svg').outerHTML=arena();cenaGL()}")
s("ob.setAttribute('fill',COR[e]);ob.setAttribute('r',22);setTimeout(()=>{ob.setAttribute('fill',of);ob.setAttribute('r',or)},1000)","if(!usaGL()){ob.setAttribute('fill',COR[e]);ob.setAttribute('r',22);setTimeout(()=>{ob.setAttribute('fill',of);ob.setAttribute('r',or)},1000)}else Cena.conjura(de)")
s("if($(de)&&de!=='mon')circulo(de,COR[e]);","if($(de)&&de!=='mon'&&!usaGL())circulo(de,COR[e]);window.Cena?.magia(x1,y1,COR[e],.5);")
s("cab.vx=cab.vy=0;","cab.vx=cab.vy=0;window.Cena?.magia(cab.x,cab.y,COR[e],1.5+s*.05);")
s("ok()};f()});cab.n=cab.t}","ok()};f()});cab.n=cab.t;window.Cena?.magia(0,0,COR[e],0)}")
s("toca('b'+e);impacto(e,x,y,d);","toca('b'+e);impacto(e,x,y,d);window.Cena?.golpe($('mon')&&!$(quem)?'':quem==='mon'?(E.mon.q==='eu'?'ele':'eu'):quem,x,y,COR[e],d);")
s("function lutar(l){E={luta:l,","function lutar(l){prepara(l);E={luta:l,")
s("window.claude?.hot?.snapshot","prepara(2);\nwindow.claude?.hot?.snapshot")
s("app.innerHTML=`<div class=\"jogo\" style","window.addEventListener('resize',()=>cenaGL());\napp.innerHTML=`<div class=\"jogo\" style")
# fogo menos estourado
s("Math.min(.55,k*.8))},\n d(p,k)","Math.min(.34,k*.55))},\n d(p,k)");s("const i=k>.72?'#ffe9a8':k>.42?'#ff9a2e':'#d8321a'","const i=k>.82?'#ffc861':k>.45?'#ff7a1f':'#c4260f'")
s("</style>",".arena>.gl{position:absolute;inset:0;width:100%;height:100%}.osso{pointer-events:none}.caj .mag span{font-size:21px;white-space:nowrap}.caj .mag{grid-template-columns:22px 1fr!important;padding-inline:9px 5px}.caj .mag svg{width:20px;height:20px}.carta .p{flex:none;line-height:1.25;padding-block:4px 0}\n</style>")
s("else if(a==='zero')comoFunciona();","else if(a==='zero')escolheMago();else if(a==='regras')comoFunciona();")
s("const a=b.dataset.a;\n","const a=b.dataset.a;if(b.dataset.r){raca=b.dataset.r;try{localStorage.setItem('duelo-raca',raca)}catch(e){}toca('toque');for(const x of app.querySelectorAll('[data-r]'))x.setAttribute('aria-checked',x===b);return}\n")
s("</style>",".racas{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;width:min(100%,420px)}.racas button{font:700 24px/1 Teko,sans-serif;color:var(--osso);background:radial-gradient(ellipse at 50% 35%,#2c7f79,#0b2c33 75%);border:3px solid #ffffff22;border-radius:14px;padding:8px 6px 6px;cursor:pointer;display:grid;justify-items:center;gap:6px;touch-action:manipulation}.racas img{height:min(44vh,230px);max-width:100%;object-fit:contain}.racas [aria-checked=true]{border-color:#ffd663;color:#ffd663}\n@media (orientation:landscape) and (max-height:540px){.racas{width:min(100%,420px)}.racas img{height:38vh}.quemsou{gap:5px!important;padding:8px!important}}\n</style>")
import json,os,glob
s("const tresB=el=>M.BICHOS.map(b=>`<svg","const tresB=el=>M.BICHOS.map((b,i)=>FIG['m'+el+i]?`<img class=\"mb\" src=\"arte/m${el}${i}.webp\" alt=\"\">`:`<svg")
s('</style>','.mb{display:block;height:96px;max-width:100%;object-fit:contain;filter:drop-shadow(0 5px 5px #0008)}.vem{align-items:end}@media (orientation:landscape) and (max-height:540px){.niv .mb{height:62px}}</style>')
# rival difícil: cabeça própria e compra pensando no monstro que você mandou
s("E.prox=[X,el];","E.prox=[X,el];E.ele.mon=el;")
s("E.mon=null;E.prox=","E.ele.mon=null;E.mon=null;E.prox=")
s("dados:[],meu:[],dele:[],hist:[],bon:0,mon:null};monta()","dados:[],meu:[],dele:[],hist:[],bon:0,mon:null};E.ele.ia=l===2?M.IAD:null;monta()")
AR=sorted(os.path.basename(x)[2:-5] for x in glob.glob('/home/user/duelo/arte/i_*.webp'))
s("const item=c=>","const ARTI=new Set("+json.dumps(AR)+"),nomeArte=c=>c.mina?'mina':c.cura?(c.cura===M.CURA1?'p1':'p2'):c.escudo?'escudo':c.primo?'primo':c.refl?'refl':c.olho?'olho':c.trans?'trans':c.pesc?'selo':'peca',pint=n=>ARTI.has(n)?[' pint',`style=\"--a:url(arte/i_${n}.webp);--c:${n[0]==='e'&&n.length===2?COR[n[1]]:'#fff'}\"`]:['',''];\nconst item=c=>")
s('<button class="m ${it[0]}" data-p="${i}0"','<button class="m ${it[0]}${pint(nomeArte(c))[0]}" ${pint(nomeArte(c))[1]} data-p="${i}0"')
s('${cabe(i)?\'\':\'disabled\'}>${it[1]}<span','${cabe(i)?\'\':\'disabled\'}>${c.mina||!pint(nomeArte(c))[0]?it[1]:\'\'}<span')
s('<button class="m d b${e} ${sel','<button class="m d b${e}${pint(\'e\'+e)[0]} ${sel')
s('data-p="${i}${o}" aria-pressed','${pint(\'e\'+e)[1]} data-p="${i}${o}" aria-pressed')
s('<div class="loja"><button data-p="l"','<div class="loja"><button class="${pint(\'peca\')[0]?\'lp\':\'\'}" ${pint(\'peca\')[1]} data-p="l"')
s('<span class="nm">${it[2]}</span>','<span class="nm ${/\\S{11}/.test(it[2])?\'lg\':\'\'}">${it[2]}</span>')  # nm lg
s('</style>','.carta button.m{min-height:0;overflow:hidden}.carta .nm.lg{font-size:21px;letter-spacing:-.2px}@media(max-height:660px){.mercado .carta button.m:not(.d) svg{width:26px;height:26px}.mercado .carta button.m small{line-height:1.12}}</style>')
s('`<button class="mag" style="color:${CAM[x][2]}" data-p="${x}"','`<button class="mag${pint(x)[0]}" style="color:${CAM[x][2]}${ARTI.has(x)?`;--a:url(arte/i_${x}.webp)`:\'\'}" data-p="${x}"')
s('return `<button class="${n?it[0]:\'vz\'}" ${at(c)}','const pa=pint(nomeArte(o));return `<button class="${n?it[0]:\'vz\'}${pa[0]}" ${pa[1]} ${at(c)}')
exec(open(S+'tela_premio.py').read())
s("img:nb,f,lado:q==='ele'?1:-1,manto:-1,","img:nb,f,lado:q==='ele'?1:-1,manto:-2-(/* VIVO */{m20:1,m21:1,m12:1,m22:1,m02:2}[nb]||0)-(mo.el===1?3:0),")
# cai o monstro na cena pintada; golpe nele também sacode e clareia
s("toca('b'+e);g.style.filter='brightness(4) saturate(0)';","toca('b'+e);if(usaGL())Cena.golpe(q==='eu'?'ele':'eu',x,y,COR[e],Math.min(16,r.dano));g.style.filter='brightness(4) saturate(0)';")
s("parte(e,x,y,9,34);onda(x,y,COR[e],90);numero(x,y-24,'−'+r.dano,COR[e]);treme(r.dano>14)","impacto(e,x,y,Math.min(16,r.dano));numero(x,y-24,'−'+r.dano,COR[e]);treme(r.dano>14)")
s("if(mo.vida<=0){parte(el,x,y,13,70);","if(mo.vida<=0){if(usaGL()){const z=q==='eu'?'ele':'eu';vezCorpo++;anda(480,k=>Cena.desloca(z,(q==='eu'?1:-1)*30*k,0,Math.max(.02,1-k*k)))}parte(el,x,y,13,70);")
s("f:Math.min(.42,.12+d*.02),n:14","f:.07,n:10")
s("cab.y=y1+(y2-y1)*z-Math.sin(z*3.14)*52;","cab.y=y1+(y2-y1)*z-Math.sin(z*3.14)*(FX.fx_bola?16:52);")
s('/* desenho */',open(S+'ataque.js').read()+open(S+'pintado.js').read()+open(S+'som.js').read()+open(S+'magia.js').read()+'\n/* desenho */')
s("await ATAQUE['m'+el+(mo.nivel-1)](a)","await(Ef.ok?MAGO['m'+el+(mo.nivel-1)]:ataque('m'+el+(mo.nivel-1)))(a)")
s('function lutar(l){prepara(l);','function lutar(l){prepara(l);carregaFX();')
s("g.style.transform='scale(1.2)';await T(120);g.style.transform='';await voa(el,'mon',1,r.leva/2,q);","await bote(mo,q,r.leva);")
s("({dado(){","({grito(){osc('sawtooth',700,1500,.28,.09);osc('sine',1400,900,.5,.12)},rugido(){ru(.6,.6,380);osc('sawtooth',95,42,.6,.3)},raio(){ru(.3,.7,3200,'highpass');osc('square',900,60,.22,.12)},pena(){ru(.12,.3,5000,'highpass')},passo(){ru(.16,.8,200);osc('sine',80,36,.16,.45)},dado(){")
s("if(novo&&!calmo){toca('v2')","if(novo&&!calmo){toca('carta')")
s('</style>',open(S+'cartas.css').read()+'</style>')
s('</style>',open(S+'deitado.css').read()+'</style>')
f=S+'fig.json';t=t.replace("/*FIG*/{}/*FIG*/","/*FIG*/"+(open(f).read() if os.path.exists(f) else '{}')+"/*FIG*/")
# dano pronto no botão: contra monstro é o valor exato (dobro ou metade já contados); no duelo, dado + cajado + carga
s("<small>vence ${M.NOME[(e+1)%4]}</small></span><b>${es&&E.sel>=0?((x,k)=>x+(k?Math.round(x*(M.CRIT-1)):0))(E.dados[E.sel]+E.bon+(E.mon?0:M.extra(E.eu))+M.dado(E.eu)+M.forca(E.eu,e),E.eu.arma==='critico'&&E.dados[E.sel]===6)+(E.solta===E.sel?M.carga(E.eu,e):0):''}</b>","${dicaMag(e)}</span><b>${es&&E.sel>=0?danoMag(e):''}</b>")
s("function extras(es){","""const danoMag=e=>{const X=E.eu,v=E.dados[E.sel],c=E.solta===E.sel?M.carga(X,e):0;if(E.mon)return M.caca(v,e,E.mon.el,X,1,c).dano;return M.bate(v+E.bon,c,e,X,{def:[0,0,0,0],cam:null})};
const dicaMag=e=>{const f=M.forca(E.eu,e),m=E.mon?.el,k=f?` <u>+${f}</u>`:'';return E.mon?(m===(e+1)%4?`<small class="bem">dobro${k}</small>`:e===(m+1)%4?`<small class="mal">metade${k}</small>`:`<small>normal${k}</small>`):`<small>vence ${M.NOME[(e+1)%4]}${k}</small>`};
function extras(es){""")
s('</style>','.mag small u{text-decoration:none;margin-left:3px}.mag small.bem,.mag small.mal{display:block!important;width:max-content;background:#06323a;color:#a8ffb8;border-radius:6px;padding:1px 6px}.mag small.mal{color:#ffc0b2}@media (orientation:landscape) and (max-height:540px){.magias:not(.caj):not(.cam):not(.mons) .mag small{display:block!important;font-size:12.5px;line-height:1.15;white-space:nowrap;margin:0 -2px}.magias:not(.caj):not(.cam):not(.mons) .mag small.bem,.magias:not(.caj):not(.cam):not(.mons) .mag small.mal{margin:0 auto}.magias:not(.caj):not(.cam):not(.mons) .mag:not(:disabled) small:not(.bem):not(.mal) u{display:none}}</style>')
# partículas: mesmo ritmo em tela de 60 ou 120 Hz e metade delas em aparelho fraco
s("function laco(){ctx.clearRect(0,0,LW,LH);if(!P.length){vivo=false;return}for(const p of P){","let laT=0,laR=0;function laco(agora){const dt=laT&&agora-laT<200?agora-laT:16.7;laT=agora;laR+=dt/16.7;const vz=Math.min(4,Math.round(laR));if(vz<1){requestAnimationFrame(laco);return}laR=Math.max(-.5,Math.min(.5,laR-vz));ctx.clearRect(0,0,LW,LH);if(!P.length){vivo=false;laT=0;return}for(let z=0;z<vz;z++)for(const p of P){")
s("const poe=o=>{P.push({t:0,...o});vai()}","const LEVES={s:1,d:1,h:1,v:1,r:1,g:1};const poe=o=>{if(LEVES[o.k]&&window.Cena?.res<.7&&Math.random()<.5)return;P.push({t:0,...o});vai()}")
s("h(p,k){luz('#241a1c'","h(p,k){luz(p.c||'#241a1c'")
s('</style>','@media (orientation:landscape) and (max-height:360px){.magias:not(.caj):not(.cam):not(.mons) .mag small:not(.bem):not(.mal){display:none!important}.magias:not(.caj):not(.cam):not(.mons) .mag{min-height:52px}}.cred{font:500 12px/1.35 Barlow,sans-serif;color:#9fc0c4;margin:10px auto 0;max-width:34em;text-align:center}</style>')
s("function comoFunciona(){app.innerHTML=`<div class=\"fim g\">","function comoFunciona(){app.innerHTML=`<div class=\"fim g\">")
s("app.innerHTML=`<div class=\"jogo\" style=\"grid-template-rows:minmax(0,1fr) auto\"><div class=\"arena\">${arena()}</div>","app.innerHTML=`<div class=\"jogo\" style=\"grid-template-rows:minmax(0,1fr) auto\"><div class=\"arena\">${arena()}</div>")
s("<button class=\"go\" data-a=\"zero\">Jogar</button></div></div>`;","<button class=\"go\" data-a=\"zero\">Jogar</button><p class=\"cred\">Efeitos: Effekseer, Pierre, NextSoft e AndrewFM. Sons: Freesound (CC0).</p></div></div>`;")
BUSCA=1;s('Jogo de duelo de magos em português, para uma pessoa contra o computador, no celular. A cada rodada os magos ganham ouro, compram ou passam a mesma carta de cristais, põem os cristais no ataque ou no manto, que absorve um elemento, e põem água, fogo, ar ou terra em três dados que valem para os dois. Magias com fogo, ondas, vento e pedras, noite verde azulada, dados 3D.','Jogo de duelo de magos em português, para uma pessoa contra o computador, no celular em pé ou deitado. A cada rodada os dois magos veem as mesmas cartas, compram cristais, itens e cajados, põem cristais no ataque ou no manto e lutam com água, fogo, ar e terra usando os mesmos dados. Tem doze monstros, cada um com seu ataque, efeitos de magia, som e três arenas pintadas.')
s("function esqueleto(){","""/*RIG*/
// juntas de cada pintura: [raiz x,y, ponta x,y, alcance, giro, ritmo, atraso, tipo] (x da esquerda, y desde o pé, 0 a 1). tipo 1 = cabeça que ataca, 2 = asa ou arma
const RIG={
m00:[[.545,.39,.43,.8,.34,.045,1.1,0],[.44,.73,.35,.88,.13,.06,1.3,.8,1],[.52,.9,.81,.73,.16,.1,1.7,1.4],[.37,.63,.1,.52,.08,.07,1.2,2.2],[.62,.65,.49,.48,.08,.05,1.2,.6],[.16,.265,.4,.35,.07,.12,1.5,1]],
m01:[[.35,.575,.075,.67,.1,.08,1.2,0,1],[.405,.62,.19,.84,.1,.075,1.05,1.3,1],[.46,.6,.35,.915,.1,.07,1.3,2.6,1],[.53,.575,.65,.915,.1,-.07,1.15,3.7],[.605,.5,.925,.77,.1,-.08,1.25,4.9],[.605,.48,.925,.62,.09,-.07,1.1,.7],[.47,.525,.31,.4,.13,.045,.95,2,1],[.74,.29,.83,.42,.1,.1,1.4,1]],
m02:[[.51,.42,.53,.76,.22,.045,1.1,0],[.35,.45,.06,.35,.18,.07,1,1],[.67,.45,.8,.95,.17,-.09,.9,2.1],[.7,.35,.93,.35,.13,-.07,1.2,3.4],[.33,.55,.14,.75,.12,.09,1.1,4.2]],
m10:[[.37,.74,.05,.66,.21,.055,1.15,0,1],[.755,.315,.88,.81,.28,-.085,1.05,1],[.31,.54,.22,.24,.09,.07,1.2,2],[.49,.565,.48,.24,.11,-.05,1.2,.5]],
m11:[[.335,.67,.16,.735,.27,.05,1.1,0,1],[.745,.265,.895,.8,.17,-.11,1.3,1.2]],
m12:[[.435,.48,.36,.625,.16,.07,1.2,.5,1],[.33,.65,.05,.89,.28,-.1,1.55,0,2],[.55,.505,.925,.89,.3,.1,1.55,.25,2],[.37,.28,.2,.385,.1,.1,1.3,1.5],[.56,.29,.84,.29,.12,-.12,1.35,2.4]],
m20:[[.425,.69,.39,.89,.17,.055,1.2,.5,1],[.31,.69,.07,.79,.34,-.09,1.5,0,2],[.575,.67,.925,.77,.4,.09,1.5,.25,2],[.35,.59,.2,.42,.1,.06,1.2,2],[.64,.59,.72,.4,.1,-.06,1.2,1]],
m21:[[.415,.59,.255,.64,.18,.055,1.15,.5,1],[.31,.71,.075,.92,.16,-.09,1.5,0,2],[.54,.64,.905,.895,.3,.09,1.5,.25,2],[.65,.4,.88,.36,.17,-.12,1.4,1.7]],
m22:[[.435,.71,.35,.76,.15,.06,1.1,.5,1],[.287,.76,.075,.66,.28,-.08,1.2,0,2],[.6,.81,.925,.71,.3,.08,1.2,.25,2],[.35,.66,.277,.4,.1,.055,1.1,2],[.67,.66,.71,.43,.12,-.055,1.1,1],[.65,.07,.82,.25,.1,-.09,1.3,2.6]],
m30:[[.37,.65,.115,.735,.28,.05,1.05,0,1],[.7,.27,.93,.48,.16,-.12,1.25,1.4],[.22,.54,.1,.35,.1,.07,1.1,2.2],[.63,.585,.78,.39,.13,-.055,1.1,.7]],
m31:[[.61,.71,.52,.73,.15,.05,1.05,.8,1],[.46,.67,.16,.86,.28,-.045,1,0,2],[.84,.71,.9,.45,.12,-.05,1.05,1.6]],
m32:[[.415,.64,.31,.68,.24,.045,.95,.6,1],[.18,.59,.095,.28,.13,.055,.9,0,2],[.777,.68,.86,.33,.19,-.05,.9,1,2]]};
const PESO={m02:.6,m01:.7,m32:.8,m00:.7},LENTO={m32:.8,m02:.85,m31:.9};
const BOCA=/*BOCA*/{}/*BOCA*/;
function esqueleto(){""")
s("return{img:nb,f,","return{img:nb,rig:RIG[nb],peso:PESO[nb],lento:LENTO[nb],boca:BOCA[nb],f,")
import json as _j,os as _o
if _o.path.exists(S+'arte/bocas.json'):s("/*BOCA*/{}/*BOCA*/",_j.dumps(_j.load(open(S+'arte/bocas.json'))))
s("async function revela(){","""/*CONF*/
// placa que mostra, a cada dado, o que cada um lançou e quem leva vantagem
function confronto(a,b){const L=(e,t)=>`<span class="cf ${e<4?'e'+e:'px'}"><small>${t}</small><b>${e<4?IC[e]+M.NOME[e]:'Carregou'}</b></span>`,eu=a<4&&b===(a+1)%4,ele=b<4&&a===(b+1)%4;app.querySelector('.conf')?.remove();const d=document.createElement('div');d.className='conf'+(eu?' g':ele?' p':'');d.innerHTML=L(a,'Você')+`<i>${eu?'vence':ele?'perde para':'contra'}</i>`+L(b,'Ele');app.querySelector('.arena').append(d)}
async function revela(){""")
s("colunas();vidas();toca('toque');await T(480);const ca=","colunas();vidas();toca('toque');confronto(a,b);await T(950);const ca=")
s("if(!E.eu.vida||!E.ele.vida)break}{const vs=","if(!E.eu.vida||!E.ele.vida)break}app.querySelector('.conf')?.remove();{const vs=")
s("${eu?'Ele perde':'Você perde'} ${d}. ${df&&","Ele perde ${r.ele}, você perde ${r.eu}. ${df&&")
s("await Promise.all([voa(e,q,1,d),voa(eu?b:a,o,.4,2)]);await fere(o,d,e);await T(430);","await Promise.all([voa(e,q,1,d),voa(eu?b:a,o,.45,r[q])]);await Promise.all([fere(o,d,e),r[q]?fere(q,r[q],eu?b:a):0]);await T(430);")
s("'O número é o seu dano, se vencer a magia dele. Se nenhuma vencer, os dois levam metade.'","'O número é o seu dano se vencer. Se ninguém vencer, metade. Se perder, um quarto.'")
s("<p>Quem vence causa o dano todo. Se ninguém vencer, os dois levam metade.</p>","<p>Quem vence causa o dano todo. Se ninguém vencer, os dois causam metade. Quem perde causa um quarto.</p>")
s("</style>",""".conf{position:absolute;left:50%;bottom:10px;transform:translateX(-50%);display:flex;align-items:center;gap:8px;z-index:6;pointer-events:none;white-space:nowrap;animation:cf .22s ease-out}.cf{background:currentColor;border-radius:12px;padding:5px 12px 3px;min-width:104px;text-align:center;box-shadow:0 0 0 3px #06181ecc}.cf>*{color:#06181e;display:block}.cf.px{background:#c9d6d8}.cf small{font:700 14px/1.1 Barlow,sans-serif}.cf b{font:700 28px/.95 Teko,sans-serif}.cf svg{width:22px;height:22px;vertical-align:-3px;margin-right:4px}.conf i{font:700 20px/1 Teko,sans-serif;color:#fff;background:#06181ee0;border-radius:8px;padding:6px 9px 3px}.conf.g .cf:first-child,.conf.p .cf:last-child{box-shadow:0 0 0 4px #fff}@keyframes cf{from{opacity:0;transform:translate(-50%,14px)}}@media (prefers-reduced-motion:reduce){.conf{animation:none}}</style>""")
# monstro que enfrenta o rival: fica no fundo, à esquerda, do tamanho dele, sem tapar ninguém
s("const x=st[q],longe=q==='ele',","const x=st[q],longe=q==='ele'||x.id==='mon',")
s("x.x=X(longe?w*.72:Math.max(w*.27,l*.4))","x.x=X(q==='ele'?w*.72:longe?Math.max(w*.23,l*.5+4):Math.max(w*.27,l*.4))")
i=t.index("const forte=m=>{");j=t.index("\n",i);t=t[:i]+"""/*INV*/
// onde cada mago está investindo: o elemento com mais cristais no ataque (empate: o de maior nível) e o elemento do manto. Os dois veem os dois
const forte=m=>{const n=Math.max(...m.atk);if(n<1)return -1;const o=[0,1,2,3].filter(e=>m.atk[e]===n).sort((a,b)=>m.nc[b]-m.nc[a]);return o[0]};"""+t[j:]
i=t.index("const aposta=()=>{");j=t.index("\n",i);t=t[:i]+"""const aposta=()=>{const e=forte(E.ele);return e<0?null:{e}};
const inv=m=>{const a=forte(m),d=M.manto(m),c=(e,x)=>`<span class="iv e${e}"><b>${x}</b>${IC[e]}<b>${M.NOME[e]}</b></span>`;return(a<0?'':c(a,'Ataque'))+(d<0?'':c(d,'Manto'))};
// a conta do golpe, para quem joga conferir
const conta1=(X,O,e,v,c)=>{const b=M.bate(v,c,e,X,{def:[0,0,0,0],cam:null})-v,s=X.arma==='perfurante'?0:O.def[e];return`${v} do dado${b?` +${b} de ${M.NOME[e]}`:''}${s?` −${s} do manto`:''}`};"""+t[j:]
s("mantoDe=m=>M.manto(m===E.ele?{def:m.vd}:m)","mantoDe=m=>M.manto(m)")
i=t.index("${m===E.ele&&!E.mon?`<span class=\"orbs\"");j=t.index("${m.cargas.length?`<span class=\"cg\"",i);t=t[:i]+"${E.mon?'':inv(m)}"+t[j:]
s("Ele está apostando em ${M.NOME[p.e]}</b>${p.n} dos últimos ${p.de} ataques. ${M.NOME[(p.e+3)%4]} vence ${M.NOME[p.e]}.","Ele investe em ${M.NOME[p.e]}</b>${M.NOME[(p.e+3)%4]} vence ${M.NOME[p.e]}.${mantoDe(E.ele)>=0?` O manto dele segura ${M.NOME[mantoDe(E.ele)]}.`:''}")
s("Ele aposta em ${M.NOME[p.e]}.","Ele investe em ${M.NOME[p.e]}.")
i=t.index("Ele perde ${r.ele}, você perde ${r.eu}. ${df&&");j=t.index("`);await Promise.all([voa(e,q,1,d)",i);t=t[:i]+"${eu?'Seu golpe':'Golpe dele'}: ${conta1(E[q],E[o],e,v,eu?ca:cb)}. Ele perde ${r.ele}, você perde ${r.eu}."+t[j:]
s("</style>",".vida .lin.ap{flex-wrap:wrap;row-gap:3px}.iv{display:inline-flex;align-items:center;gap:3px;background:currentColor;border-radius:6px;padding:2px 6px 0;height:21px}.iv b,.iv svg{color:#06181e}.vida .iv b{font:700 17px/19px Teko,sans-serif}.iv svg{width:14px;height:14px;margin-top:-2px}</style>")
s("if(!b||b.disabled)return;const a=b.dataset.a;","if(!b||b.disabled)return;const a=b.dataset.a;if(b.dataset.mudo)return;somBotao(b);")
s("else if(a==='som'){som=!som;pintaSom()}","else if(a==='som')abreSom();")
s('aria-label="Ligar ou desligar o som"','aria-label="Ajustar o som"')
s("else{M.monta(m,k);pulo=true}","else{M.monta(m,k);pulo=true;toca('forja')}")
s("</style>",".vol{display:grid;grid-template-columns:112px 1fr;gap:12px;align-items:center;font:700 24px/1 Teko,sans-serif;color:#ffe9c2}.vol small{display:block;font:500 13px/1.2 Barlow,sans-serif;color:#e9cfa0}.vol input{width:100%;height:44px;margin:0;accent-color:#ffd663;cursor:pointer}</style>")
# ---- versão 3: regra do elemento, mercado de três cartas, Fúria, segunda chance
s("'O número é o seu dano se vencer. Se ninguém vencer, metade. Se perder, um quarto.'","'O número é o seu dano se vencer. Se não vencer, sai metade.'")
s("Quem vence causa o dano todo. Se ninguém vencer, os dois causam metade. Quem perde causa um quarto.","Quem vence causa o dano todo. Quem não vence causa metade.")
s("Causa dano cheio mesmo quando ninguém vence.</span>","Causa o dano todo mesmo quando ninguém vence.</span>")
s("As mesmas duas cartas para os dois.","As mesmas três cartas para os dois.")
s("O manto enfraquece golpes do elemento dele, e cada um vira carga.","O manto enfraquece golpes do elemento dele, e cada um vira carga. Mas o elemento que vence o do manto dói mais.")
s("cacador:v=>`+${(v-1)*100}%`,critico:v=>`+${(v-1)*100}%`","cacador:v=>`+${Math.round((v-1)*100)}%`,critico:v=>`+${Math.round((v-1)*100)}%`,furia:v=>`+1 a cada ${v}%`")
s("v=>`+${(v-1)*100}% de dano em monstros`","v=>`+${Math.round((v-1)*100)}% de dano em monstros`");s("v=>`dado 6 é crítico: +${(v-1)*100}% de dano`","v=>`dado 6 é crítico: +${Math.round((v-1)*100)}% de dano`")
s("% de dano`,'#b79bff','b7']}","% de dano`,'#b79bff','b7'],furia:['Fúria',v=>`+1 de dano a cada ${v}% de vida perdida`,'#ff7a3d','b9']}")
s("`+${M.DRU} de vida por rodada`,'#7dffa8',`Recupera ${M.DRU} de vida no fim de cada rodada.`","`sobrevive a um golpe fatal, −${M.DRU} de vida máxima`,'#7dffa8',`Uma vez por partida, o golpe fatal deixa com 1 de vida e nada mata até o fim da rodada. Em troca, a vida máxima cai ${M.DRU}.`")
s("s=X.arma==='perfurante'?0:O.def[e];return","s=X.arma==='perfurante'?0:O.def[e],q=X.arma==='perfurante'?0:M.fraqueza(O,e);return");s("${s?` −${s} do manto`:''}`}","${s?` −${s} do manto`:''}${q?` +${q} porque o manto é de ${M.NOME[(e+1)%4]}`:''}`}")
i=t.index("  if(f.eu.d||f.ele.d){");j=t.index("}vidas();await T(520)}}",i)+len("}vidas();await T(520)}");t=t[:i]+"for(const q of['eu','ele'])if(f[q].vive)await segunda(q)"+t[j:]
s("async function revela(){","""// segunda chance do druida: o golpe era fatal, ele fica com 1 de vida
async function segunda(q){vidas();const[x,y]=ponto(q);msg(`<b style="color:#7dffa8">${q==='eu'?'Você sobreviveu':'Ele sobreviveu'} com 1 de vida</b>Segunda chance do druida. Nada ${q==='eu'?'te':'o'} mata até o fim da rodada.`);toca('ganhou');for(const z of[70,120,170])onda(x,y,'#7dffa8',z);faisca(x,y,'#7dffa8',50,10);numero(Math.max(110,Math.min(x,app.clientWidth-110)),y-20,'segunda chance','#7dffa8',1);await T(1300)}
async function revela(){""")
s("  {const x=r.ele+r.volta.ele,y=r.eu+r.volta.eu,","  for(const q of['eu','ele'])if(r.vive[q])await segunda(q);\n  {const x=r.ele+r.volta.ele,y=r.eu+r.volta.eu,")
s("const p=Math.min(r.leva,X.vida),[A,B]=ponto(q);X.vida-=p;","const p=Math.min(r.leva,X.vida),[A,B]=ponto(q),vv=M.tira(X,r.leva);if(vv)setTimeout(()=>segunda(q),350);")
s("return X.vida<=0};","if(vv)await T(1200);return X.vida<=0};")
s("if(E.bar.length<4)E.bar=[...M.baralho(),...E.bar];const cs=[E.bar.pop(),E.bar.pop()],prox=[E.bar.at(-1).v,E.bar.at(-2).v]","if(E.bar.length<8)E.bar=[...M.baralho(),...E.bar];const cs=M.oferta(E.bar),prox=[1,2,3].map(k=>E.bar.at(-k).v)")
s("sel=[null,null];E.fase='carta'","sel=cs.map(()=>null);E.fase='carta'")
s("+2 em um elemento, Fôlego (cura ${M.CURA1}). Escudo primordial: bloqueia golpes acima de ${M.PRIMO}","+2 em um elemento, Fôlego (cura ${M.CURA1}) ou Escudo primordial: ative antes dos dados e nenhum golpe acima de ${M.PRIMO} entra na rodada")
s("</style>",".mercado{grid-template-columns:repeat(3,minmax(0,1fr)) 44px;gap:7px}.mercado .verso{width:42px;height:auto;min-height:46px}.mercado .verso b{font-size:27px}.mercado .prox{font-size:14px;gap:5px}.mercado .carta button.m.pint{padding:4px 4px 5px}.mercado .carta .nm{font-size:19px}.mercado .carta .nm.lg{font-size:16.5px;letter-spacing:-.3px}</style>")
s("a menos e vira uma carga sua.`","a menos e vira uma carga sua. ${M.NOME[(M.manto(m)+3)%4]} tira ${M.fraqueza(m,(M.manto(m)+3)%4)} a mais.`")
s(" O manto dele segura ${M.NOME[mantoDe(E.ele)]}.`"," O manto dele segura ${M.NOME[mantoDe(E.ele)]} e é fraco contra ${M.NOME[(mantoDe(E.ele)+3)%4]}.`")
# ---- quatro classes no começo
i=t.index("const CAM={");j=t.index("\n",i);t=t[:i]+"""const CAM={feiticeiro:['Feiticeiro',`ataque: +${M.FEIA} em todo golpe, −${M.FEIV} de vida`,'#ff8f5a',`Joga no ataque. Todo golpe bate +${M.FEIA}, mas começa com ${M.FEIV} de vida a menos.`],guardiao:['Guardião',`defesa: todo golpe dele vem −${M.GUA}`,'#e0b25a',`Joga na defesa. Todo golpe do outro mago vem ${M.GUA} mais fraco.`],arcanista:['Arcanista',`estratégia: cada carga bate +${M.ARC}`,'#c9f2e6',`Joga na estratégia. Cada carga que você solta bate +${M.ARC}.`],druida:['Druida',`resistência: +${-M.DRU} de vida; sobrevive a um golpe fatal`,'#6cc3ff',`Joga na resistência. Começa com +${-M.DRU} de vida e, uma vez por partida, o golpe fatal deixa com 1 de vida e nada mata até o fim da rodada.`]};
const afim=c=>`Cartas de ${M.NOME[M.AFEL[c]]} valem +${M.AFIN}.`;"""+t[j:]
s("${CAM[x][0]}<small>${CAM[x][1]}</small>","${CAM[x][0]}<small>${CAM[x][1]}. ${M.NOME[M.AFEL[x]]} +${M.AFIN}</small>")
s("Escolha seu caminho</li>","Escolha sua classe</li>")
s("msg(k?`<b>${CAM[k][0]}</b>${CAM[k][3]}`:`<b>Você chegou ao level ${m.level}</b>A escolha vale até o fim da partida.`);go(k?k==='feiticeiro'?'Escolher o elemento':`Virar ${CAM[k][0].toLowerCase()}`:'Escolha um caminho',!!k)","msg(k?`<b>${CAM[k][0]}</b>${CAM[k][3]} ${afim(k)}`:'<b>Como você quer jogar?</b>A escolha vale até o fim da partida.');go(k?`Ser ${CAM[k][0].toLowerCase()}`:'Escolha uma classe',!!k)")
s("if(k==='feiticeiro'&&!pede){pede=true;tela();continue}","")
s("dele=`Ele virou ${CAM[c][0]}: ${CAM[c][3]","dele=`Ele é ${CAM[c][0]}. ${CAM[c][3]")
s("msg(`<b>Você virou ${CAM[k][0]}</b>${dele||'Ele ainda não escolheu o caminho dele.'}`)","msg(`<b>Você é ${CAM[k][0]}</b>${dele} ${E.ele.cam?afim(E.ele.cam):''}`)")
s("No level ${M.LVCAM}, escolha seu caminho.","Antes de tudo, você escolhe sua classe.")
s("<span>+${p}</span><small>${M.NOME[e]}</small>","<span>+${M.cri(A,e,p)}</span><small>${M.NOME[e]}</small>")
s("'Cada toque põe 1.'","`Cada cristal no manto dá +${M.DV} de vida.`");s("O manto de ${M.NOME[p.e]} absorve.`","Cada cristal no manto dá +${M.DV} de vida.`")
s("<small>absorve</small>","<small>defesa e vida</small>")
s(" if(ini!==JSON.stringify(m.atk))pinta()}"," const gv=M.vigia(m);if(gv>0){vidas();const[x,y]=ponto('eu');toca('bom');onda(x,y,'#7dffa8',90);numero(x,y-10,'+'+gv,'#7dffa8')}else if(gv)vidas();if(ini!==JSON.stringify(m.atk))pinta()}")
s("Cristais vão no ataque ou no manto.","Cristais vão no ataque ou no manto, e cada um no manto dá +${M.DV} de vida.")
s(".cam .mag{",".cam .mag{",) if False else None
s("</style>","""@media(orientation:landscape) and (max-height:480px){.caj:not(.cam){grid-template-columns:repeat(4,minmax(0,1fr))!important}.caj:not(.cam) .mag{min-height:82px!important;padding:4px 5px 2px!important}.caj:not(.cam) .mag span{font-size:15px!important;letter-spacing:-.3px}.caj:not(.cam) .mag small{font-size:11.5px!important;line-height:1.05}.cam .mag{padding-inline:3px!important}.cam .mag span{font-size:17px!important;letter-spacing:-.2px}.cam .mag small{font-size:11.5px!important}.mercado .carta .nm.lg{font-size:15px}.nvs span{font-size:12px}}</style>""")
s('/\\S{11}/.test(it[2])','/\\S{10}/.test(it[2])')
# ---- prateleira fixa
i=t.index('`<div class="loja"><button class="${pint(');j=t.index("</div>`:''}`;",i)
t=t[:i]+"""`<div class="loja prat">${M.PRAT.map(q=>{const fe=M.forte(A),[a,n,d]={peca:['peca','Peça',`${A.pecas} de ${M.PECAS}`],cri:['e'+fe,M.NOME[fe],'+'+M.cri(A,fe,M.NCRL)],p1:['p1','Fôlego',`cura ${M.CURA1}`],p2:['p2','Vigor',`cura ${M.CURA2}`]}[q],ja=A.hoje?.[q];return `<button class="${pint(a)[0]}${ja?' ja':''}" ${pint(a)[1]} data-p="l${q}" ${!ja&&total()+M.custa(q)<=A.ouro?'':'disabled'}><span>${n}</span><small>${d}</small><b>${ja?'comprado':M.custa(q)+' ouro'}</b></button>`}).join('')}${A.arma?'<button class="tr" data-p="x">Trocar cajado</button>':''}"""+t[j:]
i=t.index("if(r==='l'){");j=t.index("tela(true);continue}",i)
t=t[:i]+"""if(r[0]==='l'){const q=r.slice(1),fe=M.forte(A),nv=A.nv[fe];if(total()+M.custa(q)<=A.ouro&&M.pega(A,q)){toca('bom');vidas();const p=q==='peca',[x,y]=ponto(p?'orbe-eu':'eu'),sb=A.nv[fe]>nv&&A.nv[fe]>1;numero(Math.max(100,x),y-10,p?'+1 peça':q==='cri'?sb?grau(A.nv[fe],fe):`+${M.cri(A,fe,M.NCRL)}`:q==='p1'?'Fôlego':'Vigor',q==='cri'?COR[fe]:'#ffd663',1);if(sb)toca('ganhou')}"""+t[j:]
s("(m.vn[e]>1?M.EXTRA:0)","M.BON[m.vn[e]]") if "(m.vn[e]>1?M.EXTRA:0)" in t else None
s("</style>",""".loja.prat{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:7px}.prat button{position:relative;flex-direction:column;gap:0;align-items:center;justify-content:flex-end;min-height:88px;padding:0 0 22px;border-radius:10px;background:linear-gradient(#0000 20%,#06181ce6 72%),var(--a) 50% 12%/82% auto no-repeat,#0d3038;box-shadow:inset 0 0 0 2px #3d6d74;font-size:18px;line-height:.95;text-shadow:0 2px 3px #000,0 0 6px #000;overflow:hidden}.prat button span{flex:none;text-align:center;color:var(--c,#fff)}.prat button small{font-size:12px;color:#fff}.prat button b{position:absolute;inset:auto 0 0;height:20px;display:grid;place-items:center;font-size:16px;line-height:1;padding-top:2px;background:#0b2329;text-shadow:none}.prat button.ja{opacity:.4}.prat .tr{grid-column:1/-1;min-height:34px;padding:2px;justify-content:center;background:#17404a}@media(orientation:landscape) and (max-height:480px){.mercado .carta{height:138px!important}.loja.prat{margin-top:4px!important}.prat button{min-height:62px;font-size:15px;padding-bottom:18px}.prat button small{font-size:11px}.prat button b{height:17px;font-size:15px}.prat:has(.tr){grid-template-columns:repeat(4,minmax(0,1fr)) 50px}.prat .tr{grid-column:auto;min-height:0;font-size:14px;line-height:1;white-space:normal;text-align:center}}</style>""")
s(",Fôlego (cura ${M.CURA1})",",") if ",Fôlego (cura ${M.CURA1})" in t else None
s("+2 em um elemento, Fôlego (cura ${M.CURA1}) ou Escudo primordial: ative","+2 em um elemento ou Escudo primordial: ative")
s("+5 em um elemento ou +4 em outro, Vigor (cura ${M.CURA2}) ou Revide","+5 em um elemento ou +4 em outro, Revide")
s("Quanto mais cara, mais forte.</p>","Quanto mais cara, mais forte. Peça, poções e um cristal do seu elemento mais forte ficam sempre à venda embaixo.</p>")
t=t.replace('dele, vira Especialista: +2 de dano.','dele, vira Especialista: mais forte vencendo ou não.')
import re
t=re.sub(r"\?`Já tem \+2 de dano\. Como Mestre, vencer \$\{EFE\[me\]\}\.`","?`+${M.BON[2]} de dano. Como Mestre, +${M.BON[3]} e vencer ${EFE[me]}.`",t)
t=t.replace("<strong>Especialista.</strong> +2 de dano nesse elemento.","<strong>Especialista.</strong> +${M.BON[2]} de dano nesse elemento.")
t=t.replace("M.EXTRA","M.BON[2]")
s("+${M.BON[2]} de dano nesse elemento.</span>","+${M.BON[2]} de dano, e o golpe que não vence sai com ${M.DOM[2]*100}% em vez de metade.</span>")
s("<strong>Mestre.</strong> Vencer com ele","<strong>Mestre.</strong> +${M.BON[3]} de dano, ${M.DOM[3]*100}% sem vencer, e vencer com ele")
s("<strong>Mago.</strong> Causa o dano todo mesmo quando ninguém vence.","<strong>Mago.</strong> +${M.BON[4]} de dano, e o golpe sai inteiro mesmo sem vencer.")
s("<p>Dá para focar em um ou subir vários.</p>","<p>Dá para subir vários, mas quem se especializa bate mais forte.</p>")
s("Os dois levam metade: ele perde","O golpe sai mais fraco: ele perde")
s("'Causa dano cheio mesmo quando ninguém vence.'","'O golpe sai inteiro mesmo sem vencer.'")
# ---- tela limpa: o manto aparece no corpo e o investimento na aura do cajado
s("${E.mon?'':inv(m)}","")
s("cor:m.arma?ARMA[m.arma][2]:e<0?'#e8f4ff':CORB[e],","cor:e>=0?CORB[e]:m.arma?ARMA[m.arma][2]:'#e8f4ff',aura:e<0?0:.5+.14*m.nv[e],")
s("${M.CAJADOS.map(x=>`<button class=\"mag\" style","${M.CAJADOS.map(x=>`<button class=\"mag${x===M.CAJCL[m.cam]?' meu':''}\" style")
s(":'nível máximo':poder(x)}</small>",":'nível máximo':poder(x,x===M.CAJCL[m.cam]?M.NCL:1)}</small>")
s("${cap(poder(k,m.arma===k?m.nl+1:1))}.${niveisCaj(k,m.arma===k?m.nl+1:1)}`","${m.arma!==k&&k===M.CAJCL[m.cam]?`O cajado do ${CAM[m.cam][0].toLowerCase()} já nasce no nível ${M.NCL}. `:''}${cap(poder(k,m.arma===k?m.nl+1:k===M.CAJCL[m.cam]?M.NCL:1))}.${niveisCaj(k,m.arma===k?m.nl+1:k===M.CAJCL[m.cam]?M.NCL:1)}`")
s("</style>",""".caj .mag.meu{box-shadow:0 0 0 2px #ffd663,0 0 14px #ffd663a0!important}.caj .mag.meu::after{content:'da sua classe';position:absolute;right:6px;top:-9px;background:#ffd663;color:#2a1c00;font:700 13px/1 Teko,sans-serif;padding:3px 6px 1px;border-radius:6px}.caj:not(.cam) .mag{position:relative;overflow:visible}@media(orientation:landscape) and (max-height:480px){.caj .mag.meu::after{content:'sua classe';font-size:11px;padding:2px 4px 0;right:3px;white-space:nowrap}}</style>""")
s("const afim=c=>`Cartas de ${M.NOME[M.AFEL[c]]} valem +${M.AFIN}.`;","const afim=c=>`Cartas de ${M.NOME[M.AFEL[c]]} valem +${M.AFIN}. Cajado: ${ARMA[M.CAJCL[c]][0]}.`;")
open('/home/user/duelo/index.html','w').write(t)
c=open('/home/user/duelo/cena.js').read()
if 'est.mede' not in c:
    a="if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}";assert c.count(a)==1
    c=c.replace(a,"if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}if(est.w!==w||est.hh!==h){est.w=w;est.hh=h;est.mede?.(w,h)}");
open('/home/user/duelo/cena.js','w').write(c)
