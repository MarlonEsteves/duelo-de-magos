D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"VIDA:90","VIDA:150");r=s(r,"NPECAS:16","NPECAS:32");r=s(r,"NESC:16","NESC:20")
r=s(r,"Math.max(0,rod-12)*2","Math.max(0,rod-18)*2");r=s(r,"da rodada 13 em diante","da rodada 19 em diante")
t=open(D+'index.html').read()
t=s(t,"function colunas(){","""// resultado embaixo de cada dado: fica na tela até a rodada acabar
const placar=x=>x?`<div class="res ${x[0]}"><strong>${x[1]}</strong>${x[2].map(y=>`<small>${y}</small>`).join('')}</div>`:'<div class="res"></div>';
const danos=(ele,eu)=>[ele&&`ele −${ele}`,eu&&`você −${eu}`].filter(Boolean);
function colunas(){""")
t=s(t,"${col(v,i)}<div class=\"linha\">${selo(E.meu[i])}</div></div>`","${col(v,i)}<div class=\"linha\">${selo(E.meu[i])}</div>${placar(E.res?.[i])}</div>`")
t=s(t,"async function revela(){E.fase='revela';","async function revela(){E.fase='revela';E.res=[];const soma=[0,0];")
t=s(t,"msg(`<b>${cap(ACAO[e](meu(e,q),meu(eu?b:a,o)))}</b>${df&&","msg(`<b>${eu?'Você venceu':'Ele venceu'}: ${M.NOME[e]} vence ${M.NOME[eu?b:a]}</b>${eu?'Ele perde':'Você perde'} ${d}. ${df&&")
t=s(t,"`${M.NOME[a]} e ${M.NOME[b]}`}: ninguém vence</b>`)","`${M.NOME[a]} e ${M.NOME[b]}`}: ninguém vence</b>Os dois levam metade: ele perde ${r.ele}, você perde ${r.eu}.`)")
i=t.index("  if(!E.eu.vida||!E.ele.vida)break}{const vs=")
t=t[:i]+"""  {const x=r.ele+r.volta.ele,y=r.eu+r.volta.eu,d=danos(x,y);soma[0]+=x;soma[1]+=y;E.res[i]=[...(r.bEle||r.pele?['p','Ele segurou']:r.bEu||r.peu?['g','Você segurou']:a===4&&b===4?['m','Carregaram']:a===4?['m','Carregou']:b===4?['g','Acertou']:b===(a+1)%4?['g','Venceu']:a===(b+1)%4?['p','Perdeu']:['m','Metade']),d.length?d:['sem dano']];colunas();await T(650)}
"""+t[i:]
t=s(t," await T(240);if(!E.eu.vida&&!E.ele.vida){M.desempate"," if(E.eu.vida&&E.ele.vida){E.vez=9;colunas();msg(`<b>Ele perdeu ${soma[0]}, você perdeu ${soma[1]}</b>${soma[0]>soma[1]?'Você levou a melhor nestes dados.':soma[0]<soma[1]?'Ele levou a melhor nestes dados.':'Ficou igual nestes dados.'}`);go('Continuar',true);await escolhe(false)}\n await T(240);if(!E.eu.vida&&!E.ele.vida){M.desempate")
t=s(t,"E.vez=E.solta=-1;E.meu=[null,null,null]};","E.vez=E.solta=-1;E.res=[];E.meu=[null,null,null]};")
t=s(t,"E.vez=i;colunas();botao();await T(rapido?120:260);","E.vez=i;colunas();botao();const nota=lv=>{E.res[i]=[...(e===4?['m','Carregou']:ven?['g','Venceu']:per?['p','Perdeu']:['m','Normal']),[e<4&&`monstro −${r.dano}`,lv&&`${q==='eu'?'você':'ele'} −${lv}`].filter(Boolean)];colunas();botao()};await T(rapido?120:260);")
t=s(t,"mo.vida-=r.dano;placa(mo);","mo.vida-=r.dano;placa(mo);nota(0);")
t=s(t,"X.vida-=p;F[k]+=p;","X.vida-=p;F[k]+=p;nota(p);")
t=s(t,"</style>",".res{min-height:62px;align-content:start;display:grid;justify-items:center;width:100%;padding-top:2px}.res strong{font:700 21px/1 Teko,sans-serif;border-radius:7px;padding:4px 8px 1px;color:#06181e;white-space:nowrap;margin-bottom:3px}.res small{font:700 15px/1.2 Barlow,sans-serif;white-space:nowrap}.res.g strong{background:#7dffa8}.res.p strong{background:#ff6b7d}.res.m strong{background:#ffd663}@media(max-width:375px){.res strong{font-size:19px;padding-inline:5px}.res small{font-size:14px}}\n</style>")
q=open(S+'mm.js').read()
a="await p.waitForFunction(()=>document.querySelector('.fim')||!document.querySelector('.tres')||document.querySelector('.mag'),null,{timeout:20000})}"
q=s(q,a,"await p.waitForFunction(()=>document.querySelector('.fim')||document.querySelector('.col')&&document.querySelector('.go').textContent==='Continuar'||document.querySelector('.mag:not([disabled])'),null,{timeout:25000});if(await p.$('.col')&&!await p.$('.fim')){await foto('placar');await foto('placar2',4);const z=await p.evaluate(()=>[...document.querySelectorAll('.res strong,.res small')].some(e=>e.scrollWidth>e.closest('.col').clientWidth));if(z)ev.larguraRes=(ev.larguraRes||0)+1;await cl('.go')}}")
q=s(q,"'NPECAS:16','NPECAS:40'","'NPECAS:32','NPECAS:40'");q=s(q,"'NESC:16'","'NESC:20'");q=s(q,"'VIDA:90'","'VIDA:150'")
e=open(S+'esc.js').read()
a="await p.waitForFunction(()=>EE().fase!=='escolhe'&&EE().fase!=='revela',null,{timeout:9000}).catch(()=>{});"
e=s(e,a,"await p.waitForFunction(()=>document.querySelector('.fim')||EE().fase==='revela'&&document.querySelector('.go').textContent==='Continuar',null,{timeout:9000}).catch(()=>{});const rot=await p.$$eval('.res strong',x=>x.map(y=>y.textContent));")
e=s(e,"if(r.a!==es[r.i])tot.trocado++;","if(r.a!==es[r.i])tot.trocado++;if(r.b<4&&!r.esp&&rot[r.i]){tot.rotulo=(tot.rotulo||0)+1;if(rot[r.i]!==(r.b===(r.a+1)%4?'Venceu':r.a===(r.b+1)%4?'Perdeu':'Metade'))tot.rotuloErrado=(tot.rotuloErrado||0)+1}")
open(D+'regras.js','w').write(r);open(D+'index.html','w').write(t);open(S+'mm.js','w').write(q);open(S+'esc.js','w').write(e)
