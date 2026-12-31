D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"if(t<mo.vida||t-d[w]>=mo.vida)m[w]=4","if(t-d[w]>=mo.vida)m[w]=4")
i=r.index(" nivel(X,el,rod,n,");j=r.index("\n",i)
r=r[:i]+""" // quanto ainda custa em vida derrotar o monstro (contas pela média)
 custo(X,mo){const b=this.cacador([3.5],X,mo,1)[0],c=this.caca(3.5,b,mo.el,X,mo.dano+3.5);return c.leva*Math.max(0,Math.ceil((mo.vida-this.carga(X,b))/c.dano)-1)},
 lucro(X,mo){const c=this.custo(X,mo);return c>X.vida*.75?mo.ouro*.15-X.vida*.6:mo.ouro*.4+Math.min(mo.xp,Math.max(0,this.XPL*(this.LEVELMAX-1)-X.xp))*5-c*(X.vida<25?1.8:.9)},
 nivel(X,el,rod,n,rnd=Math.random){const w=[0,1,2].map(k=>this.lucro(X,this.monstro(k,el,rod))+(1-n)*rnd()*14);return w.indexOf(Math.max(...w))},
 // acabaram os três dados e o monstro está vivo: o computador continua (true) ou foge. Com 1 de vida, a fuga é obrigatória
 segue(X,mo,n,rnd=Math.random){return X.vida>1&&this.lucro(X,mo)+(1-n)*(rnd()*16-8)>this.premio(mo).ouro*.4},"""+r[j:]
r=s(r,"// derrotou: ouro e experiência inteiros. Não derrotou:","// a luta vai até o monstro cair ou o mago fugir. Derrotou: ouro e experiência inteiros. Fugiu:")
open(D+'regras.js','w').write(r)
t=open(D+'index.html').read()
t=s(t,"fs=M.golpes(),F=[0,0];E.sel=0;E.vez=-1;E.visto=-1;E.bon=0;E.dados=[0,0,0].map(()=>1+Math.floor(Math.random()*6));E.meu=[null,null,null];",
"""F=[0,0],levas=[];let fs;E.visto=-1;E.bon=0;
 // cada leva tem três dados e três golpes, iguais para os dois
 const leva=n=>{const l=levas[n]||(levas[n]={d:[0,0,0].map(()=>1+Math.floor(Math.random()*6)),f:M.golpes()});E.dados=l.d;fs=l.f;E.sel=0;E.vez=E.solta=-1;E.meu=[null,null,null]};leva(0);""")
t=s(t,"await T(rapido?380:950);return false};","await T(rapido?380:950);return X.vida<=1};\n const ataca=async rapido=>{const X=E[E.mon.q];let i=0;while(i<3&&!await golpe(i,rapido))i++;M.guarda(X,E.mon.vida>0?E.meu.slice(0,i+1):E.meu,E.dados);E.solta=-1;vidas();$('est').innerHTML=''};")
i=t.index("await joga();await new Promise(ok=>{solta=ok});\n E.fase='revela';for(let i=0;i<3");j=t.index(" const pr=[M.premio(m1)",i)
t=t[:i]+"""
 for(let n=0;;){await joga();await new Promise(ok=>{solta=ok});E.fase='revela';await ataca();if(m1.vida<=0||E.eu.vida<=1)break;
  E.fase='carta';$('cols').className='';$('cols').innerHTML=`<div class="fuga"><button data-p="s"><strong>Continuar</strong><small>mais três ataques</small></button><button data-p="f"><strong>Fugir</strong><small>leva só ${M.premio(m1).ouro} de ouro</small></button></div>`;msg(`<b>O ${m1.nome} ainda tem ${m1.vida} de vida</b>Você tem ${E.eu.vida}. Cada golpe dele tem força ${m1.dano+1} a ${m1.dano+6}.`);go('Continuar ou fugir?',false);if(await escolhe()==='f')break;
  leva(++n);E.fase='rola';colunas();botao();msg('<b>A luta continua</b>Mais três dados.')}
 E.fase='revela';msg(`<b>${m1.vida<=0?`O ${m1.nome} caiu`:E.eu.vida<=1?`Você ficou com 1 de vida e fugiu`:`Você fugiu do ${m1.nome}`}</b>Agora é a vez dele.`);await T(1500);
 leva(0);cena('ele',m2);for(let n=0;;){const z=M.especial(E.ele,E.eu,E.dados,M.cacador(E.dados,E.ele,m2,riv().n),m2,E.rod,riv().n);E.meu=z.m;E.solta=z.s;E.forcaC=z.s>=0?M.carga(E.ele,z.m[z.s]):0;colunas();botao();msg(n?'<b>Ele continua a luta</b>':`<b>Ele escolheu o nível ${m2.nivel}</b>${M.NOME[m2.el]} foi escolha sua.`);await T(n?400:700);await ataca(true);if(m2.vida<=0)break;if(!M.segue(E.ele,m2,riv().n)){msg(`<b>Ele fugiu do ${m2.nome}</b>`);await T(900);break}leva(++n)}
"""+t[j:]
t=s(t,"'Só ganha tudo se derrotar em três magias.'","'A luta vai até ele cair ou você fugir.'")
t=s(t,"Derrotar dá ouro e experiência. Cada","A luta vai até ele cair ou você fugir. Derrotar dá ouro e experiência. Cada")
t=s(t,".extra{display:grid",".fuga{display:grid;grid-template-columns:1fr 1fr;gap:10px}.fuga button{border:0;border-radius:12px;min-height:130px;display:grid;place-content:center;justify-items:center;gap:6px;background:#e9e2cf;color:#06181e;cursor:pointer;touch-action:manipulation;font:600 15px/1.2 Barlow,sans-serif}.fuga strong{font:700 32px/.9 Teko,sans-serif}.fuga small{font-size:15px}.fuga button+button{background:#ffd663}.extra{display:grid")
open(D+'index.html','w').write(t)
m=open(S+'mk.js').read()
i=m.index("if(M.temMonstro(rod)&&!process.argv[5]){");j=m.index("const K=S.K||",i)
m=m[:i]+"""if(M.temMonstro(rod)&&!process.argv[5]){const L=[];[[A,1],[B,n]].forEach(([X,nn],q)=>{const K1=q===0&&/^n[012]$/.test(est)?+est[1]:q===0&&est==='acaso'?rn(3):M.nivel(X,P[q],rod,nn),mo=M.monstro(K1,P[q],rod),v0=X.vida;let w=0;for(;;w++){M.bebeSo(X);const{v,gs}=L[w]||(L[w]={v:[d(),d(),d()],gs:M.golpes()}),p=q===0&&dado==='acaso'?v.map(()=>rn(4)):M.cacador(v,X,mo,nn);const z=q===0&&est==='semcarga'?{m:p,s:-1}:q===0&&dado==='acaso'?{m:p,s:rn(4)-1}:M.especial(X,q?A:B,v,p,mo,rod,nn);let i=0;for(;i<3;i++){const r=M.caca(v[i],z.m[i],mo.el,X,mo.dano+gs[i],z.s===i?M.gasta(X,z.m[i]):0);mo.vida-=r.dano;if(mo.vida<=0)break;X.vida=Math.max(1,X.vida-r.leva);if(X.vida<=1)break}M.guarda(X,mo.vida>0?z.m.slice(0,i+1):z.m,v);if(mo.vida<=0||X.vida<=1)break;if(q===0&&dado==='acaso'?rnd2()<.4:!M.segue(X,mo,nn))break}
const C=S.C||(S.C=[[0,0,0,0],[0,0,0,0],[0,0,0,0]]);C[K1][0]++;C[K1][1]+=v0-X.vida;C[K1][2]+=w+1;C[K1][3]+=X.vida<=1;S.f=(S.f||0)+v0-X.vida;S.n=(S.n||0)+1;"""+m[j:]
m=s(m,"'| escudos/partida'","'| ferida/levas/1 de vida por nível',(S.C||[]).map(c=>[(c[1]/c[0]).toFixed(0),(c[2]/c[0]).toFixed(1),(100*c[3]/c[0]).toFixed(0)+'%'].join('/')).join(' '),'| escudos/partida'")
m="const rnd2=Math.random;\n"+m
open(S+'mk.js','w').write(m)
i=m.index("for(const[e,q]of[[");k=m.index("){S.R=S.g=0",i)
open(S+'me.js','w').write(m[:i]+"for(const[e,q]of[process.argv[4].split(',')]"+m[k:].replace("[0,1,2].map(L=>","[2].map(L=>"))
print('ok')
