# todo mestre da história tem classe, joga melhor e é mais forte, com menos vida: mais difícil sem demorar mais
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r("11:{f:1.25,nl:1}","11:{f:1.1,nl:2,nv:3}");r("15:{f:1.4,nl:2}","15:{f:1.25,nl:3,nv:4}");r("19:{f:1.1,nl:3}","19:{f:1.02,nl:3,nv:1}")
r("n=this.NVF[p]+(p%4===3?1:0),","n=this.NVF[p]+(p%4===3?1:0)+(d.nv||0),")
open(F,'w').write(t)
F='/home/user/duelo/index.html';t=open(F).read()
r("{t:'mestre',k:0,n:.05}","{t:'mestre',k:0,n:.4}");r("{t:'mestre',k:1,n:.45}","{t:'mestre',k:1,n:.8}")
open(F,'w').write(t)
