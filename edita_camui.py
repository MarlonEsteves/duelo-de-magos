D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"DRU:4,GUA:2,ARC:4,","DRU:3,GUA:2,ARC:6,")
open(D+'regras.js','w').write(r)
t=open(D+'index.html').read()
t=s(t,":c.olho?['b7',OLHO,",":c.refl?['b5',ESC2,'Escudo refletor','nesta rodada, devolve metade do golpe']:c.olho?['b7',OLHO,")
t=s(t,"c.primo?'um escudo primordial':","c.primo?'um escudo primordial':c.refl?'um escudo refletor':")
t=s(t,"m.escudo?'<span>barreira</span>':'',","m.cam?`<span style=\"color:${CAM[m.cam][2]}\">${CAM[m.cam][0].toLowerCase()}</span>`:'',m.escudo?'<span>barreira</span>':'',m.refl?'<span style=\"color:#7dffa8\">escudo refletor</span>':'',")
t=s(t,"async function rodada(){","""// caminhos: no level LVCAM cada mago escolhe o seu, uma vez só
const CAM={feiticeiro:['Feiticeiro',`−${M.FEIV} de vida, +${M.FEIA} de ataque em um elemento`,'#ff8f5a',`Perde ${M.FEIV} de vida, ganha +${M.FEIA} de ataque e vira Mago do elemento que escolher.`],druida:['Druida',`+${M.DRU} de vida por rodada`,'#7dffa8',`Recupera ${M.DRU} de vida no fim de cada rodada.`],guardiao:['Guardião',`golpes dele: −${M.GUA}`,'#8cc8ff',`Todo golpe do outro mago vem ${M.GUA} mais fraco.`],arcanista:['Arcanista',`cada carga solta: +${M.ARC}`,'#ffe45c',`Cada carga que você solta bate +${M.ARC}.`]};
async function caminhos(){const m=E.eu,B=E.ele;let dele='';if(M.podeCam(B)){const c=M.camSo(B,m,riv().n);dele=`Ele virou ${CAM[c][0]}: ${CAM[c][3].replace('que você solta','que ele solta').replace('do outro mago','seu').replace('que escolher','que escolheu, em segredo')}`}
 if(!M.podeCam(m)){if(dele){pinta();vidas();$('cols').innerHTML='';msg(`<b>Ele escolheu um caminho</b>${dele}`);go('Continuar',true);await escolhe()}return}
 E.fase='carta';pinta();vidas();$('passos').innerHTML='<li aria-current="step" style="grid-column:1/-1">Escolha seu caminho</li>';let k=null,el=null,pede=false;
 const tela=()=>{$('cols').className='';$('cols').innerHTML=pede?`<div class="escs"><strong>Mago de qual elemento?</strong>${[0,1,2,3].map(e=>`<button class="mag e${e}" data-p="e${e}" aria-pressed="${el===e}">${IC[e]}<span>${M.NOME[e]}</span></button>`).join('')}</div>`:`<div class="magias caj cam">${M.CAMINHOS.map(x=>`<button class="mag" style="color:${CAM[x][2]}" data-p="${x}" aria-pressed="${k===x}"><span>${CAM[x][0]}<small>${CAM[x][1]}</small></span></button>`).join('')}</div>`;
  if(pede){msg(el===null?'<b>Feiticeiro</b>Escolha o elemento. O outro mago não vê qual.':`<b>Feiticeiro de ${M.NOME[el]}</b>−${M.FEIV} de vida, +${M.FEIA} de ataque em ${M.NOME[el]}.`);go(el===null?'Escolha o elemento':`Virar feiticeiro de ${M.NOME[el]}`,el!==null)}
  else{msg(k?`<b>${CAM[k][0]}</b>${CAM[k][3]}`:`<b>Você chegou ao level ${m.level}</b>A escolha vale até o fim da partida.`);go(k?k==='feiticeiro'?'Escolher o elemento':`Virar ${CAM[k][0].toLowerCase()}`:'Escolha um caminho',!!k)}};tela();
 for(;;){const v=await escolhe();if(v==='go'){if(k==='feiticeiro'&&!pede){pede=true;tela();continue}break}toca('toque');if(pede)el=+v[1];else k=k===v?null:v;tela()}
 M.segueCam(m,k,el);$('cols').innerHTML='';pinta();vidas();const[x,y]=ponto('eu'),cor=CAM[k][2];toca('ganhou');for(const z of[70,120,170])onda(x,y,cor,z);faisca(x,y,cor,60,11);numero(Math.max(110,x),y-20,CAM[k][0],cor,1);msg(`<b>Você virou ${CAM[k][0]}</b>${dele||'Ele ainda não escolheu o caminho dele.'}`);go('Ir ao mercado',true);await escolhe()}
async function rodada(){""")
t=s(t,"if(M.temMonstro(E.rod)&&await caca())return;","if(M.temMonstro(E.rod)&&await caca())return;if(M.podeCam(E.eu)||M.podeCam(E.ele))await caminhos();")
i=t.index("  if(!E.eu.vida||!E.ele.vida)break}{const vs=")
t=t[:i]+"""  for(const[q,o,d,e]of[['eu','ele',r.volta.eu,a],['ele','eu',r.volta.ele,b]])if(d){const[x,y]=ponto(o);msg(`<b>${o==='eu'?'Seu escudo refletor':'O escudo refletor dele'} devolveu ${d}</b>`);toca('bom');onda(x,y,'#7dffa8',110);numero(x,y-50,'refletiu','#7dffa8',1);await T(260);await voa(e<4?e:0,o,1,d);await fere(q,d,e<4?e:0);await T(420)}
"""+t[i:]
t=s(t,"treme(0);vidas();await T(620)}}\n await T(240);","treme(0);vidas();await T(620)}\n  if(f.eu.d||f.ele.d){msg('<b style=\"color:#7dffa8\">O druida se recupera</b>');toca('bom');for(const q of['eu','ele'])if(f[q].d){const[x,y]=ponto(q);onda(x,y,'#7dffa8',80);numero(x,y-10,'+'+f[q].d,'#7dffa8')}vidas();await T(520)}}\n await T(240);")
t=s(t,"{E.eu.vida=E.ele.vida=1;E.final=true;","{M.desempate(E.eu,E.ele);E.final=true;")
t=s(t,"ou poção de ${M.CURA2}, para beber na luta","poção de ${M.CURA2} ou escudo refletor")
i=t.index("</style>");t=t[:i]+".cam .mag{grid-template-columns:1fr!important;min-height:84px}"+t[i:]
open(D+'index.html','w').write(t)
q=open(S+'mm.js').read()
q=s(q,"q('.niv')?'niv':","q('.cam .mag')||/Mago de qual/.test(q('#cols')?.textContent)?'cam':(q('.go:not([disabled])')&&/Ele escolheu um caminho|Você virou/.test(q('#msg')?.textContent))?'camok':q('.niv')?'niv':")
q=s(q,"  if(s==='ativa'){","  if(s==='camok'){await foto('camok');await cl('.go');await p.waitForTimeout(calmo?110:300);continue}\n  if(s==='cam'){await foto('cam');const c=['feiticeiro','druida','guardiao','arcanista'][Math.random()*4|0];await cl(`[data-p=${c}]`);await foto('camb');await cl('.go');if(c==='feiticeiro'){await cl(`[data-p=e${Math.random()*4|0}]`);await foto('camel');await cl('.go')}ev[c]=(ev[c]||0)+1;await p.waitForTimeout(calmo?110:300);continue}\n  if(s==='ativa'){")
q=s(q,"'NPRIMO:14'","'NPRIMO:3').replace('NREFL:3','NREFL:14').replace('XPL:4','XPL:2'")
open(S+'mm.js','w').write(q)
