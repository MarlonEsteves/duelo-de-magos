F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
# estilo: botão vermelho e etiqueta no dado
i=t.index('</style>');t=t[:i]+'.extra button.sang{border-color:#ff6b52;color:#ff9a86}.extra button.sang[aria-pressed=true]{background:#ff6b52;color:#1c0503}.mais.sang{top:auto;bottom:-4px;background:#ff6b52;color:#1c0503}.mais.sang.r{right:auto;left:50%;transform:translateX(-50%);bottom:-14px;white-space:nowrap}\n'+'.extra:has(.sang) .ico{display:none!important}@media (orientation:landscape) and (max-height:500px){.extra:has(.sang)>button{min-height:40px!important;padding-block:2px 0!important}.extra:has(.sang) small{font-size:10.5px!important}.extra:has(.sang) span{font-size:16px!important}.extra:has(.sang){margin-top:4px!important}}\n'+t[i:]
# botão, só para o Feiticeiro e só no duelo
r('</small></span></button><button data-c="pocao"',"</small></span></button>${X.cam==='feiticeiro'&&!E.mon&&!E.tut?`<button class=\"sang\" data-c=\"sac\" aria-pressed=\"${E.sac>=0}\" ${es&&(E.sac>=0||M.podeSac(X)&&(E.sel>=0||E.meu.some(e=>e<4)))?'':'disabled'}><span>${E.sac>=0?'Desistir':'Sacrificar'}<small>${E.sac>=0?'não gastar':`−${M.custoSac(X)}, +${M.forcaSac(X)}`}</small></span></button>`:''}<button data-c=\"pocao\"")
# etiquetas nos dados
r("${E.fase==='revela'&&E.soltaEle===i&&E.vez>=i?`<span class=\"mais raio r\">","${E.sac===i&&!E.mon?`<span class=\"mais sang\">+${M.forcaSac(E.eu)}</span>`:''}${E.fase==='revela'&&!E.mon&&E.sacEle===i&&E.vez>=i?`<span class=\"mais sang r\">ele +${M.forcaSac(E.ele)}</span>`:''}${E.fase==='revela'&&E.soltaEle===i&&E.vez>=i?`<span class=\"mais raio r\">")
# escolher e desfazer
r("async function rola(){E.solta=E.soltaEle=-1;","async function rola(){E.solta=E.soltaEle=E.sac=E.sacEle=-1;")
r("E.meu[E.sel]=4;E.sel=E.meu.indexOf(null);toca('toque')}else if(c==='solta')","E.meu[E.sel]=4;if(E.sac===E.sel)E.sac=-1;E.sel=E.meu.indexOf(null);toca('toque')}else if(c==='sac'){E.sac=E.sac>=0?-1:E.sel>=0?E.sel:E.dados.reduce((m,v,i)=>E.meu[i]<4&&(m<0||v>E.dados[m])?i:m,-1);if(E.sac>=0)msg(`<b style=\"color:#ff9a86\">Sacrificar neste dado</b>Você perde ${M.custoSac(E.eu)} de vida e o golpe tira ${M.forcaSac(E.eu)} a mais, sem o manto segurar.`);else msg('');toca(E.sac>=0?'v1':'toque')}else if(c==='solta')")
r("if(E.solta===E.sel)E.solta=-1}else{E.meu","if(E.solta===E.sel)E.solta=-1;if(E.sac===E.sel)E.sac=-1}else{E.meu")
# o computador decide sem ver a escolha do jogador
r("E.dele=z.m;E.soltaEle=z.s;E.forcaE=","E.dele=z.m;E.sacEle=M.sacSo(E.ele,E.eu,E.dados.map(v=>v+E.bon),z.m,riv().n);E.soltaEle=z.s;E.forcaE=")
# na hora do golpe
r("const r=M.aplica(v,a,b,E.eu,E.ele,ca,cb);","if(E.sac===i&&a<4)await sacrificio('eu');if(E.sacEle===i&&b<4)await sacrificio('ele');const r=M.aplica(v,a,b,E.eu,E.ele,ca,cb);")
r("async function segunda(q){","async function sacrificio(q){const c=M.sacrifica(E[q]);if(!c)return;const[x,y]=ponto(q);vidas();msg(`<b style=\"color:#ff9a86\">${q==='eu'?'Você sacrificou':'Ele sacrificou'} ${c} de vida</b>O golpe sai com +${E[q].sacF}.`);toca('b1');for(const z of[60,95,130])onda(x,y,'#ff4a35',z);faisca(x,y,'#ff4a35',34,8);numero(x,y-20,'−'+c,'#ff6b52');await T(720)}\nasync function segunda(q){")
r("eu?ca:cb)}. Ele perde","eu?ca:cb)}${r['sac_'+o]?` + ${r['sac_'+o]} do sacrifício`:''}. Ele perde")
r("com ${M.FEIV} de vida a menos.`","com ${M.FEIV} de vida a menos. Uma vez por rodada, pode gastar vida para um golpe bem mais forte.`")
open(F,'w').write(t)
