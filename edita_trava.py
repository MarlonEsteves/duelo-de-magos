D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:100]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"caca(v,e,m,X,f){","caca(v,e,m,X,f,c=0,teto=1e9){const r=this.caca1(v,e,m,X,f);if(e<4)r.dano=Math.min(teto,r.dano+c);return r},\n // travas: a carga (c) soma um valor fixo, sem dobrar com a vantagem; teto = o Dragão perde no máximo metade da vida por golpe\n teto(mo){return mo.nivel===3?Math.ceil(mo.max/2):1e9},\n caca1(v,e,m,X,f){")
r=s(r,"this.caca(v,m[i],mo.el,X,1).dano)","this.caca(v,m[i],mo.el,X,1,0,this.teto(mo)).dano)")
r=s(r,"this.caca(v+c,m[i],mo.el,X,1).dano","this.caca(v,m[i],mo.el,X,1,c,this.teto(mo)).dano")
r=s(r,"X.cargas*this.CARGA*(mo.el===(b+1)%4?2:1)*.8","X.cargas*this.CARGA*.8")
open(D+'regras.js','w').write(r)
for f in('mk.js','mw.js'):
    m=open(S+f).read()
    m=s(m,"M.caca(v[i]+(z.s===i?M.gasta(X):0),z.m[i],mo.el,X,mo.dano+gs[i])","M.caca(v[i],z.m[i],mo.el,X,mo.dano+gs[i],z.s===i?M.gasta(X):0,M.teto(mo))")
    if f=='mw.js': m=m.replace("['carrega','bem']]","['carrega','bem'],['solta','bem'],['n0','bem'],['n1','bem'],['n2','bem']]")
    open(S+f,'w').write(m)
