D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"'veneno','cacador'],","'veneno','cacador','critico'],CRIT:2,PERF:0,")
r=s(r,"mais experiência por monstro)","mais experiência por monstro), critico (dado 6 multiplica o dano por CRIT; a carga solta e a tempestade não contam como 6)")
r=s(r," mestre(A,e){"," // golpe de um dado com a carga c somada; bon = bônus da tempestade já incluído em v\n seis(v,A){return A.arma==='critico'&&v-(A.bon||0)===6},\n bate(v,c,e,A,B){return this.golpe(v+c,e,A,B)+(this.seis(v,A)?Math.round(this.golpe(v,e,A,B)*(this.CRIT-1)):0)},\n mestre(A,e){")
i=r.index(" choque1(v,a,b");j=r.index(" aplica(v,",i);b=r[i:j]
b=b.replace("this.golpe(v+cb,b,B,A)","this.bate(v,cb,b,B,A)").replace("this.golpe(v+ca,a,A,B)","this.bate(v,ca,a,A,B)");assert 'golpe' not in b
r=r[:i]+b+r[j:]
r=s(r,"this.golpe(v+this.carga(V,e),e,V,X)","this.bate(v,this.carga(V,e),e,V,X)")
r=s(r,"c(m[h])+this.golpe(vals[h],m[h],X,V)","this.bate(vals[h],c(m[h]),m[h],X,V)")
r=s(r,"(A.arma==='perfurante'?0:B.def[e])","(A.arma==='perfurante'?-this.PERF:B.def[e])")
r=s(r,"if(e<4)r.dano=Math.ceil((r.dano+c)*(","if(e<4)r.dano=Math.ceil((r.dano*(X.arma==='critico'&&v===6?this.CRIT:1)+c)*(")
r=s(r,"['vampiro','mercenario','veneno','cacador'][Math.floor(rnd()*(X.level<4?4:3))]","['vampiro','mercenario','veneno','critico','cacador'][Math.floor(rnd()*(X.level<4?5:4))]")
open(D+'regras.js','w').write(r)
for f in('mk.js','mz.js'):
    m=open(S+f).read()
    m=s(m,"()=>d()+M.bonus(rod))","()=>d()+(A.bon=B.bon=M.bonus(rod)))")
    open(S+f,'w').write(m)
