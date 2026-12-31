F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("l=>`resistência: +${M.DRU.slice(0,l+1).reduce((a,b)=>a+b)} de vida`","l=>'resistência: escapa de um golpe fatal'")
r("l=>`Joga na resistência. Ganha +${M.DRU.slice(0,l+1).reduce((a,b)=>a+b)} de vida e, uma vez por partida, o golpe fatal deixa com 1 de vida e nada mata até o fim da rodada.`","l=>'Joga na resistência. Uma vez por partida, o golpe fatal deixa com 1 de vida. Não funciona se já estiver quase sem vida.'")
r("Segunda chance do druida. Nada ${q==='eu'?'te':'o'} mata até o fim da rodada.","Segunda chance do druida, uma vez só. O próximo golpe já pode ${q==='eu'?'te matar':'matar'}.")
r("E.eu.cam?","E.eu.cam&&E.eu.cam!=='druida'?",t.count("E.eu.cam?")) if "E.eu.cam?" in t else None
r('por 3 rodadas`,','por 3 rodadas, soma até ${M.VEMAX}x`,')
i=t.index('</style>');t=t[:i]+'@media (orientation:landscape) and (max-height:500px){.mag[data-p=veneno][aria-pressed=true]{height:auto!important;min-height:62px!important}}\n'+t[i:]
open(F,'w').write(t)
