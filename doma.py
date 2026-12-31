# domar criaturas nas caçadas e o cajado de adestramento
import re
D='/home/user/duelo/'
def abre(f):
    global t,F;F=D+f;t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)
abre('regras.js')
r(" FCG:{"," FCG:{doma:[.45,.48,.51,.54,.57,.6,.63,.66,.69,.72,.75,.78,.81,.84,.87,.9],")
r("FCAJ:{","FCAJ:{doma:[.45,.6,.75,.9],")
r(" chamaG(j,g){",""" // domar: só com a criatura quase morta. chance por criatura da caça (a primeira é mansa, a terceira é a mais difícil)
 DOMV:.05,DOMT:3,DOMX:12,DOMF:[1,.67,.4],DOMN:[.1,.06,.03],
 limD(m){return Math.max(1,Math.floor(m.max*this.DOMV))},
 chD(X,c){return X.arma==='doma'?this.fc(X)*this.DOMF[c]:this.DOMN[c]},
 doma(j,m){if(j.dom.length>=this.DOMX)return false;j.dom.push({c:'fera',el:m.el,f:Math.max(0,Math.min(2,m.c|0)),v:0,a:0,d:0});return true},
 // da casa das criaturas para o portão, e de volta
 poeDom(j,i){const g=j.dom[i];if(!g||j.gd.length>=4)return false;j.dom.splice(i,1);j.gd.push(g);return true},
 tiraDom(j,i){const g=j.gd[i];if(!g||g.c!=='fera'||j.dom.length>=this.DOMX)return false;j.gd.splice(i,1);j.dom.push(g);return true},
 chamaG(j,g){""")
r("gd:this.limpaD(o.gd),","gd:this.limpaD(o.gd),dom:Array.isArray(o.dom)?o.dom.slice(0,this.DOMX).map(g=>({...this.limpaG(g),c:'fera'})):[],")
open(F,'w').write(t)
abre('index.html')
r("const ARMA={","const ARMA={doma:['Adestramento',v=>`domar criaturas fica mais fácil: até ${Math.round(v*100)}% de chance`,'#4fe08a','b8'],")
# desenho do cajado na cena
r("[0,...M.CAJADOS].filter(c=>FIG['caj'+c])","[0,'doma',...M.CAJADOS].filter(c=>FIG['caj'+c])")
# botão na caçada
r("""${E.mon?.dr?`<button data-c="ali\"""","""${podeDm()?`<button class="domb" data-c="doma" aria-pressed="${!!E.mon.dq}" ${es?'':'disabled'}><span>Poupar<small>${E.mon.dq?'ligado':'para domar'}</small></span></button>`:''}${E.mon?.dr?`<button data-c="ali\"""")
r("function extras(es){","""// domar vale só nas caçadas da história
const podeDm=()=>!!(E.solo&&!E.inv&&!E.boss&&!E.tut&&E.eu.jo&&E.mon&&E.mon.c!=null&&!(E.mon.dt>=M.DOMT)&&!E.mon.dv&&E.eu.jo.dom.length<M.DOMX),querDm=mo=>podeDm()&&mo.vida>0&&mo.vida<=M.limD(mo),
 seguraD=mo=>{if(mo.dq&&podeDm()&&mo.vida<M.limD(mo))mo.vida=M.limD(mo)};
function extras(es){""")
r("if(c==='mover'){","if(c==='doma'){E.mon.dq=!E.mon.dq;toca('toque');msg(E.mon.dq?`<b style=\"color:#7dffa8\">Você vai poupar ${nomeMon(E.mon)}</b>Seus golpes param com ${M.limD(E.mon)} de vida. Aí aparece o botão para tentar domar.`:'<b>Agora é para vencer</b>Seus golpes voltam com tudo.');colunas();botao();return}if(c==='mover'){")
# o golpe que mataria para antes
r("mo.vida-=r.dano;mo.mfx=0;","mo.vida-=r.dano;seguraD(mo);mo.mfx=0;")
r("mo.vida-=mw.v;","mo.vida-=mw.v;seguraD(mo);")
r("mo.vida-=r.volta||0;","mo.vida-=r.volta||0;seguraD(mo);")
r("let ultF=-1;const ataca=async rapido=>{","""// quase morta: o botão de tentar domar. Se ela escapa, ataca
 const pedeD=async mo=>{const ch=M.chD(E.eu,mo.c),n=M.DOMT-(mo.dt||0);E.fase='carta';$('cols').className='';$('cols').innerHTML=`<div class="fuga dmq"><button class="tdm" data-p="d"><strong>Tentar domar</strong><small>${pct(ch)} de chance</small></button><button data-p="v"><strong>Derrotar</strong><small>ganhar pedaços</small></button><button data-p="f"><strong>Fugir</strong><small>a caça acaba aqui</small></button></div>`;msg(`<b style="color:#7dffa8">${nomeMon(mo)} está quase sem vida</b>${n>1?`Você tem ${n} tentativas.`:'É a sua última tentativa.'}${E.eu.arma==='doma'?'':' O cajado de adestramento ajuda muito.'}`);go('O que você vai fazer?',false);const v=await escolhe(false);E.fase='revela';colunas();botao();return v},
 tentaD=async()=>{const mo=E.mon,X=E.eu,[x,y]=ponto('mon'),g=$('mon'),i=(mo.dt||0)%3,ch=M.chD(X,mo.c);mo.dt=(mo.dt||0)+1;E.vez=-1;msg(`<b>Tentativa ${mo.dt} de ${M.DOMT}</b>${pct(ch)} de chance.`);toca('carga');
  for(let k=0;k<3;k++){onda(x,y,'#7dffa8',150-k*30);await T(260)}
  if(Math.random()<ch){mo.dom=1;toca('ganhou');faisca(x,y,'#7dffa8',50,11);onda(x,y,'#ffd663',170);msg(`<b style="color:#7dffa8">Você domou ${nomeMon(mo)}</b>Ela vai para a Casa das criaturas.`);if(g&&!calmo)await g.animate([{filter:'brightness(1)'},{filter:'brightness(1.9) drop-shadow(0 0 16px #7dffa8)'},{filter:'brightness(1)'}],{duration:900}).finished.catch(()=>{});await T(700);mo.vida=0;return true}
  numero(x,y-30,'escapou','#ffc0b2',1);toca('perdeu');if(mo.dt>=M.DOMT){mo.dq=false;msg(`<b>${nomeMon(mo)} não deixa mais você chegar perto</b>Agora só dá para derrotar.`);await T(1100)}else msg('<b>Ela escapou</b>E ataca.');await T(420);
  const f=Math.round(mo.dano*(mo.fg?mo.fg[i]:1))+fs[i],r=M.golpeia(1,4,mo,X,f,0);await bote(mo,'eu',r.leva);if(r.bl){bateEsc('eu','primo');M.quebra(X);const[a,b]=ponto('eu');onda(a,b,'#ffd663',120);numero(a,b-10,'bloqueou','#ffd663',1);vidas();await T(900);return false}if(r.cou){X.cour-=r.cou;await cobriu('eu',r.cou)}const q=Math.min(r.leva,X.vida);foto();const vv=M.tira(X,q),[A,B]=ponto('eu');desce('eu',q);if(vv)setTimeout(()=>segunda('eu'),350);toca('b'+mo.el);parte(mo.el,A,B,8,30);if(q)numero(A,B-10,'−'+q,COR[mo.el]);else if(!r.cou)numero(A,B-10,'0','#c9d6e2');vidas();treme(q>8);await T(700);if(vv)await T(1200);await trocaC();VIS=null;return X.vida<=0};
 let ultF=-1;const ataca=async rapido=>{""")
r("if(await golpe(i,rapido)){i++;break}","if(await golpe(i,rapido)){i++;break}if(!rapido&&mo.dq&&querDm(mo)){i++;await T(500);break}")
r("if(fg)lg.f=ultF;if(m1.vida<=0||E.eu.vida<=0||fg)break;","if(fg)lg.f=ultF;let fgd=fg;if(!fg&&E.eu.vida>0&&querDm(m1)){let v;while(querDm(m1)&&E.eu.vida>0){v=await pedeD(m1);if(v!=='d')break;if(await tentaD())break}if(v==='f')fgd=true;else if(v==='v'){m1.dq=false;m1.dv=1}if(!fgd&&m1.vida>0&&E.eu.vida>0){leva(++n);levas[n].seu=1;E.fase='rola';colunas();botao();msg(`<b>${v==='v'?'Agora é para vencer':'A luta continua'}</b>Mais três dados.`);continue}}if(m1.vida<=0||E.eu.vida<=0||fgd)break;")
# o automático nunca doma: vence e segue
r("AUC.fg&&auPc(X)<AUC.fg?'f':'s'}","AUC.fg&&auPc(X)<AUC.fg?'f':q('.dmq')?'v':'s'}")
# o que ela deixa: domada não solta pedaços
r("esp=X.jo?M.espolio(X):null;","dmd=mo.dom&&X.jo&&M.doma(X.jo,mo),esp=X.jo&&!mo.dom?M.espolio(X):null;")
r("esp.eqn=M.ganhaQ(X.jo,esp.eq)}","esp.eqn=M.ganhaQ(X.jo,esp.eq);if(mo.c===2){esp.dm=1;X.jo.ped.doma=(X.jo.ped.doma||0)+1}}else if(dmd)guardaJ();")
r("'Era a última.'}`);if(esp)","'Era a última.'}${dmd?` ${nomeMon(mo)} espera na Casa das criaturas.`:''}`);if(esp)")
i=t.index("const espolioH=");j=t.index("</span>`:''}`:`<em>",i);t=t[:j]+"""</span>`:''}${z.dm?`<span style="--c:${ARMA.doma[2]}">${icoA('cajdoma','zc')}<b>Adestramento</b><small>${X.jo.ped.doma||0} de ${M.custoJ(X.jo,'doma')??0}</small></span>`:''}`:`<em>"""+t[j+len("</span>`:''}`:`<em>"):]
# ferreiro, bag e folha do cajado
r("M.CAJADOS.map(k=>tile(k,ARMA[k][0],'caj'+k,ARMA[k][2],subG(j.caj[k]||0,M.custoJ(j,k),j.ped[k]||0),M.podeJ(j,k),j.arma===k)).join('')}</div>`:abaF","[...M.CAJADOS,'doma'].map(k=>tile(k,ARMA[k][0],'caj'+k,ARMA[k][2],subG(j.caj[k]||0,M.custoJ(j,k),j.ped[k]||0),M.podeJ(j,k),j.arma===k)).join('')}</div>`:abaF")
r("v={caj:M.CAJADOS.some(","v={caj:[...M.CAJADOS,'doma'].some(")
r("const cj=M.CAJADOS.map(k=>{const n=","const cj=[...M.CAJADOS,'doma'].map(k=>{const n=")
r("L=M.CAJADOS.filter(k=>j.caj[k]).sort(","L=[...M.CAJADOS,'doma'].filter(k=>j.caj[k]).sort(")
r("M.podeQ(j,k))||M.CAJADOS.some(k=>M.podeJ(j,k))||Object.keys(DEFJ)","M.podeQ(j,k))||[...M.CAJADOS,'doma'].some(k=>M.podeJ(j,k))||Object.keys(DEFJ)")
# defesa do reino: criatura vem domada; dragão continua por moedas
r("tem=selG<n,g=tem?j.gd[selG]:{...novoG,f:0,v:0,a:0,d:0},","tem=selG<n,dm=!tem&&j.dom[selD],g=tem?j.gd[selG]:dm||{...novoG,c:'drag',f:0,v:0,a:0,d:0},")
r("i===n&&cu?cu+' moedas'","i===n&&cu&&!dm?cu+' moedas'")
r("let selG=0,novoG=","let selD=-1,selG=0,novoG=")
i=t.index("""<div class="els" role="radiogroup" aria-label="Elemento">""");j=t.index("</div></div>${topoR('reino')}",i);z=t[i:j]
k=z.index("""<div class="els dois" """);els=z[:k]
t=t[:i]+"""${g.c==='drag'?`"""+els+"""`:''}${tem?'':`<div class="fila dms" role="radiogroup" aria-label="Quem vai defender">${[{c:'drag',el:novoG.el,f:0},...j.dom].map((q,i)=>`<button role="radio" data-g="t${i-1}" aria-checked="${i-1===selD||i===0&&!dm}" style="--c:${COR[q.el]}" aria-label="${nomeG(q)}"><img src="arte/${figG(q)}.webp" alt=""><small>${i?nomeG(q):'Dragão'}</small></button>`).join('')}</div>${j.dom.length?'':'<p class="pcl">Dome criaturas nas caçadas para elas defenderem o reino.</p>'}`}"""+t[j:]
r("${!tem?`Chamar ${nomeG(g)}`","${dm?nomeG(g):!tem?`Chamar ${nomeG(g)}`")
r("${!tem?'Ela entra no fim da fila.","${dm?'Domada por você. Ela entra no fim da fila, de graça.':!tem?'Ela entra no fim da fila.")
r(""":`<button class="go" data-a="chamag\"""",""":dm?'<button class="go" data-a="poeg">Pôr na defesa</button>':`<button class="go" data-a="chamag\"""")
r("""'<button class="go" data-a="reino">Pronto</button>'""","""`<div class="dj">${g.c==='fera'?'<button class="go leve2" data-a="tirag">Tirar da defesa</button>':''}<button class="go" data-a="reino">Pronto</button></div>`""")
r("else if(q[0]==='c')g.c=q.slice(1);","else if(q[0]==='t'){selD=+q.slice(1)}")
r("else if(a==='chamag'){","else if(a==='poeg'){if(M.poeDom(H.j,selD)){salvaJ();toca('rugido');selG=H.j.gd.length-1;selD=-1}bichoJ()}else if(a==='tirag'){if(M.tiraDom(H.j,selG)){salvaJ();toca('toque');selG=0}bichoJ()}else if(a==='chamag'){")
r("</style>",""".extra button.domb{border-color:#7dffa8;color:#7dffa8}.extra button.domb[aria-pressed=true]{background:#7dffa8;color:#06181e}.extra:has(.domb) .ico{display:none!important}.fuga.dmq{grid-template-columns:1fr 1fr}.fuga .tdm{grid-column:1/-1;background:linear-gradient(#a8ffc6,#4fdc86)!important;color:#06281a!important;border-color:#fff!important;min-height:84px}.fuga.dmq button:not(.tdm){background:#0d2b33!important;color:#e8dcc0!important;border:2px solid #ffffff2e!important;box-shadow:none!important;min-height:62px}.fuga.dmq button:not(.tdm) small{color:#a9c3bd!important}.fuga.dmq button:not(.tdm) strong{font-size:23px}.fuga .tdm strong{font-size:34px}.fuga .tdm small{color:#06281a!important;font-size:16px}.dms{margin-top:10px;grid-template-columns:repeat(4,minmax(0,1fr))}.dms button[aria-checked=true]{outline:3px solid #fff;outline-offset:-1px}.dms small{line-height:1.05}
</style>""")
open(F,'w').write(t)
