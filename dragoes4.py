# quatro dragões elementais refeitos no corpo do dragão da luz: juntas, garganta e linha dos dentes passam a ser as dele
import json
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
j=json.load(open('drn/junta_0.json'));J=dict(j['J'],pp=[.36,.16,.22])
i=t.index("const PTD=(()=>{");k=t.index("})();",i)+5
t=t[:i]+"const PTD=[0,1,2,3].map(e=>({img:'drg'+e+'p',J:"+json.dumps(J,separators=(',',':'))+",fecha:.6,proprio:1,fogo:false}));"+t[k:]
r("...(a.gt||[.136,.484])",f"...(a.gt||{j['g']})");r("a.dn?.[0]||[.082,.474]",f"a.dn?.[0]||{j['d1']}");r("a.dn?.[1]||[.224,.509]",f"a.dn?.[1]||{j['d2']}")
r("drg0:[.13,.46],drg1:[.13,.46],drg2:[.13,.46],drg3:[.13,.46]",','.join(f"drg{e}:{j['g']}" for e in range(4)))
r("manto:mo.el===1?-6:-3,esc:mo.an","manto:-3,esc:mo.an")
open(F,'w').write(t);print('dragoes4 certo')
