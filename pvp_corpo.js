/* ---- PVP: dois aparelhos na mesma sala ----
 Os dois jogam a mesma partida, passo a passo. Em cada passo, cada um manda o que fez e o estado do próprio mago, e só segue quando chega o do outro.
 Tudo que é sorte (dados, cartas, dragão, prêmios) sai da mesma semente, por isso é igual para os dois. Nada fica guardado: quem fecha a página sai da partida */
let SALA=null;
const VERP=2,misto=s=>{let h=1779033703;for(let i=0;i<s.length;i++){h=Math.imul(h^s.charCodeAt(i),3432918353);h=h<<13|h>>>19}return h>>>0};
// sorteio com nome: no PVP o mesmo nome dá sempre a mesma sequência nos dois aparelhos
function sorteP(k){if(!PV)return Math.random;let a=misto(`${PV.s}|${E.rod}|${E.final?'f'+SALA?.n:''}|${k}`);return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const dados3=k=>{const f=sorteP(k);return[0,0,0].map(()=>1+Math.floor(f()*6))},
 de4=v=>[0,1,2,3].includes(v)?v:0,de3=v=>[0,1,2].includes(v)?v:-1,tres5=l=>[0,1,2].map(i=>{const v=Array.isArray(l)?l[i]:4;return[0,1,2,3,4].includes(v)?v:4}),
 PARTE=['vida','pocoes','bebeu','primos','primo','refl','escudo','bag','cargas','atk','ouro','nv','nc','va','vn','pend'],parteDe=X=>JSON.parse(JSON.stringify(Object.fromEntries(PARTE.slice(0,9).map(k=>[k,X[k]])))),
 // o que chega do outro aparelho só passa se for número, sim/não ou palavra curta de letras
 limpo=(v,n=0)=>v===null||typeof v==='boolean'?v:typeof v==='number'?(Number.isFinite(v)?v:0):typeof v==='string'?(/^\w{0,24}$/.test(v)?v:''):n>7?null:Array.isArray(v)?v.slice(0,80).map(x=>limpo(x,n+1)):typeof v==='object'?Object.fromEntries(Object.entries(v).slice(0,60).filter(([k])=>/^\w{1,24}$/.test(k)&&k!=='__proto__').map(([k,x])=>[k,limpo(x,n+1)])):null,
 soParte=x=>Object.fromEntries(Object.entries(x||{}).filter(([k])=>PARTE.includes(k)));
function poeEle(x){if(!x||!Number.isFinite(x.vida)||!Array.isArray(x.atk))return;const B=E.ele,oc=B.oc;for(const k of Object.keys(B))delete B[k];Object.assign(B,M.mago(),x);if(oc!=null)B.oc=oc;else delete B.oc}
const meuX=()=>{const x=JSON.parse(JSON.stringify(E.eu));delete x.oc;delete x.vi;return x};
// o par: a página do outro jogador, se ainda estiver na sala
const parP=()=>SALA?.sala.peers().find(p=>p.peer===SALA.par);
function manda(){const S=SALA;if(!S)return;Promise.resolve(S.sala.presence({j:S.j})).catch(e=>{S.erro=e?.code})}
// espera o passo n do outro. Se ele sumir da sala, avisa e deixa sair
async function chega(n,t){const S=SALA,g=GER,ini=Date.now();let some=0,av=0,re=Date.now();for(;;){if(SALA!==S||g!==GER)await new Promise(()=>{});const p=parP(),d=Array.isArray(p?.presence.j)&&p.presence.j.find(x=>x?.n===n);if(d){if(av){toque=null;msg('');go('Continuar',false)}if(t&&d.t!==t)return quebra();return limpo(d)}
  const ag=Date.now(),fora=!p||!S.sala.connected();some=fora?some||ag:0;if(ag-re>4000){re=ag;manda()}
  const q=some&&ag-some>8000?2:ag-ini>350?1:0;if(q!==av){av=q;if(q===2){msg(`<b>A ligação com ${riv().nome} caiu</b>Se a pessoa voltar em instantes, a partida continua. Se ela fechou o jogo, a partida acabou.`);go('Sair da partida',true);toque=()=>salaP();const b=$('outra');if(b)b.textContent=`${riv().nome} saiu`}else if(q===1){toque=null;msg(`<b>Esperando ${riv().nome}</b>Você já terminou a sua parte.`);go('Esperando',false)}}
  await new Promise(ok=>setTimeout(ok,90))}}
async function quebra(){toque=null;msg('<b>Os dois aparelhos se desencontraram</b>Esta partida não pode continuar. Crie uma sala nova.');go('Voltar',true);toque=()=>salaP();await new Promise(()=>{})}
const espia=()=>chega(SALA.n+1,'magias');
async function troca(t,d={},poe=true){const S=SALA,n=++S.n;S.j=[{n,t,...d,x:meuX()},...S.j].slice(0,2);manda();const o=await chega(n,t);if(poe)poeEle(o.x);return o}
function largaSala(){const S=SALA;SALA=null;PV=null;M.pvp=false;if(S){try{Promise.resolve(S.sala.leave()).catch(()=>{})}catch(e){}}}
const telaS=(h,c)=>{app.innerHTML=`<div class="mapa perfil"><div class="topo"><button data-a="${SALA?'pvp':'capa'}" aria-label="Voltar">${SETA}</button></div><div class="corpo salap"><h2>${h}</h2>${c}</div></div>`};
function salaP(av=''){sai();if(H.f<LIC){telaS('PVP','<p>O PVP abre quando você termina a Escola de Magia.</p><button class="go" data-a="historia">Ir para a escola</button>');return}
 telaS('PVP',`<p>Duelo contra outra pessoa, em outro celular.</p><div class="duo"><div><label class="cxp"><span>Seu nome de mago</span><input id="nome" maxlength="${NOMEMAX}" autocomplete="off" autocapitalize="words" enterkeyhint="done" placeholder="Escreva seu nome"></label><button class="go" id="cria">Criar sala</button></div><div><label class="cxp"><span>Ou entre com o código de outra sala</span><input id="cod" class="cdg" inputmode="numeric" maxlength="4" autocomplete="off" enterkeyhint="go" placeholder="0000"></label><button class="go" id="entra">Entrar</button></div></div><p class="aviso" aria-live="polite">${av}</p>`);
 ligaNome();const c=$('cod');c.oninput=()=>c.value=c.value.replace(/\D/g,'').slice(0,4);c.onkeydown=e=>{if(e.key==='Enter')$('entra').click()};
 $('cria').onclick=()=>{if($('nome').value)$('nome').onchange();ligaP(true)};$('entra').onclick=()=>{if($('nome').value)$('nome').onchange();if(c.value.length<4){app.querySelector('.aviso').textContent='O código tem quatro números.';c.focus();return}ligaP(false,c.value)}}
const SEMP='Não deu para conectar. O PVP precisa de internet, da conta do Claude aberta e de um convite para este jogo feito por e-mail.';
async function ligaP(h,cod){sai();const g=GER;telaS('PVP','<p aria-live="polite">Conectando</p>');const sala=async()=>{const s=await Promise.race([Promise.resolve(window.claude?.use('room')).catch(()=>null),new Promise(ok=>setTimeout(()=>ok(null),25000))]);if(!s)return null;for(let k=0;k<3;k++)try{return[s,await s.join('sala-'+cod)]}catch(e){if(['not_permitted','not_granted','revoked'].includes(e?.code))return null;await new Promise(ok=>setTimeout(ok,900))}return null};
 for(let v=0;;v++){if(h)cod=String(1000+Math.floor(Math.random()*9000));const q=await sala();if(g!==GER){q?.[1].leave().catch(()=>{});return}if(!q)return salaP(SEMP);
  const S=SALA={sala:q[1],n:0,j:[],par:null,h,cod,s:Math.random().toString(36).slice(2,10)};const eu={v:VERP,h:h?1:0,nome:limpaNome(H.nome).replace(/[<>&"'`]/g,''),r:raca==='maga'?1:0,gl:temPlaca()?1:0,s:S.s,par:null,j:null};
  await Promise.resolve(S.sala.presence(eu)).catch(()=>{});if(SALA!==S)return;
  // sala criada em cima de outra que já existe: troca o código
  if(h){await ate(()=>0,1500);if(SALA!==S)return;if(outros().some(p=>p.presence.h===1)&&v<5){largaSala();continue}}
  return espera(S)}}
const outros=()=>SALA?SALA.sala.peers().filter(p=>!p.sameTab&&p.kind!=='agent'&&p.presence.v===VERP):[],euP=()=>SALA.sala.peers().find(p=>p.sameTab)?.peer;
async function espera(S){const h=S.h,g=GER;telaS(h?'Sua sala':'Entrando',h?`<p>Passe este código para a outra pessoa:</p><p class="cod">${S.cod}</p><p>Ela abre o jogo, toca em PVP e escreve o código. Deixe esta tela aberta.</p><p class="aviso" aria-live="polite">Esperando a outra pessoa entrar</p>`:`<p aria-live="polite">Procurando a sala ${S.cod}</p>`);
 const t0=Date.now();let par=null;while(SALA===S&&g===GER){const l=outros(),me=euP();if(h){par=l.find(p=>p.peer===S.par);if(!par){par=l.find(p=>p.presence.h===0&&!p.presence.par)||l.find(p=>p.presence.h===0&&p.presence.par===me);if(par){S.par=par.peer;S.sala.presence({par:S.par}).catch(()=>{})}}if(par&&me&&par.presence.par===me)break}
  else{par=l.find(p=>p.presence.h===1);if(par&&par.presence.par===me&&me){S.par=par.peer;S.sala.presence({par:S.par}).catch(()=>{});break}if(par?.presence.par&&par.presence.par!==me&&l.some(p=>p.peer===par.presence.par))return salaP('Essa sala já está com duas pessoas.');if(!par&&Date.now()-t0>12000)return salaP('Não achei essa sala. Confira o código e veja se a outra pessoa está com a tela aberta.')}
  await T(120)}
 if(SALA!==S||g!==GER)return;const o=par.presence;S.o={nome:limpaNome(o.nome).replace(/[<>&"'`]/g,'')||'Outro mago',maga:o.r===1,gl:o.gl===1&&temPlaca()};S.jogo=0;S.sem=h?S.s+String(o.s).slice(0,12):String(o.s).slice(0,12)+S.s;comecaP()}
async function comecaP(){const S=SALA,pv={s:S.sem+'.'+S.jogo++,h:S.h,...S.o};if(!await abreArena({luta:misto(pv.s)%3,fig:pv.maga?10:9,riv:{nome:pv.nome,n:1},pv}))return;E.ele.ia=null;vidas();msg(`<b>${pv.nome} entrou na partida</b>Os dados, as cartas e a sorte são iguais para os dois.`);await troca('comeca');rodada()}
function fimP(g,mon){if(g){H.v=vit(H.v)+1;guardaH()}const n=riv().nome;setTimeout(()=>{app.insertAdjacentHTML('beforeend',`<div class="fim" role="dialog" aria-label="Fim da partida"><h1>${g?'Vitória':`${n} venceu`}</h1><p>${titulo(E.eu)}, em ${E.rod} rodadas. ${mon?(g?`${n} caiu na luta com o monstro.`:`Você caiu na luta com o monstro.`):g?`Sobraram ${E.eu.vida} de vida.`:`Faltavam ${E.ele.vida} de vida.`}</p><button class="go" id="outra">Jogar de novo</button><button class="leve" data-a="pvp">Sair da sala</button></div>`);const b=$('outra');b.focus();b.onclick=async()=>{b.disabled=true;b.textContent=`Esperando ${n}`;const S=SALA;await troca('outra');if(SALA===S)comecaP()}},calmo?0:950)}
const FICA=/ele pode dar|Ele revida|[Aa]gora ele ataca|Ele não tem fraqueza|golpe dele pega|nível nele|dele, vira|Ele fica com você|Ele já vem|Ele toma|contra ele vem|para o dele: ferida|sem ele\b/g,ELA=[[/\b([Ee])le\b/g,'$1la'],[/\b([DdNn])ele\b/g,'$1ela'],[/\bO outro mago\b/g,'A outra maga'],[/\b([dn]?)o outro mago\b/g,'$1a outra maga'],[/\bao outro mago\b/g,'à outra maga']];
const paraEla=s=>{const g=[];s=s.replace(FICA,m=>{g.push(m);return'\u0001'});for(const[a,b]of ELA)s=s.replace(a,b);return s.replace(/\u0001/g,()=>g.shift())};
let VEELA=null;function olhaEla(){if(VEELA)return;const f=n=>{if(n.nodeType===3){const a=n.data,b=paraEla(a);if(a!==b)n.data=b}else if(n.nodeType===1){const w=document.createTreeWalker(n,4);for(let x;x=w.nextNode();)f(x)}};VEELA=new MutationObserver(l=>{if(!PV?.maga)return;for(const m of l)if(m.type==='characterData')f(m.target);else m.addedNodes.forEach(f)});VEELA.observe(document.body,{childList:true,subtree:true,characterData:true})}
