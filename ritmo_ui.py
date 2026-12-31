# etapas, explicação dos itens no toque, escudos na frente do mago e Transmutação. Roda depois do segura.py
import re
p='/home/user/duelo/index.html';t=open(p).read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
# crescimento em 6 levels; a classe chega no 3
s(".86+.035*(m.level-1)",".86+.028*(m.level-1)");s("m.cam?.34+.19*(m.level-1):0","m.cam?.4+.2*Math.max(0,m.level-3):0")
s("gr=X=>Math.max(0,X.level-2)","gr=X=>Math.max(0,X.level-3)")
s("`falta ${M.CCLA-m.nc[e]>1?M.CCLA-m.nc[e]+' cartas':'1 carta'} de ${M.NOME[e]}`","`precisa ser Mago d${ART[e]} ${M.NOME[e]}`")
i=t.index("Os duelos também dão experiência. No level");j=t.index("O poder cresce a cada level.",i)
t=t[:i]+"Cada elemento tem etapas: Aprendiz, Especialista, Mestre e Mago. Você sobe comprando cartas dele. Mago e level ${M.LVCAM} abrem a classe: Feiticeiro (Fogo), Druida (Água), Guardião (Terra) ou Arcanista (Ar). "+t[j:]
s("A partir da rodada 5.","Nas rodadas 3, 5, 7 e 9. Na ${M.RDRAG}, o dragão.")
# manto corta cargas: aparece na conta do golpe
s("const b=M.bate(v,c,e,X,{def:[0,0,0,0],cam:null})-v,","const b=M.bate(v,c,e,X,{def:[0,0,0,0],cam:null})-v,ct=M.corta(c,X,O),")
s("${s?` −${s} do manto`:''}","${s+ct?` −${s+ct} do manto`:''}")
s("cada um no manto dá +${M.DV} de vida.","cada um no manto dá +${M.DV} de vida e segura parte dos ataques carregados.")
# transmutação: sem custo por cristal, com tempo para ver
s("Custa ${M.TROCAC} de ouro por cristal. Você tem ${m.ouro}.","Os cristais e o seu nível nele vão para o elemento novo.")
s(" de ${M.NOME[a]}: ${c} de ouro.`"," de ${M.NOME[a]} e o seu nível vão junto.`");s("Seu nível em ${M.NOME[a]} fica onde está. Ele só descobre quando você atacar.","Seu nível também vai. Ele só descobre quando você atacar.")
s("`Pagar ${c} de ouro`","'Transmutar'")
i=t.index("${cs.some((c,i)=>c.trans&&sel[i]!==null)?");j=t.index("Próxima rodada:",i);t=t[:i]+t[j:]
s("async function transmutar(){const m=E.eu;","async function transmutar(){jogada();const m=E.eu;")
s("parte(a,x,y,8,30);await T(260);parte(b,x,y,12,60);onda(x,y,COR[b],120);numero(Math.max(110,x),y-20,M.NOME[b],COR[b],1);await T(600)","$('cols').style.visibility='hidden';go('Transmutar',false);msg(`<b>${M.NOME[a]} virou ${M.NOME[b]}</b>${titulo(m)}.`);parte(a,x,y,14,50);onda(x,y,COR[a],90);await T(650);parte(b,x,y,18,80);onda(x,y,COR[b],120);onda(x,y,COR[b],180);faisca(x,y,COR[b],50,11);numero(Math.max(110,x),y-20,M.NOME[b],COR[b],1);await T(1300);$('cols').style.visibility=''")
# toque explica o item
s("tela=(vez,novo)=>{const cabe=","INFO={peca:()=>[`Peça de cajado (${A.pecas} de ${M.PECAS})`,`${M.PECAS} montam um cajado: +${M.BCAJ[1]} em todo golpe e um poder.`],primo:()=>['Escudo primordial',`Ativado, golpe acima de ${M.PRIMO} não tira nada. Dura a rodada.`],refl:()=>['Revide','Escudo de espelho: devolve metade do golpe. Dura a rodada.'],escudo:()=>['Couraça','Ativada, todo golpe tira só metade. Dura a rodada.'],pesc:()=>[`Peça de selo (${A.pesc%M.PESC} de ${M.PESC})`,`${M.PESC} montam um Selo: apaga o maior ataque de um elemento.`],trans:()=>['Transmutação','Leva seus cristais e o seu nível de um elemento para outro.'],p1:()=>['Fôlego',`Poção: beba na luta e cure ${M.CURA1} de vida.`],p2:()=>['Vigor',`Poção: beba na luta e cure ${M.CURA2} de vida.`],mina:()=>['Veio de Ouro','Rende mais ouro em toda rodada, até o fim.']},conta=(k,seg)=>{const[a,b]=INFO[k==='selo'?'pesc':k]();msg(`<b>${a}</b>${b}${seg?` <em class=\"sg\">${seg}</em>`:''}`)},tela=(vez,novo)=>{const cabe=")
s("${!ja&&total()+M.custa(q)<=A.ouro?'':'disabled'}><span>${n}</span>","${!ja&&total()+M.custa(q)<=A.ouro?'':'aria-disabled=\"true\"'}><span>${n}</span>")
s("""${pint(nomeArte(c))[1]} data-p="${i}0" aria-pressed="${sel[i]===0}" ${cabe(i)?'':'disabled'}>""","""${pint(nomeArte(c))[1]} data-p="${i}0" aria-pressed="${sel[i]===0}" ${cabe(i)?'':vez?'aria-disabled="true"':'disabled'}>""")
s("const r=await escolhe();if(r==='go')break;if(r[0]==='l')","const r=await escolhe();if(r==='go')break;if(r[0]==='?'){const q=r.slice(1);if(q[0]==='l'){const k=q.slice(1);conta(k==='esc'?M.VIT:k,A.hoje?.[k]?'Já comprado nesta rodada.':total()+M.custa(k)>A.ouro?'Falta ouro.':'Segure para comprar.')}else conta(nomeArte(cs[+q[0]]),'Falta ouro.');toca('toque');continue}if(r[0]==='l')")
s("sel[i]=sel[i]===o?null:o;toca('toque');tela(true)}","sel[i]=sel[i]===o?null:o;toca('toque');tela(true);if(sel[i]!==null&&!cs[i].ops)conta(nomeArte(cs[i]))}")
s("{msg('<b>Segure para comprar</b>Soltar antes cancela.');return}","{if(toque){const f=toque;toque=null;f('?'+b.dataset.p)}return}\n if(b.getAttribute('aria-disabled')==='true'){if(toque&&b.dataset.p){const f=toque;toque=null;f('?'+b.dataset.p)}return}")
s("if(!b||b.disabled||!toque||!ev.isPrimary","if(!b||b.disabled||b.getAttribute('aria-disabled')==='true'||!toque||!ev.isPrimary")
# escudos na frente do mago
s("const ativos=m=>[m.escudo&&'<span>Couraça ativada</span>',m.refl&&'<span style=\"color:#7dffa8\">Revide ativado</span>',m.primo&&'<span style=\"color:#ffd663\">primordial ativado</span>',m.selo!==null","""// cada escudo ativo fica na frente do mago. O dele é segredo: só aparece quando segura um golpe
const ESQ=['primo','refl','escudo'];
function escudos(){const ar=app.querySelector('.arena');if(!ar||!E)return;const g=$('eu');if(!g)return;const r=g.getBoundingClientRect(),a=ar.getBoundingClientRect(),on=ESQ.filter(k=>E.eu[k]);for(const k of ESQ){let d=ar.querySelector('.esq.'+k);if(!on.includes(k)){d?.remove();continue}if(!d){d=document.createElement('img');d.className='esq '+k;d.alt='';d.src=`arte/s_${k}.webp`;ar.append(d)}const h=r.height*[1,.82,.68][on.length-1],i=on.indexOf(k)-(on.length-1)/2;d.style.height=h+'px';d.style.left=r.left-a.left+r.width/2+i*h*.6+'px';d.style.top=Math.min(r.top-a.top+r.height*.6,a.height-h*.5-4)+'px'}}
// o escudo segura o golpe: cresce, brilha e some (se for o dele) ou volta ao lugar
function bateEsc(q,k){const ar=app.querySelector('.arena'),g=$(q);if(!ar||!g)return;const r=g.getBoundingClientRect(),a=ar.getBoundingClientRect(),d=document.createElement('img');d.className='esq bate '+k;d.alt='';d.src=`arte/s_${k}.webp`;d.style.height=r.height*1.35+'px';d.style.left=r.left-a.left+r.width/2+'px';d.style.top=Math.min(r.top-a.top+r.height*.55,a.height-r.height*.7)+'px';ar.append(d);d.animate([{opacity:0,transform:'translate(-50%,-50%) scale(.6)'},{opacity:1,transform:'translate(-50%,-50%) scale(1.15)',offset:.25},{opacity:1,transform:'translate(-50%,-50%) scale(1)',offset:.7},{opacity:0,transform:'translate(-50%,-50%) scale(1.12)'}],{duration:950,easing:'ease-out'}).onfinish=()=>d.remove()}
const ativos=m=>[m.selo!==null""")
s("function vidas(){","function vidas(){requestAnimationFrame(escudos);")
s(" st.fundo=[X(w/2)"," requestAnimationFrame(escudos);st.fundo=[X(w/2)")
s("if(bl||p){const[x,y]=ponto(q),","if(bl||p){if(p)bateEsc(q,'primo');const[x,y]=ponto(q),")
s("for(const q of['eu','ele'])if(r['bar_'+q]){","for(const q of['eu','ele'])if(r['bar_'+q]){bateEsc(q,'escudo');")
s("if(d){const[x,y]=ponto(o);msg(`<b>${o==='eu'?'Seu Revide'","if(d){bateEsc(o,'refl');const[x,y]=ponto(o);msg(`<b>${o==='eu'?'Seu Revide'")
s("if(r.bl){onda(x,y,'#ffd663',120);","if(r.bl){if(!k)bateEsc('eu','primo');onda(x,y,'#ffd663',120);")
# ativar pela bag também na hora da luta
A="""Ainda está vazia. O que for comprado fica guardado aqui.'}</p>""";s(A+"""<button class="go2" data-fecha="1">Fechar</button>""",A+"""<div class="pebag">${eu&&c&&ESQ.includes(k)&&E.fase==='escolhe'&&(!E.mon||E.mon.dr)&&M.podeUsar(X,k)?`<button class="go2 atv" data-ativa="${k}">Ativar agora</button>`:''}<button class="go2" data-fecha="1">Fechar</button></div>""")
s(" if(b.dataset.bag){"," if(b.dataset.ativa){const k=b.dataset.ativa;if(E.fase==='escolhe'&&M.usa(E.eu,k)){$('bolsa').remove();vidas();const[x,y]=ponto('eu'),cor={primo:'#ffd663',refl:'#8fe6ff',escudo:'#b8c7d9'}[k];toca('escudo');onda(x,y,cor,120);faisca(x,y,cor,40,9);numero(Math.max(110,x),y-20,CURTO[k],cor,1);colunas();botao()}return}\n if(b.dataset.bag){")
s("'Use no passo Montar, antes dos dados.'","'Ative no passo Montar ou aqui na bag, durante a luta.'")
s("</style>",""".esq{position:absolute;z-index:2;pointer-events:none;transform:translate(-50%,-50%);opacity:.86;animation:esq 2.6s ease-in-out infinite}.esq.primo{filter:drop-shadow(0 0 10px #ffd663) drop-shadow(0 0 3px #ffe9a8)}.esq.refl{filter:drop-shadow(0 0 11px #7fe3ff) drop-shadow(0 0 3px #fff)}.esq.escudo{filter:drop-shadow(0 0 9px #b8c7d9)}.esq.bate{z-index:4;animation:none}@keyframes esq{50%{opacity:.66;transform:translate(-50%,calc(-50% - 4px))}}@media(prefers-reduced-motion:reduce){.esq{animation:none}}#msg .sg{font-style:normal;color:#ffd663;white-space:nowrap}.loja button[aria-disabled=true]{opacity:.45}#bolsa .pebag{position:sticky;bottom:0;display:flex;gap:8px}#bolsa .pebag .go2{flex:1;margin:0;min-width:0}@media(orientation:landscape) and (max-height:420px){.prat [data-p=lesc]>span{font-size:13px!important;letter-spacing:-.02em}#msg{font-size:12px;line-height:1.05}#msg b{font-size:16px}.pe{padding-top:3px;padding-bottom:4px}#bolsa h2{font-size:22px;margin:0}#bolsa .lugares{grid-template-columns:repeat(8,1fr);gap:5px}#bolsa .lugares span{font-size:12px}#bolsa p{margin:3px 0}#bolsa .pebag .go2{padding:6px 8px;min-height:44px;font-size:20px}#bolsa .pebag{margin-top:4px}}#bolsa .atv{background:linear-gradient(#ffe9a8,#e0b25a);color:#2a1a05}</style>""")
# subiu de etapa no elemento: o cajado acende e o título aparece por cima do mago
s("const antes=[A.vida,B.vida];cs.forEach((c,i)=>","const nvA=[...A.nv],antes=[A.vida,B.vida];cs.forEach((c,i)=>")
s("if(sel.some(x=>x!==null))toca('bom');pinta();vidas();tela(false);","if(sel.some(x=>x!==null))toca('bom');pinta();vidas();tela(false);{const e=A.nv.findIndex((n,e)=>n>nvA[e]);if(e>=0){const[x,y]=ponto('orbe-eu'),[X1]=ponto('eu');toca('ganhou');for(const z of[70,120,170])onda(x,y,COR[e],z);faisca(x,y,COR[e],50,11);numero(Math.max(120,X1),y-26,`${M.TITULO[A.nv[e]]} d${ART[e]} ${M.NOME[e]}`,COR[e],1);jogada();await T(500)}}")
s("TROCA,'Transmutação','troca o elemento dos seus cristais'","TROCA,'<span style=\"font-size:.82em\">Transmutar</span>','leva cristais e nível para outro elemento'")
open(p,'w').write(t)
