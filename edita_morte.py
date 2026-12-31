D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"o computador continua (true) ou foge. Com 1 de vida, a fuga é obrigatória","o computador continua (true) ou foge. Fugir é sempre decisão do mago, nunca obrigatório")
r=s(r," segue(X,mo,n,"," // o próximo golpe pode matar? (só se este ataque não derrubar o monstro antes)\n risco(v,e,X,mo,c=0){const r=this.caca(v,e,mo.el,X,mo.dano+6,c);return r.dano<mo.vida&&r.leva>=X.vida},\n segue(X,mo,n,")
open(D+'regras.js','w').write(r)
t=open(D+'index.html').read()
t=s(t,"p=Math.min(r.leva,X.vida-1)","p=Math.min(r.leva,X.vida)")
t=s(t,"return X.vida<=1};","return X.vida<=0};")
i=t.index(" const ataca=async");j=t.index("\n",i)
t=t[:i]+""" // continuar ou fugir: a decisão é sempre de quem joga
 const decide=async(mo,tit,det,cont)=>{E.fase='carta';$('cols').className='';$('cols').innerHTML=`<div class="fuga"><button data-p="s"><strong>Continuar</strong><small>${cont}</small></button><button data-p="f"><strong>Fugir</strong><small>leva só ${M.premio(mo).ouro} de ouro</small></button></div>`;msg(`<b>${tit}</b>${det}`);go('Continuar ou fugir?',false);const v=await escolhe();E.fase='revela';colunas();botao();return v==='s'};
 // devolve true se o mago fugiu no meio
 const ataca=async rapido=>{const mo=E.mon,X=E[mo.q];let i=0,fugiu=false;for(;i<3;i++){const e=E.meu[i];if(M.risco(E.dados[i],e,X,mo,E.solta===i?M.carga(X,e):0)&&(rapido||!await decide(mo,'O próximo golpe pode matar você',`Você tem ${X.vida} de vida. O ${mo.nome} ainda tem ${mo.vida}.`,'arriscar a vida'))){fugiu=true;break}if(await golpe(i,rapido)){i++;break}}M.guarda(X,mo.vida>0?E.meu.slice(0,i):E.meu,E.dados);E.solta=-1;vidas();$('est').innerHTML='';return fugiu};"""+t[j:]
i=t.index("E.fase='revela';await ataca();if(m1");j=t.index("  leva(++n);E.fase='rola'",i)
t=t[:i]+"""E.fase='revela';const fg=await ataca();if(m1.vida<=0||E.eu.vida<=0||fg)break;
  if(!await decide(m1,`O ${m1.nome} ainda tem ${m1.vida} de vida`,`Você tem ${E.eu.vida}. Cada golpe dele tem força ${m1.dano+1} a ${m1.dano+6}.`,'mais três ataques'))break;
"""+t[j:]
t=s(t,"E.fase='revela';msg(`<b>${m1.vida<=0?`O ${m1.nome} caiu`:E.eu.vida<=1?`Você ficou com 1 de vida e fugiu`:","if(E.eu.vida<=0){E.mon=null;pinta();vidas();fim(false,`O ${m1.nome}`);return true}\n E.fase='revela';E.vez=-1;botao();msg(`<b>${m1.vida<=0?`O ${m1.nome} caiu`:")
t=s(t,"await ataca(true);if(m2.vida<=0)break;if(!M.segue","const fg=await ataca(true);if(m2.vida<=0)break;if(fg||!M.segue")
t=s(t,"if(M.temMonstro(E.rod))await caca();","if(M.temMonstro(E.rod)&&await caca())return;")
t=s(t,"function fim(g){","function fim(g,mon){")
t=s(t,"`<h1>${riv().nome} venceu</h1>`","`<h1>${mon||riv().nome} venceu</h1>`")
t=s(t,"`Faltavam ${E.ele.vida} de vida dele.`","`${mon?'O outro mago ainda tinha':'Faltavam'} ${E.ele.vida} de vida${mon?'':' dele'}.`")
t=s(t,"A luta vai até ele cair ou você fugir. Derrotar","A luta vai até um dos dois cair ou você fugir. Derrotar")
t=s(t,"'A luta vai até ele cair ou você fugir.'","'A luta vai até um dos dois cair ou você fugir.'")
open(D+'index.html','w').write(t)
m=open(S+'mk.js').read()
m=s(m,"let i=0;for(;i<3;i++){const r=M.caca(","let i=0,fg=0;for(;i<3;i++){if(M.risco(v[i],z.m[i],X,mo,z.s===i?M.carga(X,z.m[i]):0)){fg=1;S.fg=(S.fg||0)+1;break}const r=M.caca(")
m=s(m,"X.vida=Math.max(1,X.vida-r.leva);if(X.vida<=1)break}M.guarda(X,mo.vida>0?z.m.slice(0,i+1):z.m,v);if(mo.vida<=0||X.vida<=1)break;","X.vida-=r.leva;if(X.vida<=0)throw Error('morreu')}M.guarda(X,mo.vida>0?z.m.slice(0,i):z.m,v);if(mo.vida<=0||fg)break;")
open(S+'mk.js','w').write(m)
i=m.index("for(const[e,q]of[[");k=m.index("){S.R=S.g=0",i)
open(S+'me.js','w').write(m[:i]+"for(const[e,q]of[process.argv[4].split(',')]"+m[k:].replace("[0,1,2].map(L=>","[2].map(L=>"))
u=open(S+'u.js').read()
u=s(u,"['c',360,600,9,'s'],['d',390,700,1,'s']","['c',360,600,9,'s'],['d',390,700,9,'f']")
u=s(u,"if(!await p.$('.fuga'))break;if(!k)","if(!await p.$('.fuga'))break;if(!k||V<75)")
u=s(u,"for(let i=0;i<3;i++)await p.click(`[data-e=\"${V===75?0:1}\"]`);await p.click('.go');","for(let i=0;i<3;i++)await p.click(`[data-e=\"${V===75?0:1}\"]`);await p.click('.go');if(V<75){for(;;){await p.waitForSelector('.fuga,.fim');if(await p.$('.fim')){log.push(await p.textContent('.fim'));await p.waitForTimeout(400);await p.screenshot({path:'uc3.png'});await p.click('.fim .go');await p.waitForSelector('.niv,.mercado,.mons');log.push('recomeça ok');return console.log(n,JSON.stringify(log))}log.push(await p.textContent('#msg'));await p.screenshot({path:'u'+n+'1.png'});await p.click(`[data-p=${op}]`);if(op==='f')break;await p.waitForFunction(()=>!document.querySelector('.fuga'))}if(op==='f'){await p.waitForFunction(()=>/fugiu/.test(document.querySelector('#msg').textContent));break}}")
open(S+'u.js','w').write(u)
q=open(S+'mm.js').read()
q=s(q,"await p.waitForFunction(()=>document.querySelector('.fuga')||document.querySelector('.go').textContent==='Ir ao mercado'","await p.waitForFunction(()=>document.querySelector('.fim')||document.querySelector('.fuga')||document.querySelector('.go').textContent==='Ir ao mercado'")
q=s(q,"if(await p.$('.fuga')){await foto('fuga');","if(await p.$('.fim')){ev.morreuNoMonstro=(ev.morreuNoMonstro||0)+1;continue}while(await p.$('.fuga')){await foto('fuga');")
q=s(q,"if(c){await p.waitForSelector('.mag:not([disabled])');continue}await p.waitForFunction(()=>document.querySelector('.go').textContent==='Ir ao mercado',null,{timeout:40000})}","await p.waitForFunction(()=>!document.querySelector('.fuga'));await p.waitForFunction(()=>document.querySelector('.fim')||document.querySelector('.fuga')||document.querySelector('.mag:not([disabled])')||document.querySelector('.go').textContent==='Ir ao mercado',null,{timeout:40000})}if(await p.$('.fim')||await p.$('.mag:not([disabled])'))continue;")
open(S+'mm.js','w').write(q);print('ok')
