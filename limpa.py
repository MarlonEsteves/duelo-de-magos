D='/home/user/duelo/index.html';t=open(D).read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)
# topo: so ouro, level, cargas e os ultimos ataques dele. Cristais vao para o painel da bag
s("cris=(m,v)=>`<div class=\"cr\">","cristais=(m,v)=>`<div class=\"cr\">")
s("</span></span>`).join('')}</div><div class=\"lin\">","</span></span>`).join('')}</div>`,cris=m=>`<div class=\"lin\">")
s("level ${m.level}${m.level>1?`<em>+${M.dado(m)}</em>`:''}","level ${m.level}")
i=t.index("</div></div>`;",t.index("cris=m=>"));t=t[:i]+"</div></div><div class=\"lin ap\">${m===E.ele&&!E.mon?`<span class=\"orbs\" aria-label=\"Últimos ataques dele\">${(E.hd||[]).slice(-5).map((e,i,h)=>`<i class=\"b${e} ${i===h.length-1?'ult':''}\">${IC[e]}</i>`).join('')}</span>`:''}${m.cargas.length?`<span class=\"cg\" aria-label=\"${m.cargas.length} cargas\">${RAIO.repeat(m.cargas.length)}</span>`:''}</div>`;"+t[i+len("</div></div>`;"):]
s("$('ce').innerHTML=cris(E.eu,1);","$('ce').innerHTML=cris(E.eu);")
i=t.index("{const h=E.mon?[]:(E.hd||[]).slice(-6);$('ap')");j=t.index("\n",i);t=t[:i]+t[j:]
s('<div id="ap" aria-label="Últimos ataques dele"></div>','')
# etiquetas na cena: so o que esta agindo agora
i=t.index("$('est').innerHTML=['eu','ele'].map(q=>{const m=E[q]");j=t.index("const msg=",i);velho=t[i:j]
bl=velho[velho.index("const n=itens"):] if "const n=itens" in velho else velho[velho.index("for(const q of['eu','ele']){const n=itens"):]
k=velho.index("for(const q of['eu','ele']){const n=itens")
t=t[:i]+"""$('est').innerHTML=['eu','ele'].map(q=>{const m=E[q],t=[m.queima?`<span class="e1">queimando</span>`:'',m.veneno?`<span style="color:#8fdc3f">veneno ${m.veneno}</span>`:'',...(q==='eu'?ativos(m):[])].filter(Boolean).join('<br>');return t?`<div class="pote ${q}">${t}</div>`:''}).join('');"""+velho[k:]+t[j:]
s("const BAG=","""const ativos=m=>[m.escudo&&'<span>barreira ativada</span>',m.refl&&'<span style="color:#7dffa8">refletor ativado</span>',m.primo&&'<span style="color:#ffd663">primordial ativado</span>',m.selo!==null&&`<span class="e${m.selo}">escudo de ${M.NOME[m.selo]}</span>`].filter(Boolean);
// ficha do mago, dentro da bag: caminho, título, manto e cajado
const ficha=(m,eu)=>[Math.max(...m[eu?'nv':'vn'])>1&&titulo(m,eu?'nv':'vn'),m.cam&&CAM[m.cam][0],mantoDe(m)>=0&&`manto de ${M.NOME[mantoDe(m)]}`,m.arma&&ARMA[m.arma][0].toLowerCase(),m.level>1&&`+${M.dado(m)} nos dados`].filter(Boolean).map(cap).join(' · ');
const BAG=""")
s("</h2>${lugares(X,k,x=>`data-slot","</h2>${cristais(X,eu)}${ficha(X,eu)?`<p class=\"fi\">${ficha(X,eu)}</p>`:''}${lugares(X,k,x=>`data-slot")
# montagem mais limpa
s(">Tudo no ataque</button>",">Tudo ataque</button>");s(">Tudo no manto</button>",">Tudo manto</button>")
s("'<div class=\"reparte\"><span>Toque para passar 1 cristal de um lado para o outro</span></div>'","''")
s("<small>${m.nv[e]?`nível ${m.nv[e]}`:'nível 0'}</small>","")
s("Cada toque põe 1. O manto enfraquece golpes daquele elemento, que viram carga sua.'","Cada toque põe 1.'")
s("Um manto de ${M.NOME[p.e]} enfraquece esses golpes e vira carga.`","O manto de ${M.NOME[p.e]} absorve.`")
s("</style>",""".lin.ap{min-height:22px;margin-top:4px;align-items:center}.orbs{display:flex;gap:3px}.orbs i{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;color:#06181e}.orbs svg{width:13px;height:13px}.orbs .ult{box-shadow:0 0 0 2px #fff}.cg{display:flex;color:#ffe45c;filter:drop-shadow(0 1px 1px #000)}.cg svg{width:19px;height:19px;margin-right:-4px}.bagb{top:94px}#bolsa .fi{min-height:0;font-size:15px;color:#ffe7b8}#bolsa .cr{margin:0}.solto{height:36px}
</style>""")
open(D,'w').write(t)
