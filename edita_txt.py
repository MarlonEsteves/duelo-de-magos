D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:100]);return t.replace(a,b)
t=open(D+'index.html').read()
t=s(t,"e vira Mago do elemento que escolher.","e vira ${M.TITULO[M.FEIN]} do elemento que escolher.")
t=s(t,"<strong>Mago de qual elemento?</strong>","<strong>Qual elemento?</strong>")
t=s(t,"n<2?'Com mais uma carta dele, vira Especialista: +2 de dano.'","n<2?(f=>`Com mais ${f>1?f+' cartas':'uma carta'} dele, vira Especialista: +2 de dano.`)(M.NVC[1]-m.nc[me])")
t=s(t,"<p>Cada carta que você compra de um elemento sobe um nível nele.</p>","<p>Quanto mais cartas de um elemento você compra, mais forte fica nele. O número é quantas cartas precisa.</p>")
for k,n in((1,'Aprendiz'),(2,'Especialista'),(3,'Mestre'),(4,'Mago')):
    t=s(t,f"<li><b>{k}</b><span><strong>{n}.</strong>","<li><b>${M.NVC[%d]}</b><span><strong>%s.</strong>"%(k-1,n))
open(D+'index.html','w').write(t)
q=open(S+'mm.js').read();q=s(q,"/Mago de qual/","/Qual elemento/");q=s(q,"'XPL:4','XPL:2'","'XPL:6','XPL:2'")
open(S+'mm.js','w').write(q)
z=open(S+'rel.js').read();z=s(z,"'XPL:4','XPL:2'","'XPL:6','XPL:2'");open(S+'rel.js','w').write(z)
