# classe conquistada na tela, e o mago crescendo. Roda depois do loja_ui.py
p='/home/user/duelo/index.html';t=open(p).read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
# corpo: começa menor e cresce; halo na cor da classe
s("manto:mantoDe(m),esc:1,id:q==='al'?'ele':q,","manto:mantoDe(m),esc:q==='al'?1:.86+.035*(m.level-1),classe:m.cam?CAM[m.cam][2]:null,porte:m.cam?.34+.19*(m.level-1):0,id:q==='al'?'ele':q,")
s("(m.xp-M.XPL*(m.level-1))/M.XPL","(m.xp-M.XPN[m.level-1])/(M.XPN[m.level]-M.XPN[m.level-1])")
i=t.index("const CAM={feiticeiro");j=t.index("async function caminhos(){");k=t.index("/* dragão: os dois magos do mesmo lado",j)
t=t[:i]+r'''const CAM={feiticeiro:['Feiticeiro',l=>`ataque: +${M.FEIA[l]} em todo golpe`,'#ff8f5a',l=>`Joga no ataque. Todo golpe bate +${M.FEIA[l]}, com ${M.FEIV} de vida a menos.`],guardiao:['Guardião',l=>`defesa: todo golpe contra ele vem −${M.GUA[l]}`,'#e0b25a',l=>`Joga na defesa. Todo golpe do outro mago vem ${M.GUA[l]} mais fraco.`],arcanista:['Arcanista',l=>`estratégia: cada carga bate +${M.ARC[l]}`,'#c9f2e6',l=>`Joga na estratégia. Cada carga que você solta bate +${M.ARC[l]}.`],druida:['Druida',l=>`resistência: +${M.DRU.slice(0,l+1).reduce((a,b)=>a+b)} de vida`,'#6cc3ff',l=>`Joga na resistência. Ganha +${M.DRU.slice(0,l+1).reduce((a,b)=>a+b)} de vida e, uma vez por partida, o golpe fatal deixa com 1 de vida e nada mata até o fim da rodada.`]},gr=X=>Math.max(0,X.level-2),forca2=X=>X.cam?`${CAM[X.cam][0]} ${CAM[X.cam][1](gr(X)).replace(/^[^:]*: /,'agora com ').replace('agora com todo golpe contra ele vem','agora segura:').replace('agora com cada carga bate','agora com cada carga em')}`:'';
const afim=c=>`Cartas de ${M.NOME[M.AFEL[c]]} valem +${M.AFIN}. Cajado: ${ARMA[M.CAJCL[c]][0]}.`;
async function caminhos(){const m=E.eu,B=E.ele;
 if(M.podeCam(B)){const c=M.camSo(B,m,riv().n),[x,y]=ponto('ele'),cor=CAM[c][2];pinta();vidas();jogada();E.fase='carta';$('passos').innerHTML='';$('cols').innerHTML='';for(const z of[60,100,140])onda(x,y,cor,z);faisca(x,y,cor,50,10);numero(x,y-20,CAM[c][0],cor,1);toca('bom');msg(`<b style="color:${cor}">Ele virou ${CAM[c][0]}</b>${CAM[c][3](gr(B)).replace('que você solta','que ele solta').replace('do outro mago','seu')}`);go('Continuar',true);await escolhe(false)}
 if(!M.podeCam(m))return;
 E.fase='carta';pinta();vidas();$('passos').innerHTML='<li aria-current="step" style="grid-column:1/-1">Você pode seguir uma classe</li>';let k=null;const ab=M.abre(m);jogada();
 const tela=()=>{$('cols').className='';$('cols').innerHTML=`<div class="magias caj cam">${M.CAMINHOS.map(x=>{const o=ab.includes(x),e=M.AFEL[x];return`<button class="mag${pint(x)[0]}" ${o?'':'disabled'} style="color:${CAM[x][2]}${ARTI.has(x)?`;--a:url(arte/i_${x}.webp)`:''}" data-p="${x}" aria-pressed="${k===x}"><span>${CAM[x][0]}<small>${o?CAM[x][1](gr(m)):`falta ${M.CCLA-m.nc[e]>1?M.CCLA-m.nc[e]+' cartas':'1 carta'} de ${M.NOME[e]}`}</small></span></button>`}).join('')}</div>`;
  msg(k?`<b>${CAM[k][0]}</b>${CAM[k][3](gr(m))} ${afim(k)}`:'<b>Qual classe você quer seguir?</b>Vale até o fim, e fica mais forte a cada level. Dá para esperar e escolher depois.');go(k?`Ser ${CAM[k][0].toLowerCase()}`:'Esperar',true)};tela();
 for(;;){const v=await escolhe();if(v==='go')break;toca('toque');k=k===v?null:v;tela()}
 $('cols').innerHTML='';if(!k)return;M.segueCam(m,k);$('passos').innerHTML='';pinta();vidas();const[x,y]=ponto('eu'),cor=CAM[k][2];toca('ganhou');for(const z of[70,120,170])onda(x,y,cor,z);faisca(x,y,cor,60,11);numero(Math.max(110,x),y-20,CAM[k][0],cor,1);msg(`<b style="color:${cor}">Você é ${CAM[k][0]}</b>${CAM[k][3](gr(m))} ${afim(k)}`);go('Continuar',true);await escolhe(false)}
// subir de level: o mago cresce na cena
function sobeLv(q){const X=E[q],[x,y]=ponto(q),cor=X.cam?CAM[X.cam][2]:'#7dffa8';pinta();vidas();toca(q==='eu'?'ganhou':'bom');for(const z of[70,120,170])onda(x,y,cor,z);faisca(x,y,cor,60,11);numero(Math.max(80,x),y-34,`Level ${X.level}`,cor)}
'''+t[k:]
# no fim do duelo, a experiência
a="E.vez=9;colunas();msg(`<b>Ele perdeu ${soma[0]}, você perdeu ${soma[1]}</b>";s(a,"E.vez=9;colunas();for(const q of['ele','eu'])if(fx?.[q].lv)sobeLv(q);msg(`<b>${fx?.eu.lv?`Você subiu para o level ${E.eu.level}${E.eu.cam?`: ${forca2(E.eu)}`:`: +${M.VIDAL} de vida, +${M.LVD} em cada dado`}`:`Ele perdeu ${soma[0]}, você perdeu ${soma[1]}`}</b>${fx?`+${fx.eu.xp} de experiência. `:''}")
s(" if(E.eu.vida&&E.ele.vida){const f={eu:M.fimRodada(E.eu),ele:M.fimRodada(E.ele)};"," let fx=null;if(E.eu.vida&&E.ele.vida){const f=fx={eu:M.fimRodada(E.eu),ele:M.fimRodada(E.ele)};")
# nos monstros também
s("if(up[i]){onda(x,y,'#7dffa8',130);faisca(x,y,'#7dffa8',50,11);setTimeout(()=>numero(x,y-34,`Level ${E[q].level}`,'#7dffa8'),350)}","if(up[i])sobeLv(q)")
s("+${up[0]*M.VIDAL} de vida e +${up[0]*M.LVD} em cada dado`","${E.eu.cam?forca2(E.eu):`+${up[0]*M.VIDAL} de vida, +${up[0]*M.LVD} em cada dado`}`")
s("Vencer dá ouro e experiência. Cada level: +${M.VIDAL} de vida e +${M.LVD} nos dados. Antes de tudo, você escolhe sua classe.","Todos dão ouro, experiência e cristal.</span></li><li><b>4</b><span><strong>Classe.</strong> Os duelos também dão experiência. No level ${M.LVCAM}, com ${M.CCLA} cartas do elemento dela, você vira Feiticeiro (Fogo), Druida (Água), Guardião (Terra) ou Arcanista (Ar). O poder cresce a cada level.")
s("</style>",".cam .mag:disabled{opacity:.42;filter:saturate(.4)}</style>")
open(p,'w').write(t)
