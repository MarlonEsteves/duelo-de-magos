D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]);return t.replace(a,b)
def corta(t,a,b,novo):
    i=t.index(a);j=t.index(b,i);return t[:i]+novo+t[j:]
r=open(D+'regras.js').read()
r=s(r,"CARGA:8,MAXC:3,","MAXC:3,TETOC:1e9,");r=s(r,"cargas:0,pocoes","cargas:[],pocoes")
r=s(r,'a "magia" 4 pula o ataque e guarda uma carga (até MAXC) para as próximas lutas. Soltar gasta todas num ataque só: +CARGA de dano cada','a "magia" 4 pula o ataque e guarda aquele dado (até MAXC) para as próximas lutas. Soltar gasta todos num ataque só: cada um soma o valor do dado mais o aprimoramento do elemento lançado')
r=corta(r," guarda(X,mags){"," // o computador decide se pula",""" guarda(X,mags,vals){X.cargas=[...X.cargas,...vals.filter((v,i)=>mags[i]===4)].slice(0,this.MAXC)},
 carga(X,e){return e<4?X.cargas.reduce((a,v)=>a+v+this.forca(X,e),0):0},
 gasta(X,e){const c=this.carga(X,e);X.cargas=[];return c},
""")
r=s(r,"c=X.cargas*this.CARGA,ord","nc=X.cargas.length,c=e=>this.carga(X,e),ord")
i=r.index(" especial(X,O");j=r.index(" // um dado: devolve o dano de cada um",i);b=r[i:j]
b=b.replace("X.cargas<this.MAXC","nc<this.MAXC").replace("X.cargas===this.MAXC","nc===this.MAXC").replace("X.cargas>1","nc>1").replace("if(c&&rnd()","if(nc&&rnd()").replace("vals.map((v,i)=>c?","vals.map((v,i)=>nc?").replace("X,1,c,this.teto","X,1,c(m[i]),this.teto").replace("t<mo.vida&&c&&","t<mo.vida&&nc&&").replace("O.vida<=c+this","O.vida<=c(m[h])+this").replace("if(c&&(mata","if(nc&&(mata")
r=r[:i]+b+r[j:]
r=s(r,"X.cargas*this.CARGA*.8","this.carga(X,b)*.8")
open(D+'regras.js','w').write(r)
for f in('mk.js','mw.js'):
    m=open(S+f).read()
    m=s(m,"z.s===i?M.gasta(X):0","z.s===i?M.gasta(X,z.m[i]):0").replace("M.guarda(X,z.m)","M.guarda(X,z.m,v)").replace("M.guarda(A,za.m);M.guarda(B,zb.m)","M.guarda(A,za.m,v);M.guarda(B,zb.m,v)").replace("M.gasta(A)","M.gasta(A,za.m[i])").replace("M.gasta(B)","M.gasta(B,zb.m[i])").replace("A.cargas<3","A.cargas.length<3")
    m=s(m,"S.mx=Math.max(S.mx||0,r.eu,r.ele)","S.mx=Math.max(S.mx||0,r.eu,r.ele);for(const[c,x]of[[ca,r.ele],[cb,r.eu]])if(c)(S.go=S.go||[]).push(x)")
    m=s(m,"'maior golpe',S.mx","'maior golpe',S.mx,'golpe carregado meio/90%',(g=>g[g.length>>1]+'/'+g[g.length*.9|0])(S.go.sort((a,b)=>a-b))")
    open(S+f,'w').write(m)
t=open(D+'index.html').read()
t=corta(t,"E.eu.cargas?`Você tem","'Só ganha tudo","E.eu.cargas.length?`Você tem ${E.eu.cargas.length} ${E.eu.cargas.length>1?'cargas guardadas':'carga guardada'}: ${dds(E.eu)}.`:")
t=s(t,"async function escolheNivel(","const dds=X=>`${X.cargas.length>1?'dados':'dado'} ${X.cargas.join(', ').replace(/, (\\d+)$/,' e $1')}`;\nasync function escolheNivel(")
t=s(t,"E.solta===i&&X.cargas?M.gasta(X):0","E.solta===i?M.gasta(X,e):0")
t=s(t,"E.forcaC=E.ele.cargas*M.CARGA","E.forcaC=z.s>=0?M.carga(E.ele,z.m[z.s]):0")
t=s(t,"E.forcaE=E.ele.cargas*M.CARGA","E.forcaE=z.s>=0?M.carga(E.ele,z.m[z.s]):0")
t=s(t,"m.cargas?`<span class=\"e4\">${m.cargas} de","m.cargas.length?`<span class=\"e4\">${m.cargas.length} de")
t=s(t,"function colunas(){","function colunas(){if(E.fase==='escolhe'&&E.solta>=0)E.forcaC=E.meu[E.solta]===null?0:M.carga(E.eu,E.meu[E.solta]);")
t=s(t,"`<span class=\"mais raio\">+${E.forcaC}</span>`","`<span class=\"mais raio\">${E.forcaC?'+'+E.forcaC:'carga'}</span>`")
t=s(t,"(E.solta===E.sel?E.forcaC:0)","(E.solta===E.sel?M.carga(E.eu,e):0)")
t=s(t,"(E.solta>=0?0:X.cargas)+n","(E.solta>=0?0:X.cargas.length)+n")
t=s(t,"es&&X.cargas&&(","es&&X.cargas.length&&(")
t=s(t,"pt(X.cargas)","pt(X.cargas.length)")
t=s(t,"X.cargas?`Soltar +${X.cargas*M.CARGA}`:'Soltar'","'Soltar'")
t=s(t,"X.cargas?'neste ataque'","X.cargas.length?dds(X)")
t=s(t,"E.forcaC=E.eu.cargas*M.CARGA;","")
t=s(t,"M.gasta(E.eu)","M.gasta(E.eu,a)");t=s(t,"M.gasta(E.ele)","M.gasta(E.ele,b)")
t=s(t,"M.guarda(E.eu,E.meu);M.guarda(E.ele,E.dele)","{const vs=E.dados.map(v=>v+E.bon);M.guarda(E.eu,E.meu,vs);M.guarda(E.ele,E.dele,vs)}")
t=s(t,"M.guarda(E.eu,E.meu);","M.guarda(E.eu,E.meu,E.dados);");t=s(t,"M.guarda(E.ele,E.meu)","M.guarda(E.ele,E.meu,E.dados)")
t=s(t,"ou pule para carregar. Até 3 cargas, +${M.CARGA} de dano cada, soltas num golpe só.","ou pule e guarde o dado. Até 3, soltos num golpe só: cada um vale o dado mais seus cristais.")
assert 'CARGA' not in t and 'CARGA' not in r
open(D+'index.html','w').write(t)
f=open(S+'f.js').read();f=s(f,"E.eu.cargas=2;E.ele.cargas=3;","E.eu.cargas=[5,3];E.ele.cargas=[4,2,6];E.eu.atk[1]=5;")
open(S+'f.js','w').write(f)
