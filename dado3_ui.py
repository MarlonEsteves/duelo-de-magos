# dado de marfim antigo com moldura de ouro e o número gravado, grande e escuro
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("""${PIP[n].map(p=>`<i style="grid-area:${Math.ceil(p/3)}/${(p-1)%3+1}"></i>`).join('')}</div>`).join('')}""","""<b>${n}</b></div>`).join('')}""")
css='''.f{display:grid;grid-template:1fr/1fr;place-items:center;padding:0;border-radius:9px;background:#f3e4bf url(arte/i_dado2.webp) 50%/100% 100%;box-shadow:inset 0 0 0 1px #5a3a12,inset 0 0 0 2.5px #e2ab3c,inset 0 -5px 9px #b8742a4d}.f b{font:700 54px/1 Teko,sans-serif;color:#3a0f1c;padding-top:7px;text-shadow:0 1px 0 #fff8,0 -1px 0 #1a0408}'''
i=t.rindex('</style>');t=t[:i]+css+t[i:]
r("VERP=26","VERP=27");open(F,'w').write(t)
