D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"v0:6,v1:1.5}","v0:7,v1:2}");r=s(r,"v0:9,v1:2.2}","v0:8,v1:4}");r=s(r,"v0:14,v1:3.5}","v0:11,v1:6.5}")
open(D+'regras.js','w').write(r)
t=open(D+'index.html').read()
t=s(t,"const selo=e=>`","const RAIO='<svg viewBox=\"0 0 24 24\" fill=\"currentColor\" aria-hidden=\"true\"><path d=\"M14 1L4 14h6l-2 9 11-14h-7z\"/></svg>',selo=e=>e===4?`<span class=\"selo e4\">${RAIO}<span>Carga</span></span>`:`")
t=s(t,".e3{color:var(--e3)}",".e3{color:var(--e3)}.e4{color:#ffe45c}")
# etiquetas
t=s(t,"m.pecas?`<span>","m.cargas?`<span class=\"e4\">${m.cargas} de ${M.MAXC} cargas</span>`:'',m.pecas?`<span>")
t=s(t,"`cura ${c.cura} de vida`","`guarde e cure ${c.cura} na luta`")
# colunas + botões extras
t=s(t,"${E.bon?`<span class=\"mais\">+${E.bon}</span>`:''}</div>`;","${E.bon?`<span class=\"mais\">+${E.bon}</span>`:''}${E.solta===i?`<span class=\"mais raio\">+${E.forcaC}</span>`:''}${E.fase==='revela'&&E.soltaEle===i&&E.vez>=i?`<span class=\"mais raio r\">ele +${E.forcaE}</span>`:''}</div>`;")
t=s(t,"${es&&E.sel>=0?E.dados[E.sel]+E.bon+M.forca(E.eu,e):''}</b></button>`).join('')}</div>`}`}","${es&&E.sel>=0?E.dados[E.sel]+E.bon+M.forca(E.eu,e)+(E.solta===E.sel?E.forcaC:0):''}</b></button>`).join('')}</div>${extras(es)}`}`}\nfunction extras(es){if(E.final)return'';const X=E.eu,n=E.meu.filter(e=>e===4).length,tem=X.cargas+n,p=X.pocoes[0],pt=k=>[0,1,2].map(i=>`<i class=\"${i<k?'on':''}\"></i>`).join('');return `<div class=\"extra\"><button data-c=\"4\" ${es&&E.sel>=0&&tem<M.MAXC&&E.solta!==E.sel?'':'disabled'}>${RAIO}<span>Carregar<small>pula este ataque</small></span></button><button data-c=\"solta\" aria-pressed=\"${E.solta>=0}\" ${es&&X.cargas&&(E.solta>=0||E.sel>=0)?'':'disabled'}><em>${pt(X.cargas)}</em><span>${E.solta>=0?'Guardar':`Soltar +${X.cargas*M.CARGA}`}<small>${E.solta>=0?'não soltar':'neste ataque'}</small></span></button><button data-c=\"pocao\" ${es&&p&&X.vida<X.max?'':'disabled'}>${POCAO}<span>${p?`Beber +${p}`:'Poção'}<small>${p?`você tem ${X.pocoes.length}`:'nenhuma'}</small></span></button></div>`}")
t=s(t,"', '+M.NOME[E.meu[i]]}\"","', '+(M.NOME[E.meu[i]]||'carregar')}\"")
t=s(t,".vm{position",".extra{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;margin-top:8px}.extra button{border:2px solid #ffe45c;background:#06181e;color:#ffe45c;border-radius:10px;display:flex;align-items:center;justify-content:center;gap:5px;min-height:46px;padding:3px 4px 1px;text-align:left;cursor:pointer;touch-action:manipulation}.extra button:last-child{border-color:#7dffa8;color:#7dffa8}.extra button:disabled{opacity:.38;cursor:default}.extra button[aria-pressed=true]{background:#ffe45c;color:#06181e}.extra svg{width:17px;height:17px;flex:none}.extra span{font:700 19px/.95 Teko,sans-serif;white-space:nowrap}.extra small{display:block;font:600 11.5px/1.1 Barlow,sans-serif}.extra em{display:grid;gap:2px}.extra em i{width:9px;height:7px;border-radius:2px;border:1px solid currentColor}.extra em i.on{background:currentColor}.mais.raio{right:auto;left:-14px;background:#ffe45c}.mais.r{top:auto;bottom:-4px}@media(max-height:660px){.tres+.magias .mag,.magias:has(+.extra) .mag{min-height:50px;padding-block:2px 0}.magias:has(+.extra){gap:6px;margin-top:4px}.extra{margin-top:6px}.extra button{min-height:40px}}.vm{position")
# cliques
t=s(t," if(E.fase==='escolhe'&&(b.dataset.e",""" if(E.fase==='escolhe'&&b.dataset.c){const c=b.dataset.c;if(c==='4'){E.meu[E.sel]=4;E.sel=E.meu.indexOf(null);toca('toque')}else if(c==='solta'){E.solta=E.solta>=0?-1:E.sel;E.forcaC=E.eu.cargas*M.CARGA;toca(E.solta>=0?'v1':'toque')}else{const g=M.bebe(E.eu),[x,y]=ponto('eu');toca('bom');onda(x,y,'#7dffa8',90);numero(x,y-10,'+'+g,'#7dffa8');vidas();if(E.mon)$('est').innerHTML=''}colunas();botao();return}
 if(E.fase==='escolhe'&&(b.dataset.e""")
t=s(t,"E.sel=+b.dataset.d;E.meu[E.sel]=null}","E.sel=+b.dataset.d;E.meu[E.sel]=null;if(E.solta===E.sel)E.solta=-1}")
# duelo
t=s(t,"const antes=[A.vida,B.vida];","const antes=[A.vida,B.vida];")
bebe="{const g=M.bebeSo(E.ele);if(g){vidas();const[x,y]=ponto('ele');toca('bom');onda(x,y,'#7dffa8',90);numero(x,y-10,'+'+g,'#7dffa8')}}"
t=s(t,"async function rola(){","async function rola(){E.solta=E.soltaEle=-1;"+bebe)
t=s(t,"E.meu[h],E.ele,M.visto(E.eu))}E.hist.push(...E.meu);","E.meu[h]===4?E.dele[h]:E.meu[h],E.ele,M.visto(E.eu))}E.hist.push(...E.meu.filter(e=>e<4));if(!E.final){const z=M.especial(E.ele,E.eu,E.dados.map(v=>v+E.bon),E.dele,null,E.rod,riv().n);if(E.visto>=0&&z.m[E.visto]===4)z.m[E.visto]=E.dele[E.visto];E.dele=z.m;E.soltaEle=z.s;E.forcaE=E.ele.cargas*M.CARGA}")
t=s(t,"const r=M.aplica(v,a,b,E.eu,E.ele);","const ca=E.solta===i?M.gasta(E.eu):0,cb=E.soltaEle===i?M.gasta(E.ele):0;if(ca)await solto('eu',ca);if(cb)await solto('ele',cb);const r=M.aplica(v,a,b,E.eu,E.ele,ca,cb);")
t=s(t,"Math.min(df,v+M.forca(E[q],e)-1)","Math.min(df,v+(eu?ca:cb)+M.forca(E[q],e)-1)")
t=s(t,"  else{msg(`<b>${a===b?","""  else if(a===4||b===4){msg(`<b>${a===4&&b===4?'Os dois carregam':a===4?'Você carrega':'Ele carrega'}</b>${a===4&&b===4?'':a===4?'Pulou o ataque e leva metade do dano dele.':'Ele pulou o ataque e leva metade do seu dano.'}`);await Promise.all([a===4?carga('eu'):voa(a,'eu',1,r.ele),b===4?carga('ele'):voa(b,'ele',1,r.eu)]);if(r.eu)await fere('eu',r.eu,b);if(r.ele)await fere('ele',r.ele,a);await T(450)}
  else{msg(`<b>${a===b?""")
t=s(t,"  if(!E.eu.vida||!E.ele.vida)break}","  if(!E.eu.vida||!E.ele.vida)break}M.guarda(E.eu,E.meu);M.guarda(E.ele,E.dele);vidas();")
t=s(t,"async function revela(){","""const carga=async q=>{const[x,y]=ponto('orbe-'+q);toca('v2');onda(x,y,'#ffe45c',80);faisca(x,y,'#ffe45c',26,6);numero(x,y-40,'+1 carga','#ffe45c',1);await T(420)};
const solto=async(q,c)=>{const[x,y]=ponto('orbe-'+q);msg(`<b class="e4">${q==='eu'?'Você soltou':'Ele soltou'} o ataque carregado: +${c}</b>`);toca('v1');for(const k of[70,120,170]){onda(x,y,'#ffe45c',k);faisca(x,y,'#ffe45c',22,12)}treme(1);if(!E.mon)vidas();await T(560)};
async function revela(){""")
# monstros
t=s(t,"async function caca(){const[e1,e2]","async function caca(){"+bebe+"E.solta=E.soltaEle=-1;const[e1,e2]")
t=s(t,"r=M.caca(E.dados[i],e,el,X,f),ven","sc=E.solta===i&&X.cargas?M.gasta(X):0,r=M.caca(E.dados[i],e,el,X,f,sc,M.teto(mo)),fz=E.fez,ven")
t=s(t,"ven=el===(e+1)%4,per=el===(e+3)%4;E.vez=i;colunas();botao();await T(rapido?120:260);","ven=e<4&&el===(e+1)%4,per=e<4&&el===(e+3)%4;fz.push(e);E.vez=i;colunas();botao();await T(rapido?120:260);if(sc)await solto(q,sc);")
i=t.index("  await voa(e,q,1,r.dano/2,'mon');const[x,y]=ponto('mon'),g=$('mon');");j=t.index("treme(r.dano>14);await T(130);g.style.filter='';",i)
bl=t[i:j];corpo=bl.replace("await voa(e,q,1,r.dano/2,'mon');const[x,y]=ponto('mon'),g=$('mon');","await voa(e,q,1,r.dano/2,'mon');")
t=t[:i]+"  const[x,y]=ponto('mon'),g=$('mon');if(e===4){if(!rapido)msg('<b>Você carrega</b>Pulou o ataque. Agora ele ataca.');await carga(q)}else{"+corpo.strip()+t[j:].replace("g.style.filter='';","g.style.filter=''}",1)
t=s(t,"if(!rapido)msg(`<b>${ven?`${M.NOME[e]} vence ${M.NOME[el]}: dano dobrado`","if(!rapido&&e<4)msg(`<b>${r.dano===M.teto(mo)?'Couro duro: só metade da vida por golpe':ven?`${M.NOME[e]} vence ${M.NOME[el]}: dano dobrado`")
t=s(t,"E.fase='revela';for(let i=0;i<3;i++)if(await golpe(i))break;","E.fase='revela';E.fez=[];for(let i=0;i<3;i++)if(await golpe(i))break;M.guarda(E.eu,E.fez);")
t=s(t,"E.meu=M.cacador(E.dados,E.ele,m2,riv().n);","{const z=M.especial(E.ele,E.eu,E.dados,M.cacador(E.dados,E.ele,m2,riv().n),m2,E.rod,riv().n);E.meu=z.m;E.solta=z.s;E.forcaC=E.ele.cargas*M.CARGA;E.fez=[]}")
t=s(t,"for(let i=0;i<3;i++)if(await golpe(i,true))break;","for(let i=0;i<3;i++)if(await golpe(i,true))break;M.guarda(E.ele,E.fez);E.solta=-1;")
t=s(t,"k===null?'Só ganha tudo se derrotar em três magias.'","k===null?(E.eu.cargas?`Você tem ${E.eu.cargas} ${E.eu.cargas>1?'cargas':'carga'}: +${E.eu.cargas*M.CARGA} de dano.`:'Só ganha tudo se derrotar em três magias.'):k===2?'O Dragão perde no máximo metade da vida por golpe.'")
# explicação
t=s(t,"Caem três dados, iguais para os dois. Ponha uma magia em cada, ou a mesma em todos. Dano: dado mais cristais de ataque.","Três dados, iguais para os dois. Em cada um, lance uma magia ou pule para carregar. Até 3 cargas, +${M.CARGA} de dano cada, soltas num golpe só.")
t=s(t,"poção que cura 12 ou luneta","poção de 12 ou luneta");t=s(t,"ou poção que cura 26","ou poção de 26, para beber na luta")
open(D+'index.html','w').write(t)
q=open(S+'mm.js').read()
q=s(q,"  const mon=(await p.textContent('#passos'))","  if(await p.$('[data-c=solta]:not([disabled])')&&Math.random()<.5){await p.click('[data-c=solta]');ev.soltou=(ev.soltou||0)+1;await foto('solta')}if(await p.$('[data-c=pocao]:not([disabled])')){await p.click('[data-c=pocao]');ev.bebeu=(ev.bebeu||0)+1}\n  const mon=(await p.textContent('#passos'))")
esc="if(Math.random()<.3&&await p.$('[data-c=\"4\"]:not([disabled])')){await p.click('[data-c=\"4\"]');ev.carregou=(ev.carregou||0)+1;continue}"
q=s(q,"if(i===1)await foto('mon');","if(i===1)await foto('mon');"+esc)
q=s(q,"for(let i=0;i<n;i++)await p.click(`[data-e=\"${ig?r:(r+i)%4}\"]`);","for(let i=0;i<n;i++){"+esc+"await p.click(`[data-e=\"${ig?r:(r+i)%4}\"]`)}")
open(S+'mm.js','w').write(q)
f=open(S+'f.js').read()
f=s(f,"await p.waitForSelector('.niv');","await p.waitForSelector('.niv');await p.evaluate(()=>0);")
f=s(f,"E.prox=[${e},${(e+1)%4}];`","E.prox=[${e},${(e+1)%4}];E.eu.cargas=2;E.ele.cargas=3;E.eu.pocoes=[12,26];E.eu.vida=40;`")
f=s(f,"await p.click('[data-e=\"0\"]');await p.waitForTimeout(900);","await p.click('[data-c=\"4\"]');await p.click('[data-c=solta]');await p.waitForTimeout(900);")
open(S+'f.js','w').write(f)
g=open(S+'montagem.py').read();i=g.index("('n.png'");j=g.index("):\n",i)
open(S+'montagem.py','w').write(g[:i]+"('n.png',['g360a','g360b','c0a','c2a','c2n']),('n2.png',['c0b1','c0b5','c0b10','c0b12','jSsolta','jQdados','jSdados'])"+g[j:]);print('ok')
