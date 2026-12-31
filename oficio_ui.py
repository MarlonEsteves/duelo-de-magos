import re
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:170]);t=t.replace(a,b)
r("VERP=36","VERP=37")
# ---- nada de montar nem melhorar na luta da história: só o ferreiro
a=t.index("// história: montar ou melhorar um cajado ali mesmo");b=t.index("async function montar(){");t=t[:a]+t[b:]
r("if(m.jo)await montaJ();","")
r("OP('mon','Montar e melhorar itens',SN)","OP('mon','Montar e melhorar no ferreiro',SN)")
r("const k=Object.keys(M.EQP).find(k=>M.podeQ(j,k));if(!k||!M.melhoraQ(j,k))break}","const k=M.EQS.map(s=>j.us[s]).find(k=>k&&M.podeQ(j,k));if(!k||!M.melhoraQ(j,k))break}")
r("const k=M.CAJADOS.find(k=>M.podeJ(j,k));if(!k||!M.forjaJ(j,k))break}","const f=auCaj(j,i),k=[...new Set([f,j.arma,...M.CAJADOS])].find(k=>k&&(!j.caj[k]||k===f||k===j.arma)&&M.podeJ(j,k));if(!k||!M.forjaJ(j,k))break}")
# ---- o que falta e o que custa
r("const tileQ=s=>{","""// o par que falta, o que sai e o preço do ferreiro
const parK=(j,k)=>M.EQP[k]?[j.eq[k]||0,M.custoQ(j,k),j.eqp[k]||0]:ARMA[k]?[j.caj[k]||0,M.custoJ(j,k),j.ped[k]||0]:[j.mel[k]||0,M.custoE(j,k),M.temE(j,k)||0],
 figK=k=>M.EQP[k]?`<img ${pecaI(k)} alt="">`:icoA(ARMA[k]?'caj'+k:DEFJ[k][1],ARMA[k]?'zc':''),
 fusH=(j,k)=>{const[g,c,n]=parK(j,k),p=M.pagaF(j,k);if(c==null)return'';const m=Math.min(n,c),x=(v,y)=>`<i class="fx">${figK(k)}${GRb(v)}${y||''}</i>`;
  return`<div class="fus">${g?x(g)+'<b>+</b>'+x(g,`<em class="${m<c?'nao':''}">${m} de ${c}</em>`):x(1,`<em class="${m<c?'nao':''}">${m} de ${c}</em>`)}<b>=</b>${x(g+1)}<span><u class="${j.moedas<p.m?'nao':''}">${MOE(p.m)}</u>${p.c?`<u class="${j.ce[p.e]<p.c?'nao':''}">${p.c} ${p.c>1?'cristais':'cristal'} de ${M.NOME[p.e]}</u>`:''}</span></div>`},
 // o texto do botão do ferreiro
 falF=(j,k)=>{const p=M.pagaF(j,k);return j.moedas<p.m?'Faltam moedas':j.ce[p.e]<p.c?`Falta cristal de ${M.NOME[p.e]}`:''},
 parT=(j,k)=>{const[g,c,n]=parK(j,k);return c==null?'Nível máximo.':g<2?`Para melhorar, junte mais um ${GR(1)}. Você tem ${n}.`:`Para melhorar, junte mais um ${GR(g)}, que se faz com ${c} ${GR(1)}. Você tem ${n}.`},
 cofreH=j=>`<p class="cofre"><b class="mo">${MOE(j.moedas)}</b>${[0,1,2,3].map(e=>`<span aria-label="${j.ce[e]} de ${M.NOME[e]}">${icoE(e)}${j.ce[e]}</span>`).join('')}</p>`;
const tileQ=s=>{""")
r("</style>",""".fus{display:flex;align-items:center;justify-content:center;gap:5px;flex-wrap:wrap}.fus .fx{position:relative;font-style:normal;width:56px;height:62px;border-radius:9px;overflow:hidden;background:#04121a;border:1.5px solid #ffffff38;display:block}.fus .fx img{width:100%;height:100%;object-fit:cover;display:block}.fus .fx img.zc{object-position:50% 3%;padding:0 9px;box-sizing:border-box}.fus .fx .rr{position:absolute;left:2px;top:2px;font-size:12px;padding:2px 4px 0}.fus .fx em{position:absolute!important;left:0;right:0;bottom:0;font:600 12px/17px Barlow,sans-serif!important;font-style:normal;text-align:center;background:#04121ae6;color:#7dffa8!important;padding:0!important}.fus>b{font:700 24px/1 Teko,sans-serif!important;color:#fff!important}.fus>span{display:grid;gap:3px;margin-left:8px;text-align:left}.fus u{text-decoration:none!important;font:600 14.5px/1.2 Barlow,sans-serif;color:#ffe9a8!important}.fus .fx em.nao,.fus u.nao{color:#ff9d86!important}#folq li>.fus{grid-column:1/-1;display:flex;gap:5px;border-top:1px solid #ffffff1f;padding-top:8px}.cofre{display:flex;justify-content:center;align-items:center;gap:13px;margin:0 0 10px;font-size:17px;flex-wrap:wrap}.cofre .mo{font:700 23px/1 Teko,sans-serif;color:#ffd663}.cofre span{display:flex;align-items:center;gap:4px;font-weight:600}.cofre .crr{width:15px;height:21px}.cofre .crr svg{width:15px;height:21px;filter:none}.vgr{margin-top:12px}.vgr .ci{aspect-ratio:1/1.12}.ci.usv{border-color:#ffd663}.ci .euv{position:absolute;right:4px;top:4px;font:600 10.5px/15px Barlow,sans-serif;background:#ffd663;color:#06181e;border-radius:5px;padding:0 5px;font-style:normal}#folq ul:has(.fus){grid-auto-rows:max-content}
</style>""")
# ---- a folha do lugar do corpo
r("${j.arma===k?'<em>Em uso</em>':`<button class=\"go\" data-qu=\"${k}\">Usar</button>`}</li>`).join('')","<div>${j.arma===k?`<em>Em uso</em><button class=\"go leve2\" data-qg=\"${k}\">Guardar</button>`:`<button class=\"go\" data-qu=\"${k}\">Usar</button>`}</div></li>`).join('')")
r("""<small>${cap(fazC(k,j.caj[k]))}.${bw===k""","""<small>${cap(fazC(k,j.caj[k]))}.${j.gu[k]?' No depósito.':''}${bw===k""")
a=t.index("  return`<li class=\"${us?'us':g?'':'fe'}\" style=\"--c:${EQN[k][1]}\">");b=t.index("</li>`}).join('');",a)
t=t[:a]+"""  return`<li class="${us?'us':g?'':'fe'}" style="--c:${EQN[k][1]}"><img ${pecaI(k)} alt=""><span><b>${EQN[k][0]} ${g?GRb(g):''}</b><small>${cap(fazQ(k,g||1))}.${g&&c!=null?` No ${GR(g+1)}, ${fazQ(k,g+1)}.`:''}</small><small class="ond">${j.gu[k]?'No depósito. ':''}${g?modoF&&c!=null?'':parT(j,k):caiQ(k)}</small></span><div>${us?`<em>Em uso</em>${modoF?'':`<button class="go leve2" data-qg="${k}">Guardar</button>`}`:g?`<button class="go leve2" data-qu="${k}">Usar</button>`:''}${g&&c!=null&&modoF?M.parQ(j,k)?`<button class="go" data-qm="${k}" ${falF(j,k)?'disabled':''}>Melhorar</button>`:'':g&&M.parQ(j,k)?'<button class="go" data-a="ferreiro">Ferreiro</button>':''}${(!g||!M.parQ(j,k))&&ab.length?`<button class="leve" data-qc="${ab.at(-1)}">Caçar</button>`:g||ab.length?'':`<em class="fc">${CAD}</em>`}</div>${g&&c!=null&&modoF?fusH(j,k):''}"""+t[b:]
r("else if(q.qm){if(M.melhoraQ","else if(q.qg){M.guardaU(H.j,q.qg);guardaQ();toca('toque');mudouQ()}else if(q.qm){if(M.melhoraQ")
r("if(M.melhoraQ(H.j,q.qm)){if(!H.j.us[M.EQP[q.qm].s])M.usaQ(H.j,q.qm);","if(M.melhoraQ(H.j,q.qm)){")
# ---- lista geral: as cópias soltas viram uma linha própria
a=t.index(" for(const k in M.EQP)p('q:'+k,'eq',");b=t.index("\n",a)
t=t[:a]+""" for(const k in M.EQP){if(j.eq[k])p('q:'+k,'eq',1,EQN[k][0],'q_'+k,EQN[k][1],`${cap(fazQ(k,j.eq[k]))}. ${parT(j,k)}`,j.eq[k]);p('r:'+k,'eq',j.eqp[k]||0,EQN[k][0],'q_'+k,EQN[k][1],`Igual à que você já tem. ${parT(j,k)}`,1)}"""+t[b:]
r("c==null?'O seu cajado já está no nível máximo.':c?`${j.caj[k]?'Melhorar':'Montar'} o cajado gasta ${c}. Você tem ${n}.`:'O cajado está pronto para evoluir no ferreiro.'","j.caj[k]?parT(j,k):'O ferreiro monta o cajado com 1 pedaço.'")
r("j.caj[k]?cap(fazC(k,j.caj[k]))+'.':'',j.caj[k])","j.caj[k]?cap(fazC(k,j.caj[k]))+'. '+parT(j,k):'',j.caj[k])")
r("'Cristal de elemento. Serve para trocar de classe. Cai das criaturas desse elemento.'","'O ferreiro usa para melhorar os itens, e ele também serve para trocar de classe. Cai das criaturas desse elemento.'")
r("${o.q!==''&&(x.n>1||!x.gr)?","${o.q!==''&&(x.n>1||!x.gr||x.k[0]==='r')?")
r("caj:'Monte um cajado no ferreiro com os pedaços que você juntar.',eq:'Chapéus, colares, botas e outras peças caem nas caçadas. Cada reino solta um tipo.',luta:'Escudos e poções que sobram da luta ficam guardados aqui.'","caj:'Nenhum cajado guardado. Os seus estão na bag.',eq:'Nenhuma peça guardada. As suas estão na bag ou no corpo.',luta:'Escudos e poções que não couberem na bag ficam aqui.'")
r("<b>Foi para o depósito</b>","<b>Você ganhou</b>")
r("'novo, já no corpo':'novo, no depósito'","'novo, já no corpo':'novo, na bag'")
r("M.podeQ(X.jo,z.eq)?'dá para melhorar'","M.parQ(X.jo,z.eq)?'dá para melhorar'")
# ---- bag
r("x.g==='eq'&&j.us[M.EQP[x.k.slice(2)].s]!==x.k.slice(2)||x.g==='caj'&&x.k!=='c:'+j.arma)","(x.k[0]==='q'||x.g==='caj')&&!M.emUso(j,x.k.slice(2))&&!j.gu[x.k.slice(2)])")
r(":q('iusa','Usar')}</div>`}",":q('iguar','Guardar',1)+q('iusa','Usar')}</div>`}")
r("Arraste a peça até o mago para vestir. Toque para ver o que ela faz.","Arraste a peça até o mago para vestir. Toque nela para usar ou guardar no depósito.")
# ---- depósito: só o que está guardado
r("const G=L.filter(x=>x.g===abaI),","const G=L.filter(x=>x.g===abaI&&(x.k[0]!=='q'&&x.k[0]!=='c'||j.gu[x.k.slice(2)])).map(x=>x.k[0]==='l'&&x.k!=='l:escudo'?{...x,nd:x.n-M.levaB(j,x.k.slice(2))}:x).filter(x=>x.nd!==0),")
r("G.map(x=>celI(x,{nv:novoI(x)}))","G.map(x=>celI(x,{nv:novoI(x),q:x.nd??x.n}))")
r("""else if(s.g==='caj')b=(j.arma===k?'<span class="emuso">Em uso</span>':bt('iusa','Usar',1))+bt('iferr','Ferreiro');else if(s.g==='eq')b=(j.us[M.EQP[k].s]===k?'<span class="emuso">Em uso</span>':bt('iusa','Usar',1))+bt('iferr','Ferreiro');""","""else if(s.k[0]==='r')b=bt('iferr','Ferreiro');else if(s.g==='caj'||s.g==='eq')b=bt('iferr','Ferreiro',1)+bt('ipeg','Pôr na bag',1)+bt('iusa','Usar');""")
r("<div><b>Depósito</b><p>Tudo que cai nas caçadas e nos duelos vem para cá. Toque em um item para ver o que ele faz.</p></div>","<div><b>Depósito</b><p>O que você guarda fica aqui, junto com pedaços, cristais e livros. Toque em um item para usar ou pôr na bag.</p></div>")
r("s=L.find(x=>x.k===selI);if(!s)selI=null;","s=L.find(x=>x.k===selI&&(abaG==='dep'?x.k[0]!=='q'&&x.k[0]!=='c'||j.gu[x.k.slice(2)]:1));if(!s)selI=null;")
r("else if(a==='iferr'){toca('toque');voltaCd='bolsa';","else if(a==='iguar'){M.guardaU(H.j,k);salvaJ();toca('toque');selI=null;bolsaJ()}else if(a==='ipeg'){M.pegaU(H.j,k);salvaJ();toca('bom');selI=null;bolsaJ()}else if(a==='iferr'){toca('toque');voltaCd='bolsa';")
r("abaF='def',selJ=k;else abaF='eq';forjaJ()}","abaF='def',selJ=k;else abaF='eq';forjaJ();if(M.EQP[k])folhaQ(M.EQP[k].s)}")
r("voltaL='bolsa';abaL='venda';vendK=k;lojaJ()","voltaL='bolsa';abaL='venda';vendK=k;vendA=1;vendQ=1;vendP=M.vale1(k);lojaJ()")
# ---- ferreiro
r("role=\"tablist\">${[['caj','Cajados'],['def','Escudos'],['eq','Mantos']]","role=\"tablist\">${[['caj','Cajados'],['def','Escudos'],['eq','Mantos']]")
r("""${npcQ('ferreiro','c_ferr')}<div class="corpoj">""","""${npcQ('ferreiro','c_ferr')}<div class="corpoj">${cofreH(j)}""")
r("des=s&&caj&&!ok&&M.podeD(j,selJ),\n  v=","par=s&&(caj?M.parJ(j,selJ):M.parE(j,selJ)),des=s&&caj&&!par&&M.parD(j,selJ),fal=s&&s[2]!=null&&falF(j,selJ),\n  v=")
r("(M.temE(j,k)>M.custoE(j,k)+1))","(M.temE(j,k)>M.custoE(j,k)+1))",t.count("(M.temE(j,k)>M.custoE(j,k)+1))"))
a=t.index("${s[2]==null?'<span class=\"emuso\">Nível máximo</span>':`<button class=\"go\" data-jm=");b=t.index("</button>`}</div>`:''}</div></div>`;app.querySelector('.rolo').scrollTop=rol};",a)
t=t[:a]+"""${s[2]==null?'<span class="emuso">Nível máximo</span>':`<button class="go" data-jm="${selJ}" ${(par||des)&&!fal?'':'disabled'}>${!par&&!des?(n=>`${n>1?'Faltam':'Falta'} ${n} ${caj?n>1?'pedaços':'pedaço':n>1?'cópias':'cópia'}`)(s[2]-(caj?j.ped[selJ]||0:M.temE(j,selJ))):fal||(des?`Desmanchar e ${tem?'melhorar':'montar'}`:tem||!caj&&j.mel[selJ]?'Melhorar':'Montar')}"""+t[b:]
r("Você escolhe quais.':''):abaF==='caj'?`Monte e melhore com os pedaços que os monstros soltam. Um cajado tem quinze níveis e termina no EX.`:abaF==='def'?'Cada cópia que você junta deixa o escudo mais forte.':'As peças caem dos monstros. Toque em uma para melhorar.'}</p></div>${s?","Você escolhe quais.':''):'Dois itens iguais viram um do nível seguinte. O trabalho custa moedas e cristais do elemento do item.'}</p></div>${s?fusH(j,selJ):''}${s?")
r("[`${nome}${g?' '+GRb(g):''}`,`${g?cap(a):`Com 1 cópia, ${a}`}","[`${nome}${g?' '+GRb(g):''}`,`${g?cap(a):`Com 1 ${cj?'pedaço':'cópia'}, ${a}`}")
# ---- mercado: tudo que é seu, com usar, guardar e vender
r("let VIZ=null,abaL='compra',vendK=null,","let VIZ=null,abaL='compra',vendA=0,vendK=null,")
r("SOL=n=>M.CRV[n]?CRN[M.CRV[n]][0]:({","SOL=(n,g)=>M.EQP[n]?`${EQN[n][0]} ${GR(g||1)}`:g?`Cajado ${ARMA[n][0]} ${GR(g)}`:n in M.CEV?`Cristal de ${M.NOME[M.CEV[n]]}`:n==='rac'?'Alimento':n==='pesc'?'Selo do silêncio':LUTI[n]&&!DEFJ[n]?LUTI[n][0]:M.CRV[n]?CRN[M.CRV[n]][0]:({")
r("icoV=k=>M.CRV[k]?","icoV=k=>M.EQP[k]?icoA('q_'+k,''):k in M.CEV?icoE(M.CEV[k]):k==='rac'?icoA('i_comida',''):LUTI[k]&&!DEFJ[k]?icoA(LUTI[k][1],''):M.CRV[k]?")
a=t.index(" if(abaL==='venda'){const ks=");b=t.index(" mol('<ul class=\"vit\"></ul>",a)
t=t[:a]+""" if(abaL==='venda'){const L=listaV(j),s=L.find(x=>x.vk===vendK);if(!s){vendK=null;vendA=0}const u=s&&M.emUso(j,s.vk.split('@')[0]),q=s?s.nv:0;vendQ=Math.max(1,Math.min(q,vendQ));const cheia=j.loja.length>=M.LOJAMAX,bt=(a,n,l,d)=>`<button class="go${l?' leve2':''}" data-a="${a}" ${d?'disabled':''}>${n}</button>`;
  mol(`${j.loja.length?`<h3>À venda</h3><ul class="vit">${j.loja.map(x=>`<li>${icoV(x.k)}<span><b>${x.q>1?x.q+' × ':''}${SOL(x.k,x.g)}</b><small>${MOE(x.p)}</small></span><button class="leve" data-ret="${x.i}">Retirar</button></li>`).join('')}</ul>`:''}${L.length?GRV.map(([g,n])=>{const l=L.filter(x=>x.gv===g);return l.length?`<h3>${n}</h3><div class="gci vgr${g==='eq'?' rp':''}">${l.map(x=>{const us=x.vk.includes('@')&&M.emUso(j,x.vk.split('@')[0]);return`<button class="ci${us?' usv':''}" data-vk="${x.vk}" aria-pressed="${vendK===x.vk}" style="--c:${x.c}" aria-label="${x.nm}, ${x.nv}">${icoI(x)}${x.gr?GRb(x.gr):''}${us?'<i class="euv">em uso</i>':x.nv>1||!x.gr?`<em>${x.nv}</em>`:''}<small>${CURTI[x.k]||x.nm}</small></button>`}).join('')}</div>`:''}).join(''):'<p class="avl2">Nada para vender ainda. Os itens caem das criaturas da história.</p>'}`,
   !s?`<div><b>Seus itens</b><p>Toque em um item para usar, guardar ou vender. ${cheia?'Sua loja está cheia.':'Quem compra são os outros jogadores, e as moedas chegam quando alguém comprar.'}</p></div>`:
   vendA&&precisa()?`<div><p>${precisa()}</p></div>${CONTA?'<button class="go" data-a="perfil">Escolher o nome</button>':''}`:
   vendA?`<div class="vq">${q>1?`<span>Quantos</span><button data-v="q-" ${vendQ>1?'':'disabled'} aria-label="Menos">−</button><em>${vendQ}</em><button data-v="q+" ${vendQ<q?'':'disabled'} aria-label="Mais">+</button>`:''}<span>Preço</span><button data-v="p-" ${vendP>1?'':'disabled'} aria-label="Mais barato">−</button><em class="mo">${vendP}</em><button data-v="p+" ${vendP<M.PRMAX?'':'disabled'} aria-label="Mais caro">+</button></div><div class="dj">${bt('mvolta','Voltar',1)}${bt('anuncia',cheia?'Loja cheia':`Vender por ${vendP}`,0,cheia)}</div>`:
   `<div><b>${s.nm}${s.gr?' '+GRb(s.gr):''}</b><p>${s.t}${j.gu[s.vk.split('@')[0]]&&s.vk.includes('@')?' Está no depósito.':''}</p></div><div class="dj">${s.vk.includes('@')?(j.gu[s.vk.split('@')[0]]?bt('mpeg','Pôr na bag',1):bt('mguar','Guardar',1))+(u?'':bt('musa','Usar',1)):M.BAGK.includes(s.vk)?(M.levaB(j,s.vk)?bt('mtira','Guardar',1):'')+(M.levaB(j,s.vk)<M.temB(j,s.vk)&&M.totB(j)<M.BAGM?bt('mpoe','Pôr na bag',1):''):''}${bt('mvend','Vender')}</div>`);return}
"""+t[b:]
r("async function lojaJ(fica){","""// o que a pessoa tem, do jeito que o mercado vende. chave@grau = item inteiro; chave = cópias, pedaços, cristais...
const GRV=[['eq','Peças'],['caj','Cajados'],['ped','Pedaços de cajado'],['luta','Para a luta'],['cri','Cristais e alimento']],listaV=j=>listaI(j).map(x=>{const[p,k]=x.k.split(':'),vk=p==='q'||p==='c'?`${k}@${x.gr}`:p==='e'?'e'+k:p==='x'?'c'+k:k;return{...x,vk,gv:x.g}}).filter(x=>x.vk.includes('@')||M.itemV(x.vk)).map(x=>({...x,nv:x.vk.includes('@')?1:M.qtdV(j,x.vk)})).filter(x=>x.nv>0),
 partV=v=>{const[k,g]=v.split('@');return[k,g?+g:undefined]};
async function lojaJ(fica){""")
r("<p>O que você comprar vai direto para o depósito.</p>","<p>O que você comprar já fica com você.</p>")
r("OFER.push({v:d.id,nome:limpaNome(o.nome)||'Mago',i:x.i,k:x.k,","OFER.push({v:d.id,nome:limpaNome(o.nome)||'Mago',i:x.i,k:x.k,g:x.g,")
r("!M.itemV(x.k)||!/^","!M.itemV(x.k,x.g)||x.g&&x.q!==1||!/^")
r("""li.innerHTML=`${icoV(x.k)}<span><b>${x.q>1?x.q+' × ':''}${SOL(x.k)}</b><small>de""","""li.innerHTML=`${icoV(x.k)}<span><b>${x.q>1?x.q+' × ':''}${SOL(x.k,x.g)}</b><small>de""")
r("z.q===x.q&&z.k===x.k)","z.q===x.q&&z.k===x.k&&z.g===x.g)")
r("M.poeQ(H.j,x.k,x.q);salvaJ();r=`Você comprou ${x.q>1?x.q+' × ':''}${SOL(x.k)}.`","M.poeQ(H.j,x.k,x.q,x.g);salvaJ();r=`Você comprou ${x.q>1?x.q+' × ':''}${SOL(x.k,x.g)}.`")
r("${v.q>1?v.q+' × ':''}${SOL(v.k)}","${v.q>1?v.q+' × ':''}${SOL(v.k,v.g)}")
r("if(vendK){vendQ=1;vendP=M.vale1(vendK)}","vendA=0;if(vendK){vendQ=1;vendP=M.vale1(...partV(vendK))}")
r("vendQ+=s;vendP=vendQ*M.vale1(vendK)","vendQ+=s;vendP=Math.min(M.PRMAX,vendQ*M.vale1(...partV(vendK)))")
r("else if(a==='anuncia'){if(M.anuncia(H.j,CONTA.id.slice(-8).replace(/\\W/g,'')+'-'+Date.now().toString(36),vendK,vendQ,vendP)){salvaJ();toca('moeda');vendK=null}lojaJ(1)}","""else if(a==='anuncia'){const[k,g]=partV(vendK);if(H.j.loja.length<M.LOJAMAX){if(g&&M.emUso(H.j,k))M.guardaU(H.j,k);if(M.anuncia(H.j,CONTA.id.slice(-8).replace(/\\W/g,'')+'-'+Date.now().toString(36),k,vendQ,vendP,g)){salvaJ();toca('moeda');vendK=null;vendA=0}}lojaJ(1)}
 else if(['mvolta','mvend','musa','mguar','mpeg','mpoe','mtira'].includes(a)){const j=H.j,[k]=partV(vendK);vendA=+(a==='mvend');if(a==='musa')ARMA[k]?M.usaJ(j,k):M.usaQ(j,k);else if(a==='mguar')M.guardaU(j,k);else if(a==='mpeg')M.pegaU(j,k);else if(a==='mpoe')M.poeB(j,k);else if(a==='mtira')M.tiraB(j,k);if(a!=='mvolta'&&a!=='mvend')salvaJ();toca(a==='musa'||a==='mpoe'||a==='mpeg'?'bom':'toque');lojaJ(1)}""")
# simulados negociam os itens novos também
r("x.p<=M.vale1(x.k)*x.q*1.1","x.p<=M.vale1(x.k,x.g)*x.q*1.1")
r("M.poeQ(j,x.k,x.q);M.vendeu(MU.s[o].j,x.i);diz(`comprou ${SOL(x.k)} de","M.poeQ(j,x.k,x.q,x.g);M.vendeu(MU.s[o].j,x.i);diz(`comprou ${SOL(x.k,x.g)} de")
r("x.p/(x.q*M.vale1(x.k))","x.p/(x.q*M.vale1(x.k,x.g))")
r("M.poeQ(s.j,x.k,x.q);s.u=[`comprou ${SOL(x.k)} de você`","M.poeQ(s.j,x.k,x.q,x.g);s.u=[`comprou ${SOL(x.k,x.g)} de você`")
r("diz(`vendeu ${SOL(x.k)}`)","diz(`vendeu ${SOL(x.k,x.g)}`)")
# ---- livros
r("<p>Com 1 pedaço, o ferreiro monta o cajado para você. Os outros pedaços do mesmo cajado servem para melhorar. Eles caem dos monstros e ficam no depósito.</p>","<p>Com 1 pedaço, o ferreiro monta o cajado para você. Os pedaços caem dos monstros e ficam no depósito.</p><p>Ninguém monta nem melhora item no meio de uma fase da história. É sempre aqui, e o ferreiro cobra pelo trabalho.</p>")
r("['Raridade','<p>Todo item começa comum, o C. Com cópias, sobe até o nível 5 e depois vira raro, o R.","['Melhorar','<p>Dois itens iguais viram um do nível seguinte. Duas botas C 1 fazem uma C 2. Duas C 2 fazem uma C 3, e assim por diante.</p><p>Você não precisa montar o par aos poucos. Se tiver as cópias, o ferreiro faz tudo de uma vez.</p><p>O trabalho custa moedas e cristais do elemento do item. Item comum custa pouco.</p>'],['Raridade','<p>Todo item começa comum, o C. Sobe até o nível 5 e depois vira raro, o R.")
r("<p>Tudo que cai nas caçadas e nos duelos vai para o depósito, separado por tipo. O que acabou de chegar ganha um ponto verde.</p>","<p>Peças e cajados novos vão para a bag. Toque em um deles para usar ou guardar no depósito.</p><p>Pedaços, cristais e livros ficam sempre no depósito, separados por tipo. O que acabou de chegar ganha um ponto verde.</p>")
r("${k==='primo'?`${Math.round(M.PRIMR[h-1]*100)}%`:f(k,h)}","${k==='primo'?`os outros golpes da rodada vêm ${Math.round(M.PRIMR[h-1]*100)}% mais fracos`:f(k,h)}")
r("?'pronto para montar':","?X.jo?X.jo.caj[z.caj]?'dá para melhorar':'dá para montar':'pronto para montar':")
open(F,'w').write(t)
