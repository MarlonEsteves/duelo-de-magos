# raios das cargas fora de trás da bag, contador de rodada e saída da partida
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
SOM='<button class="som" data-a="som" aria-label="Ajustar o som"></button><button class="bagb eu"'
r(SOM,SOM.replace('<button class="bagb eu"','<button class="rdb" data-sai="abre" aria-label="Sair da partida"></button><button class="bagb eu"'))
r("function vidas(){requestAnimationFrame(escudos);","function vidas(){requestAnimationFrame(escudos);pintaRod();")
r("const pintaSom=()=>{","""// a rodada em que a partida está; tocar ali abre a saída
const pintaRod=()=>{const b=app.querySelector('.rdb');if(!b)return;const n=E.tut?0:E.rod||0,h=`${n?`<b>Rodada ${n}</b>`:''}<i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 4H5v16h5M10 12h10M16 8l4 4-4 4"/></svg></i>`;if(b.dataset.n!==''+n){b.dataset.n=n;b.innerHTML=h;b.setAttribute('aria-label',`${n?`Rodada ${n}. `:''}Sair da partida`)}};
function perguntaSai(){if(document.querySelector('.fim'))return;document.querySelector('#sai')?.remove();const d=document.createElement('div');d.id='sai';const al=!!E.tut,tx=E.inv?'A invasão acaba aqui e conta como a sua tentativa de hoje.':al?'Você pode refazer a aula quando quiser, do começo.':E.fs!=null?`A fase não conta como vencida. O que você ganhou até aqui fica com você, menos o ouro.`:PV?`A partida acaba para você e para ${esc3(riv().nome)}, sem vencedor.`:'A partida acaba e não fica guardada.';
 d.innerHTML=`<div role="dialog" aria-label="Sair da partida"><h2>${al?'Sair da aula?':'Sair da partida?'}</h2><p>${tx}</p><div class="pebag"><button class="go2" data-sai="nao">Continuar</button><button class="go2 atv" data-sai="sim">Sair</button></div></div>`;app.append(d);d.querySelector('.go2').focus()}
// a saída responde sempre, até no meio de um ataque ou de uma fala da aula
for(const n of['pointerdown','click'])app.addEventListener(n,ev=>{const b=ev.target.closest('[data-sai]');if(!b&&!ev.target.closest('#sai'))return;ev.stopImmediatePropagation();if(n!=='click')return;ev.preventDefault();if(!b)return;toca('toque');const q=b.dataset.sai;if(q==='abre')return perguntaSai();document.querySelector('#sai')?.remove();if(q==='sim')E.inv?ranking():E.fs!=null?mapa(E.fs):PV?salaP():livre()},true);
const pintaSom=()=>{""")
r("document.querySelector('#bolsa')?.remove()}\nconst ate","document.querySelector('#bolsa')?.remove();document.querySelector('#sai')?.remove()}\nconst ate")
# a partida acabou enquanto a pergunta estava aberta
r("function fim(g,mon){E.fase='fim';","function fim(g,mon){document.querySelector('#sai')?.remove();E.fase='fim';")
r("function fimH(g,quem,como){","function fimH(g,quem,como){document.querySelector('#sai')?.remove();")
i=t.index('</style>');t=t[:i]+""".vida.eu .lin.ap{padding-left:46px}.vida.ele .lin.ap{padding-right:46px}.cg{background:#06181ed0;border-radius:9px;padding:2px 8px 2px 5px}.cg svg{width:21px;height:21px}
.rdb{position:absolute;left:50%;top:80px;transform:translateX(-50%);z-index:4;min-height:44px;min-width:44px;border:0;background:none;padding:0;color:var(--osso);cursor:pointer;touch-action:manipulation;display:flex;align-items:center;justify-content:center;gap:0;font:700 17px/1 Teko,sans-serif;white-space:nowrap}.rdb b{background:#06181ed0;border-radius:9px 0 0 9px;padding:5px 3px 3px 9px;height:26px;box-sizing:border-box}.rdb i{background:#06181ed0;height:26px;display:grid;place-items:center;padding:0 8px 0 4px;border-radius:0 9px 9px 0;color:#ffd98f}.rdb i:first-child{border-radius:9px;padding:0 7px}.rdb svg{width:17px;height:17px}.prova .rdb{display:none}
#sai{position:absolute;inset:0;z-index:60;background:#06181ed9;display:grid;place-content:center;padding:14px}#sai>div{background:#4a2d17;border:4px solid #b88a3a;border-radius:20px;padding:18px 14px 14px;display:grid;gap:12px;width:min(88vw,420px);box-sizing:border-box;text-align:center}#sai h2{margin:0;color:#ffd663;font:700 30px/1 Teko,sans-serif}#sai p{margin:0;font:500 17px/1.35 Barlow,sans-serif}#sai .pebag{display:flex;gap:10px}#sai .go2{flex:1}#sai .atv{background:linear-gradient(#ffb59b,#d9623f);color:#2a0d05;box-shadow:inset 0 2px 0 #ffe0d4,inset 0 -5px 0 #a33d20,0 3px 0 #0007}
"""+t[i:]
open(F,'w').write(t)
