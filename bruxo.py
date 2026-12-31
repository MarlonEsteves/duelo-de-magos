# Bruxo refeito: sai o dado de dez lados. Cada golpe que tira vida deixa uma marca de maldição; ele escolhe em qual golpe estourar
D='/home/user/duelo/'
def abre(f):
    global t,F;F=D+f;t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
def corta(a,b,novo):
    global t;assert t.count(a)==1,(t.count(a),a[:150]);i=t.index(a);e=t.index(b,i);t=t[:i]+novo+t[e:]
abre('regras.js')
r("dz(X,l,f=Math.random){return X.cam==='bruxo'?l.map(()=>1+Math.floor(f()*this.D10)):[...l]},topo(X){return X.cam==='bruxo'?this.D10:6}","dz(X,l){return[...l]},topo(){return 6}")
corta("{if(X.cam==='bruxo'){const a=this.visto(O).atk","\n","{\n") if t.count("{if(X.cam==='bruxo'){const a=this.visto(O).atk,m=Math.max(...a);X.mal=m>0?a.indexOf(m):Math.floor(rnd()*4)}\n")==0 else r("if(X.cam==='bruxo'){const a=this.visto(O).atk,m=Math.max(...a);X.mal=m>0?a.indexOf(m):Math.floor(rnd()*4)}\n","\n")
r(",mal:null,jaM:0,",",mrc:0,est:0,")
r("X.buf=0;X.mal=null;","X.buf=0;");r("X.jaM=0;","")
import re
n=len(re.findall(r"MALD:\[[^\]]*\]",t));assert n==1;t=re.sub(r"MALD:\[[^\]]*\]","MRV:15,MRX:6",t)
r("D10:10,","")
# marcas ficam em quem levou o golpe. c = onde guardar (no dragão, uma conta para cada mago)
r(" podeSac(X){",""" tirM(X,n){return this.masC(X,n*this.MRV)},
 marcaB(X,T,acertou,est,c='mrc'){if(X.cam!=='bruxo')return 0;const n=Math.min(this.MRX,(T[c]||0)+(acertou?1:0));T[c]=est?0:n;return est&&n?this.tirM(X,n):0},
 marcasB(X,T,acertou,c='mrc'){return Math.min(this.MRX,(T[c]||0)+(acertou?1:0))},
 // quando o computador estoura: se derruba, se juntou o limite, ou se ele já está com menos de metade da vida. Sempre no último golpe da rodada
 estSo(X,T,mags,c='mrc'){if(X.cam!=='bruxo')return-1;const at=[0,1,2].filter(i=>mags[i]<4),u=at.at(-1);if(u==null)return-1;const n=Math.min(this.MRX,(T[c]||0)+at.length);return n&&(this.tirM(X,n)>=T.vida||n>=5||X.vida<X.max*.5)?u:-1},
 podeSac(X){""")
r("sacrifica(X){if(","sacrifica(X){if(X.cam==='bruxo'){X.est=1;return 0}if(")
r("sacSo(X,O,vals,mags,n,rnd=Math.random){if(","sacSo(X,O,vals,mags,n,rnd=Math.random){if(X.cam==='bruxo')return this.estSo(X,O,mags);if(")
r("for(const[X,O,e,k]of[[A,B,b,'ele'],[B,A,a,'eu']]){if(X.fin||O.vida<=0)continue;let d=0;if(X.cam==='bruxo'&&X.mal!=null&&e===X.mal&&!X.jaM){X.jaM=1;d=this.pcl(X,this.MALD);r['mal_'+k]=d}","for(const[X,O,e,k]of[[A,B,a,'ele'],[B,A,b,'eu']]){const es=X.est;X.est=0;if(X.fin||O.vida<=0)continue;let d=0;if(X.cam==='bruxo'){const n=this.marcasB(X,O,e<4&&r[k]>0),n0=O.mrc;d=this.marcaB(X,O,e<4&&r[k]>0,es&&e<4);if(d)r['mal_'+k]=d,r['mrs_'+k]=n;else if(O.mrc>n0)r['mrc_'+k]=1}")
r("X.aperta=e<4&&e===(mo.el+1)%4&&this.bicho(X,0)?1:0;","{const n=this.marcasB(X,mo,e<4&&r.dano>0),m=this.marcaB(X,mo,e<4&&r.dano>0,X.est&&e<4);X.est=0;if(m){r.dano+=m;r.mal=m;r.mrs=n}}X.aperta=e<4&&e===(mo.el+1)%4&&this.bicho(X,0)?1:0;")
# Feiticeiro: a vida gasta é sempre maior que o dano a mais
r("SACV:.1,SACK:2","SACV:.2,SACK:.5")
r("mata||(X.vida-c>X.max*this.SACP&&rnd()<.35+n*.5)","mata||(X.vida-c>O.vida*1.2&&rnd()<.25+n*.25)")
open(F,'w').write(t)

abre('index.html')
r("Gastar vida custa um décimo da vida que ele tem.","Gastar vida custa um quinto da vida cheia dele, e metade disso vira dano a mais no golpe. A vida perdida é sempre maior.")
r("pode gastar vida para um golpe bem mais forte.","pode gastar vida para um golpe mais forte. Custa mais vida do que o dano que dá: serve para terminar a luta.")

# dado de dez lados sai
corta("const dez=v=>","cubo=v=>","const ");r("${ehDez()?dez(v):cubo(v)}","${cubo(v)}")
corta("async function preparo(){","// o Xamã caiu","")
r("await montar();await preparo();","await montar();")
MB="const nMr=n=>`${n} ${n>1?'marcas':'marca'}`,bolM=n=>`<span class=\"mrcs\" aria-label=\"${nMr(n)} de maldição\">${'<i></i>'.repeat(n)}</span>`,alvM=()=>{const m=E.mon;return m?m.dr?m.mr0||0:E.mon.q==='eu'?m.mrc||0:0:E.ele.mrc||0};\n"
r("const ativos=m=>",MB+"const ativos=m=>")
r(",m.cam==='bruxo'&&m.mal!=null&&!m.jaM&&`<span class=\"e${m.mal}\">maldição em ${M.NOME[m.mal]}</span>`]",",]")
r("$('est').innerHTML=['eu','ele'].map(q=>{const m=E[q],t=[","$('est').innerHTML=['eu','ele'].map(q=>{const m=E[q],t=[m.mrc&&!E.mon?bolM(m.mrc):'',")
r(" · ${agora(mo)}`:''}</b></span></li>`}"," · ${agora(mo)}`:''}</b></span>${(z=>z?bolM(z):'')(mo.dr?(mo.mr0||0)||(mo.mr1||0):mo.mrc||0)}</li>`}")
# marcas embaixo da vida, só durante os golpes
r('<div id="ce"></div></div>','<div class="mrb" id="mbeu"></div><div id="ce"></div></div>')
r('<div id="cd"></div></div>','<div class="mrb" id="mbele"></div><div id="cd"></div></div>')
r("const naLuta=()=>{","const marcasT=()=>{for(const q of['eu','ele']){const d=$('mb'+q),n=!E.mon&&E[q].mrc||0;if(d)d.innerHTML=n?bolM(n):''}},naLuta=()=>{")
r(" $('est').innerHTML=['eu','ele'].map(q=>{"," marcasT();$('est').innerHTML=['eu','ele'].map(q=>{")
# botão
r("${podeM()?`<button class=\"mover\"","${X.cam==='bruxo'&&!E.tut?(n=>`<button class=\"mald\" data-c=\"sac\" aria-pressed=\"${E.sac>=0}\" ${es&&(E.sac>=0||n>0||E.meu.some(e=>e<4))?'':'disabled'}><span>${E.sac>=0?'Guardar':'Estourar'}<small>${E.sac>=0?'não estourar':n?`${nMr(n)}, −${M.tirM(X,n)}`:'sem marca'}</small></span></button>`)(alvM()):''}${podeM()?`<button class=\"mover\"")
r("${E.sac===i&&!E.mon?`<span class=\"mais sang\">+${M.forcaSac(E.eu)}</span>`:''}","${E.sac===i&&E.eu.cam==='bruxo'&&E.mon?.q!=='ele'?'<span class=\"mais mald\">estoura</span>':E.sac===i&&!E.mon?`<span class=\"mais sang\">+${M.forcaSac(E.eu)}</span>`:''}")
r("E.sacEle===i&&E.vez>=i?`<span class=\"mais sang r\">ele +${M.forcaSac(E.ele)}</span>`","E.sacEle===i&&E.vez>=i&&E.ele.cam!=='bruxo'?`<span class=\"mais sang r\">ele +${M.forcaSac(E.ele)}</span>`")
r("else if(c==='sac'){","else if(c==='sac'&&E.eu.cam==='bruxo'){E.sac=E.sac>=0?-1:E.sel>=0?E.sel:E.meu.reduce((m,e,i)=>e<4?i:m,-1);if(E.sac>=0)msg(`<b style=\"color:#c78bff\">Estourar neste golpe</b>Todas as marcas que estiverem nele estouram, e cada uma tira ${M.MRV}.`);else msg('');toca(E.sac>=0?'v1':'toque')}else if(c==='sac'){")
# estouro na tela
r("async function sacrificio(q){const c=","async function sacrificio(q){if(E[q].cam==='bruxo'){M.sacrifica(E[q]);return}const c=")
r("msg(`<b style=\"color:#c78bff\">A maldição pegou</b>${o==='eu'?'Você usou':'Ele usou'} ${M.NOME[e]}: −${md} de vida.`);","msg(`<b style=\"color:#c78bff\">${q==='eu'?'Você estourou':'Ele estourou'} ${nMr(r['mrs_'+o])}</b>−${md} de vida.`);")
r("const md=r['mal_'+o],","marcasT();if(r['mrc_'+o]){const[mx,my]=ponto(o);onda(mx,my,'#c78bff',56);faisca(mx,my,'#c78bff',8,4)}const md=r['mal_'+o],")
# monstros
r("sc=(X.pos=i,E.solta===i?M.gasta(X,e):0),r=M.golpeia(E.dados[i],e,mo,X,f,sc)","sc=(X.pos=i,X.est=+(X.cam==='bruxo'&&E.sac===i),E.solta===i?M.gasta(X,e):0),r=M.golpeia(E.dados[i],e,mo,X,f,sc)")
r("numero(x,y-24,'−'+r.dano,COR[e]);if(r.rep)","numero(x,y-24,'−'+(r.dano-(r.mal||0)),COR[e]);if(r.mal){toca('b2');for(const z of[60,100])onda(x,y,'#c78bff',z);faisca(x,y,'#c78bff',34,8);numero(x,y-56,`${nMr(r.mrs)}: −${r.mal}`,'#c78bff',1)}if(r.rep)")
r("E.sel=0;E.vez=E.solta=-1;E.res=[]","E.sel=0;E.vez=E.solta=E.sac=-1;E.res=[]")
r("const lg={m:[...E.meu],s:E.solta,","const lg={m:[...E.meu],s:E.solta,k:E.sac,")
r("E.meu=z.m;E.solta=z.s;E.forcaC=","E.meu=z.m;E.solta=z.s;E.sac=q?de3(q.k):M.estSo(E.ele,m2,z.m);E.forcaC=")
# dragão
r("E.sel=0;E.vez=E.solta=E.soltaEle=-1;const z=PV?","E.sel=0;E.vez=E.solta=E.soltaEle=E.sac=-1;const z=PV?")
r("{m:E.meu,s:E.solta,c:E.apo,o:E.ord}","{m:E.meu,s:E.solta,k:E.sac,c:E.apo,o:E.ord}")
r("z.s=de3(o.s);E.soltaEle=z.s;","z.s=de3(o.s);z.k=de3(o.k);E.soltaEle=z.s;")
r("let i=0;\n  for(;i<3;i++){E.vez=i;colunas();botao();const tot=[0,0]","if(!PV)z.k=M.estSo(B,mo,z.m,'mr1');let i=0;\n  for(;i<3;i++){E.vez=i;colunas();botao();const tot=[0,0]")
r("await voa(e,q,1,dn/2,'mon');const v=tot[k]=","{const n=M.marcasB(X,mo,dn>0,'mr'+k),md=M.marcaB(X,mo,dn>0,(k?z.k:E.sac)===i,'mr'+k);if(md){dn+=md;const[a,b]=ponto('mon');toca('b2');onda(a,b,'#c78bff',110);faisca(a,b,'#c78bff',34,8);numero(a,b-60,`${nMr(n)}: −${md}`,'#c78bff',1)}}await voa(e,q,1,dn/2,'mon');const v=tot[k]=")
# automático
r("sac:!mo&&!E.final&&X.cam==='feiticeiro'&&AUC.sac<100&&auPc(X)>AUC.sac}","sac:!mo&&!E.final&&X.cam==='feiticeiro'&&AUC.sac<100&&auPc(X)>AUC.sac||!E.final&&M.estSo(X,mo||B,m,dr?'mr0':'mrc')>=0}")
# textos
corta("bruxo:['Bruxo',l=>`maldição","]},ESPS","bruxo:['Bruxo',l=>`maldição: cada golpe deixa uma marca, e cada marca estourada tira ${M.MRV}`,'#c78bff',l=>`Joga com marcas de maldição. Cada golpe que tira vida deixa uma marca no outro mago, até ${M.MRX}. Ele escolhe em qual golpe estourar: cada marca tira ${M.MRV}, e nenhum escudo segura.`")
corta("get bruxo(){return`","}},\n DIC","get bruxo(){return`Cada marca tira ${M.MRV}, em qualquer level. Dá para juntar até ${M.MRX} marcas, que tiram ${M.MRX*M.MRV} de uma vez.`")
corta("bruxo:['Amaldiçoe","]};","bruxo:['Estourar cedo é seguro. Juntar tira muito de uma vez e pega o outro sem tempo de se curar, mas você pode cair antes.','conte as marcas que estão em você. Perto de seis, guarde vida para aguentar o estouro.'")
r("bruxo:'na maldição do Bruxo'","bruxo:'quando as marcas do Bruxo estouram'")
r("</style>",""".mrcs{display:inline-flex!important;gap:4px;vertical-align:middle;background:none!important;padding:2px 0!important}.mrcs i{width:11px;height:11px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#f1dcff,#b266ff 55%,#5a2491);box-shadow:0 0 7px #b266ff}.extra button.mald[aria-pressed=true]{background:#b266ff;border-color:#e3c8ff}.extra button.mald[aria-pressed=true] span,.extra button.mald[aria-pressed=true] small{color:#1b0a2c}.extra .mald span{color:#dcb8ff}.extra:has(>:nth-child(5)){grid-template-columns:repeat(5,minmax(0,1fr))!important;gap:4px!important}.extra:has(>:nth-child(5))>button{padding-inline:1px!important;text-align:center}.extra:has(>:nth-child(5)) small{white-space:normal;font-size:10.5px!important}.extra:has(>:nth-child(5)) .ico{display:none!important}.extra:has(>:nth-child(5)) span{font-size:15.5px}@media (orientation:landscape){.extra:has(>:nth-child(5)) span{font-size:14px;letter-spacing:-.02em}.extra:has(>:nth-child(5)) small{font-size:9.5px!important}}.passos .plc:has(.mrcs){grid-template-columns:auto 1fr auto auto}.plc .mrcs{background:#06181e!important;border-radius:8px;padding:3px 5px!important;gap:3px}.plc .mrcs i{width:9px;height:9px}.stb{box-sizing:border-box}.mrb{display:none}.jogo.luta .mrb{display:block;min-height:18px;padding-top:4px}.vida.ele .mrb{text-align:right}.mais.mald{background:#b266ff!important;color:#1b0a2c!important}
</style>""")
open(F,'w').write(t)
