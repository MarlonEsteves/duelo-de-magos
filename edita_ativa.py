D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"só nesta rodada),","só na rodada em que é ativado; compra-se antes e guarda-se em primos; o outro vê que existe, não quando foi ativado),")
r=s(r,"primo:false,selo:null","primo:false,primos:0,selo:null")
r=s(r,"else if(c.primo)X.primo=true;","else if(c.primo)X.primos++;")
r=s(r,"selo:null,temSelo:X.selo!==null}}","selo:null,temSelo:X.selo!==null,primo:false,primos:this.tem(X)}}")
r=s(r,"c.primo?(X.primo?0:Math.min(7,this.barrado(X,O)*.21)):","c.primo?(X.primos?.3:Math.min(5,1.4+O.cargas.length*.9+this.barrado(X,O)*.1)):")
r=s(r," // quanto o escudo primordial deve"," // escudos primordiais à vista do outro: guardados mais o ativado, sem dizer qual\n tem(X){return X.primos+(X.primo?1:0)},\n ativa(X){if(!X.primos||X.primo)return false;X.primos--;X.primo=true;return true},\n // o computador ativa quando o que já viu do outro permite um golpe explosivo carregado\n ativaSo(X,O,n,rnd=Math.random){if(!X.primos||X.primo)return false;const V=this.visto(O),e=V.atk.indexOf(Math.max(...V.atk)),g=O.cargas.length?this.carga(V,e)+4:0;return g>this.PRIMO&&rnd()<.35+n*.3+(O.cargas.length===this.MAXC?.2:0)&&this.ativa(X)},\n // quanto o escudo primordial deve")
r=s(r,"if(nc&&!O.primo&&","if(nc&&!(this.tem(O)&&rnd()<.5)&&")
open(D+'regras.js','w').write(r)
t=open(D+'index.html').read()
t=s(t,"`nesta rodada, bloqueia ataques maiores que ${M.PRIMO}`","`guarde e ative: uma rodada sem golpes acima de ${M.PRIMO}`")
t=s(t,"m.primo?'<span style=\"color:#ffd663\">escudo primordial</span>':''","M.tem(m)?`<span style=\"color:#ffd663\">${q==='eu'&&m.primo?'primordial ativado':M.tem(m)>1?M.tem(m)+' primordiais':'escudo primordial'}</span>`:''")
t=s(t,"esc=M.escudaSo(B,A,riv().n);","esc=M.escudaSo(B,A,riv().n);M.ativaSo(B,A,riv().n);")
t=s(t," if(!m.solto.some(v=>v))return;E.fase='monta';",""" if(m.primos&&!m.primo){E.fase='monta';passo(1);pinta();vidas();const c=E.ele.cargas.length,p=Math.ceil(M.pior(6+M.bonus(E.rod),m,E.ele));$('cols').className='';$('cols').innerHTML=`<div class="fuga"><button data-p="n"><strong>Guardar</strong><small>para outra rodada</small></button><button data-p="s"><strong>Ativar</strong><small>só nesta rodada</small></button></div>`;msg(`<b>${c?`Ele tem ${c} de ${M.MAXC} cargas`:'Ele está sem cargas'}</b>Pelo que você já viu, o maior golpe dele pode tirar ${p}. O primordial bloqueia acima de ${M.PRIMO}.`);go('Escudo primordial',false);
  if(await escolhe()==='s'){M.ativa(m);vidas();const[x,y]=ponto('eu');toca('ganhou');onda(x,y,'#ffd663',120);faisca(x,y,'#ffd663',50,10);numero(Math.max(110,x),y-20,'ativado','#ffd663',1);await T(700)}}
 if(!m.solto.some(v=>v))return;E.fase='monta';""")
t=s(t,"Escudo primordial: bloqueia ataques maiores que ${M.PRIMO}, por uma rodada","Escudo primordial: guarde e ative para bloquear golpes acima de ${M.PRIMO}, por uma rodada")
open(D+'index.html','w').write(t)
import re
for f in('mz.js','mk.js'):
    m=open(S+f).read()
    m=s(m,"M.escudaSo(B,A,n);","M.escudaSo(B,A,n);if(est!=='nuncaativa')M.ativaSo(A,B,1);M.ativaSo(B,A,n);")
    m=m.replace("rodadas media","rodadas media")
    open(S+f,'w').write(m)
q=open(S+'mm.js').read()
q=s(q,"q('.fuga')?'fuga':","q('.fuga')?(q('#passos').textContent.includes('Mercado')?'ativa':'fuga'):")
q=s(q,"  if(s==='niv'){","  if(s==='ativa'){await foto('ativa');const v=Math.random()<.5?'s':'n';ev['ativa '+v]=(ev['ativa '+v]||0)+1;await cl(`.fuga [data-p=${v}]`);await p.waitForTimeout(calmo?110:800);continue}\n  if(s==='niv'){")
q=s(q,"'NPECAS:40'","'NPECAS:40').replace('NPRIMO:3','NPRIMO:14'")
open(S+'mm.js','w').write(q)
