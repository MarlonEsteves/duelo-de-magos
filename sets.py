# quinze sets completos: 4 de elemento, 9 de classe e 2 de cajado, com 6 peças cada; os rivais da história também vestem sets
D='/home/user/duelo/'
def abre(f):
    global t,F;F=D+f;t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:130]);t=t.replace(a,b)
def corta(a,b,novo):
    global t;assert t.count(a)==1,(t.count(a),a);i=t.index(a);e=t.index(b,i);t=t[:i]+novo+t[e:]
abre('regras.js')
corta(" EQP:{chapeu0"," custoQ(j,k)",""" // set: '0' a '3' = elemento, nome de classe ou nome de cajado. Uma peça de cada lugar em cada set, com a chave lugar+set
 EQC:['0','1','2','3','feiticeiro','druida','guardiao','arcanista','xama','alquimista','necromante','cronomante','bruxo','critico','vampiro'],EQK:{chapeu:0,colar:1,bota:2,roupa:3,anel:4,livro:4},
 get EQP(){const z={};for(const c of this.EQC)for(const s of this.EQS)z[s+c]={s,c,k:this.EQK[s],el:+c<4?+c:null};Object.defineProperty(this,'EQP',{value:z});return z},
 EQV0:{bota:'bota1',roupa:'roupa0',anel:'anel3',livro:'livro2'},
 // só números inteiros, o menor é 1. Do C 1 ao EX: V vida (sobe em todo nível), E ataque do elemento, A ataque em tudo, H segura o elemento, T segura tudo, C força do cajado, P força da classe
 EQX:{V:{chapeu:[1,16],colar:[1,16],bota:[2,17],roupa:[3,33],livro:[1,16],anel:[1,16]},E:[1,4],A:[1,2],H:[1,3],T:[1,2],C:{critico:[1,8],vampiro:[1,2]}},EQAT:['colar','livro','anel'],
 // completando 3 e 6 peças
 EQ3:{e:['H',1,5],c:['P',1,2],critico:['C',2,10],vampiro:['C',1,2]},EQ6:{e:['E',1,5],c:['P',1,3],critico:['C',3,14],vampiro:['C',1,3]},EQPM:{druida:2,arcanista:2,necromante:2,bruxo:3,xama:6},
 pesoQ(a,b,g){return Math.max(1,Math.round(a+(b-a)*(g-1)/15))},
 tipoS(c){return +c<4?'e':this.CAMINHOS.includes(c)?'c':c},
 // toda peça dá vida e mais uma coisa. Colar, grimório e anel são de ataque; chapéu, túnica e botas, de defesa
 atrQ(k,g){const p=this.EQP[k],t=this.tipoS(p.c),x=this.EQX,at=this.EQAT.includes(p.s),q=t==='e'?at?'E':'H':t==='c'?at?'A':'T':at?'C':'A';return[['V',this.pesoQ(...x.V[p.s],g)],[q,this.pesoQ(...(q==='C'?x.C[t]:x[q]),g)]]},
 bonusS(c,n,g){const[q,a,b]=(n===3?this.EQ3:this.EQ6)[this.tipoS(c)];return[q,this.pesoQ(a,b,g)*(q==='P'&&this.EQPM[c]||1)]},
 // peças vestidas de um set e o nível dele, que é o da peça mais fraca
 vestidoS(j,c){const l=this.EQS.map(s=>j.us?.[s]).filter(k=>k&&this.EQP[k]?.c===c&&j.eq?.[k]);return{n:l.length,g:l.length?Math.min(...l.map(k=>j.eq[k])):0}},
 vesteS(j,c){for(const s of this.EQS)if(j.eq[s+c])j.us[s]=s+c},
 // o que cai no reino k de um monstro do elemento el: a peça do elemento e, às vezes, uma de classe ou de cajado
 EQRARO:.25,eqDe(k,el,j,rnd=Math.random){const l=this.EQS.filter(s=>this.EQK[s]===k),s=l[Math.floor(rnd()*l.length)];return s+(j&&rnd()<this.EQRARO?j.cam&&rnd()<.5?j.cam:['critico','vampiro'][Math.floor(rnd()*2)]:el)},
""")
r("for(const k in this.EQP){const g=Math.min(16,Math.floor(+o.eq?.[k])||0),n=Math.floor(+o.eqp?.[k])||0;if(g>0)eq[k]=g;if(n>0)eqp[k]=n}","for(const k in this.EQP){const a=Object.keys(this.EQV0).find(x=>this.EQV0[x]===k),v=z=>Math.floor(+(o[z]?.[k]??o[z]?.[a]))||0,g=Math.min(16,v('eq')),n=v('eqp');if(g>0)eq[k]=g;if(n>0)eqp[k]=n}")
r("const k=o.us?.[s];if(eq[k]&&this.EQP[k].s===s)us[s]=k","const u=o.us?.[s],k=this.EQV0[u]||u;if(eq[k]&&this.EQP[k].s===s)us[s]=k")
corta(" somaQ(j){"," seguraQ(X",""" somaQ(j){const z={v:0,a:0,d:[0,0,0,0],e:[0,0,0,0],f:{},c:0},poe=(c,[q,v])=>{if(q==='V')z.v+=v;else if(q==='A')z.a+=v;else if(q==='E')z.e[+c]+=v;else if(q==='H')z.d[+c]+=v;else if(q==='T')z.d=z.d.map(x=>x+v);else if(q==='C')z.f[c]=(z.f[c]||0)+v;else if(j.cam===c)z.c+=v};
  for(const s of this.EQS){const k=j.us?.[s],g=j.eq?.[k]||0;if(this.EQP[k]&&g)for(const a of this.atrQ(k,g))poe(this.EQP[k].c,a)}
  for(const c of this.EQC){const{n,g}=this.vestidoS(j,c);if(n>=3)poe(c,this.bonusS(c,3,g));if(n>=6)poe(c,this.bonusS(c,6,g))}return z},
""")
r("X.eqe=q.e.some(x=>x)?q.e:null;","X.eqe=q.e.some(x=>x)?q.e:null;X.eqf=q.f;X.eqc=q.c;")
r(" fc(X,l=X.nl){"," fcQ(X,k){return X.arma===k&&X.eqf?.[k]||0},fc(X,l=X.nl){")
r("Math.round(this.golpe(v,e,A,B)*(this.fc(A)-1)):0","Math.round(this.golpe(v,e,A,B)*(this.fc(A)-1))+this.fcQ(A,'critico'):0",2)
r("(X.arma==='critico'&&v===this.topo(X)?this.fc(X):1)+c)","(X.arma==='critico'&&v===this.topo(X)?this.fc(X):1)+(v===this.topo(X)?this.fcQ(X,'critico'):0)+c)")
r("Math.ceil(r[q]*this.fc(Z)*(this.lugar.vamp||1))","r[q]>0?Math.ceil(r[q]*this.fc(Z)*(this.lugar.vamp||1))+this.fcQ(Z,'vampiro'):0")
r("Math.ceil(d*this.fc(X)*this.VDR)","Math.ceil(d*this.fc(X)*this.VDR)+this.fcQ(X,'vampiro')")
r("Math.max(1,Math.ceil(d*(1-X.eqd[e])-1e-9))","Math.max(1,d-X.eqd[e])")
# força da classe
r("pcl(X,l){return l[Math.max(0,X.level-3)]}","pcl(X,l){return this.masC(X,l[Math.max(0,X.level-3)])},masC(X,v){return v>0&&X.eqc?v+X.eqc:v}")
r("return Math.min(this.CROM,this.CRO0+this.CROK*(X.r0||0))","return this.masC(X,Math.min(this.CROM,this.CRO0+this.CROK*(X.r0||0)))")
r("return this.XFO*(X.nfo||0)+","return this.masC(X,this.XFO*(X.nfo||0))+")
r("this.alq(X)?this.XCA*(X.nca||0)-","this.alq(X)?this.masC(X,this.XCA*(X.nca||0))-")
i=t.index('ANV',t.index('ANV')+3);print('ANV',t[i-120:i+60])
# os rivais ficam mais fortes pelo que vestem, e não por um número escondido
corta(" RIVJ:{","\n"," RIVJ:{1:{},3:{},5:{nl:1},7:{nl:1},9:{nl:2},11:{nl:1},13:{nl:3},15:{nl:3},17:{nl:3},19:{nl:1}},")
r("j.cam=this.CAMR[p]||null;const X=this.veste(j);X.vida=X.max=Math.round(X.max*d.f*(1+this.EQF*p));return X","j.cam=this.CAMR[p]||null;const[c,q,g]=this.trajeR(p,rnd);for(const s of this.EQS.slice(0,q))j.eq[s+c]=g,j.us[s]=s+c;const X=this.veste(j);X.trj=[c,q,g];return X")
r(" // o rival daquela fase:",""" // o que o rival veste: o mestre, o set da classe dele; o aluno, peças de um elemento. Cada reino tem peças melhores que o anterior
 nivR(p){return this.NVF[p]+(p%4===3?1:0)},TRJG:[1,3,5,6,6],trajeR(p,rnd=Math.random){const k=p>>2;return this.CAMR[p]?[this.CAMR[p],6,this.TRJG[k]+(k?1:0)]:[String(Math.floor(rnd()*4)),Math.min(6,k+3),this.TRJG[k]]},
 // o rival daquela fase:""")
open(F,'w').write(t)

abre('regras.js')
r("vidaAn(X){return Math.round(X.max/this.XAV*this.ANV)}","vidaAn(X){return this.masC(X,Math.round(X.max/this.XAV*this.ANV))}")
open(F,'w').write(t)
abre('index.html')
r("segurou ${pcE(X.eqd[el])}.","segurou ${X.eqd[el]}.")
corta("const EQN={","\n LUGE=","""const SETN={'0':'de Água','1':'de Fogo','2':'de Ar','3':'de Terra',feiticeiro:'do Feiticeiro',druida:'do Druida',guardiao:'do Guardião',arcanista:'do Arcanista',xama:'do Xamã',alquimista:'do Alquimista',necromante:'do Necromante',cronomante:'do Cronomante',bruxo:'do Bruxo',critico:'do Assassino',vampiro:'do Vampiro'},corS=c=>+c<4?COR[c]:ARMA[c]?ARMA[c][2]:CAM[c][2],
 EQN=Object.fromEntries(Object.keys(M.EQP).map(k=>{const p=M.EQP[k];return[k,[({chapeu:'Chapéu',colar:'Colar',roupa:'Túnica',bota:'Botas',livro:'Grimório',anel:'Anel'})[p.s]+' '+SETN[p.c],corS(p.c)]]})),""")
corta(" fazQ=(k,g)=>"," // as caças onde a peça cai",""" // um atributo em palavras. c = set
 fazA=(c,[q,v])=>q==='V'?`+${v} de vida`:q==='A'?`+${v} em todo golpe`:q==='E'?`+${v} nos golpes de ${M.NOME[c]}`:q==='H'?`golpes de ${M.NOME[c]} tiram ${v} a menos`:q==='T'?`todo golpe tira ${v} a menos`:q==='P'?`+${v} ${FORCAS[c]}`:c==='critico'?`+${v} no crítico do cajado Assassino`:`+${v} na cura do cajado Vampiro`,
 FORCAS={feiticeiro:'no ataque do Feiticeiro',druida:'na cura do Druida',guardiao:'na defesa do Guardião',arcanista:'no terceiro dado do Arcanista',xama:'na vida do animal do Xamã',alquimista:'nas poções do Alquimista',necromante:'no golpe do espírito',cronomante:'no poder do tempo',bruxo:'na maldição do Bruxo'},
 fazQ=(k,g)=>M.atrQ(k,g).map(a=>fazA(M.EQP[k].c,a)).join(' e '),
""")
r("f.t==='caca'&&f.el.some(e=>M.eqDe(f.k,e)===k)?i:-1","f.t==='caca'&&f.k===M.EQP[k].k&&(M.EQP[k].el==null||f.el.includes(M.EQP[k].el))?i:-1")
r("soltaQ=f=>[...new Set(f.el.map(e=>M.eqDe(f.k,e)))]","soltaQ=f=>[...new Set(f.el.flatMap(e=>M.EQS.filter(s=>M.EQK[s]===f.k).map(s=>s+e)))],caiQ=k=>{const p=M.EQP[k],R=REINO[p.k],o=ondeQ(k),q=Object.values(M.CAMR).indexOf(p.c);return p.el!=null?o.length?`Cai dos monstros: ${o.map(i=>FASES[i].nome).join(' e ')}, ${R.nome}.`:`Cai dos monstros de ${M.NOME[p.el]} nos duelos ${R.do}.`:`Cai às vezes de qualquer monstro ${R.do}${M.CAMINHOS.includes(p.c)?`, para quem é ${CAM[p.c][0]}`:''}.${q>=0?` ${REINO[q].mestre} também solta.`:''}`}")
r("`Cai dos monstros: ${o.map(i=>FASES[i].nome).join(' e ')}, ${REINO[M.EQP[k].k].nome}.`","caiQ(k)")
r("else li=Object.keys(M.EQP).filter(k=>M.EQP[k].s===s).map(","else li=Object.keys(M.EQP).filter(k=>M.EQP[k].s===s&&(j.eq[k]||M.EQP[k].el!=null||M.EQP[k].c===j.cam||ARMA[M.EQP[k].c])).sort((a,b)=>(j.us[s]===b)-(j.us[s]===a)||!!j.eq[b]-!!j.eq[a]).map(")
# drops
r("esp.eq=M.eqDe(FASES[E.fs].k,mo.el);","esp.eq=M.eqDe(FASES[E.fs].k,mo.el,X.jo);")
r("0,M.igual?()=>srt[j++]:Math.random):null});pinta();vidas();","0,M.igual?()=>srt[j++]:Math.random):null});if(E.eu.jo&&esp[0]){esp[0].eq=M.eqDe(FASES[E.fs].k,par[0].el0??par[0].el,E.eu.jo);esp[0].eqn=M.ganhaQ(E.eu.jo,esp[0].eq)}pinta();vidas();")
r("if(lvc)M.livro(jc,lvc);","if(lvc)M.livro(jc,lvc),M.ganhaQ(jc,M.EQS[Math.floor(Math.random()*6)]+lvc);")
# tela dos sets
r("<h3>Vai com você para a luta <small>","${botS(j)}<h3>Vai com você para a luta <small>")
r("</div>${G.length?`<div class=\"gci dep","</div>${abaI==='eq'?botS(j):''}${G.length?`<div class=\"gci dep")
r("// no fim da fase: o que foi para o depósito","""// os sets: o que está vestido de cada um, o bônus de 3 e de 6 peças
const usoS=j=>M.EQC.map(c=>[c,M.vestidoS(j,c)]).filter(x=>x[1].n).sort((a,b)=>b[1].n-a[1].n),botS=j=>{const l=usoS(j).slice(0,2);return`<button class="stb" data-a="sets"><span>${l.length?l.map(([c,v])=>`<b style="color:${corS(c)}">Set ${SETN[c]} ${v.n} de 6</b>`).join(''):'<b>Sets</b>'}</span><u>Ver os sets</u></button>`};
function setsJ(){const j=H.j=pegaJ(),rol=$('folq')?.querySelector('ul')?.scrollTop||0,li=c=>{const v=M.vestidoS(j,c),t=M.EQS.filter(s=>j.eq[s+c]).length,g=v.g||1;return`<li class="uq stl" style="--c:${corS(c)}"><div class="stt"><b>Set ${SETN[c]}</b><small>${v.n?`vestindo ${v.n} de 6`:t?`você tem ${t} de 6`:'nenhuma peça ainda'}</small>${t>v.n?`<button class="go" data-vs="${c}">Vestir</button>`:v.n===6?'<em>Completo</em>':''}</div><div class="sti">${M.EQS.map(s=>`<img class="${j.us[s]===s+c?'us':j.eq[s+c]?'':'nt'}" src="arte/q_${s+c}.webp" alt="${EQN[s+c][0]}" loading="lazy">`).join('')}</div>${[3,6].map(n=>`<small class="stk${v.n>=n?' ok':''}"><b>${n} peças</b> ${fazA(c,M.bonusS(c,n,g))}</small>`).join('')}</li>`},
 o=M.CAMINHOS.filter(c=>c!==j.cam),h=(t,l)=>l.length?`<li class="sth">${t}</li>`+l.map(li).join(''):'';
 folhaT('Sets',`<li class="sth sm">Junte 3 ou 6 peças do mesmo set para ganhar o bônus, ou misture como quiser. O bônus cresce com o nível da peça mais fraca do set.</li>`+h('Elementos',['0','1','2','3'])+h('Sua classe',j.cam?[j.cam]:[])+h('Cajados',['critico','vampiro'])+h(j.cam?'Outras classes':'Classes',o));$('folq').querySelector('ul').scrollTop=rol}
app.addEventListener('click',ev=>{const b=ev.target.closest('button');if(!b||b.disabled)return;if(b.dataset.a==='sets'){toca('toque');setsJ()}else if(b.dataset.vs){M.vesteS(H.j,b.dataset.vs);salvaJ();toca('bom');app.querySelector('.bagj')?bolsaJ():pintaQ();setsJ()}});
// no fim da fase: o que foi para o depósito""")
r("</style>",""".stb{display:flex;align-items:center;justify-content:space-between;gap:10px;width:100%;min-height:46px;margin:10px 0 0;padding:6px 12px;border-radius:12px;border:2px solid #c9944288;background:#06222ad9;color:#fff;font:600 14.5px/1.2 Barlow,sans-serif;cursor:pointer;text-align:left}.stb span{display:flex;flex-wrap:wrap;gap:2px 14px}.stb b{font:700 20px/1 Teko,sans-serif}.stb u{text-decoration:none;color:#ffd663;white-space:nowrap}.gci.dep{margin-top:12px}
#folq li.stl{display:grid;gap:6px;border:2px solid color-mix(in srgb,var(--c) 45%,#12333c);padding:9px 10px}.stt{display:flex!important;align-items:center;gap:10px;min-height:38px}.stt b{font:700 22px/1 Teko,sans-serif;color:var(--c)}.stt small{flex:1;font-size:13.5px}.stt .go{width:auto!important;min-height:38px!important;margin:0;padding:4px 14px 0!important;font-size:20px!important}.stt em{font:600 14px Barlow,sans-serif;color:#7dffa8}.sti{display:grid!important;grid-template-columns:repeat(6,1fr);gap:5px!important}.sti img{width:100%!important;height:auto!important;aspect-ratio:1;border-radius:8px;border:2px solid #ffffff2e;object-fit:cover}.sti img.nt{filter:grayscale(1) brightness(.45)}.sti img.us{border-color:var(--c);box-shadow:0 0 8px var(--c)}#folq .stk{font-size:14px;line-height:1.25;color:#9fb8b2;display:block}.stk b{display:inline!important;font:600 14px Barlow,sans-serif!important;color:inherit!important;margin-right:4px}#folq .stk.ok{color:#7dffa8}#folq ul:has(.stl){grid-auto-rows:max-content}#folq .stt em{padding:0;font-size:19px}#folq li.sth{display:block;align-self:start;height:max-content;background:none;border:0;padding:8px 2px 0;font:700 21px/1 Teko,sans-serif;color:#ffe9a8;min-height:0;text-align:left}#folq li.sth.sm{font:500 14.5px/1.35 Barlow,sans-serif;color:#cfe0db;padding-top:0}
</style>""")
# livro da biblioteca
corta(" roup:{t:'Roupas de mago'"," forja:{t:"," roup:{t:'Os sets',i:'q_roupa0',c:'#1f5a6b',g:2,p:[['Como funciona','<p>Um set tem seis peças: chapéu, colar, túnica, botas, grimório e anel.</p><p>Toda peça dá vida e mais uma força. Com 3 peças do mesmo set você ganha um bônus. Com as 6, ganha outro maior. Também dá para misturar sets.</p>'],['De elemento',`<p>${['0','1','2','3'].map(c=>`<img class=\"lfi m\" src=\"arte/q_chapeu${c}.webp\" alt=\"\">`).join('')}</p><p>Aumentam o ataque de um elemento e seguram os golpes dele.</p><p>Caem dos monstros daquele elemento.</p>`],['De classe',`<p>${im('q_roupaguardiao')}</p><p>Deixam a sua classe mais forte e seguram um pouco de todo golpe. O bônus só vale para quem é daquela classe.</p><p>Caem às vezes dos monstros, e os mestres soltam peças da classe deles.</p>`],['De cajado',`<p>${im('q_colarcritico')}</p><p>O do Assassino aumenta o crítico, e o do Vampiro aumenta a cura. O bônus só vale com o cajado na mão.</p><p>Caem às vezes de qualquer monstro.</p>`],['Onde caem',`<p>${[0,1,2,3,4].map(k=>`<b>${REINO[k].nome}:</b> ${M.EQS.filter(s=>M.EQK[s]===k).map(s=>LUGE[s].toLowerCase()).join(' e ')}.`).join('<br>')}</p>`],['Os rivais','<p>Os magos da história também vestem peças. Quanto mais longe você vai, melhores são as deles. Os mestres usam o set da própria classe.</p>'],['Onde valem','<p>Os sets valem na história, no boss e nos reinos.</p><p>No PVP todo mundo começa igual: ninguém leva nada evoluído.</p>']]},\n")
r("`Duelo curto. ${JEITO[lugarF(f)][0]}`","`Duelo curto. ${JEITO[lugarF(f)][0]} ${trajeF(f)}`")
r("textoF=f=>","trajeF=f=>{const p=pJ(f),[c,n,g]=M.trajeR(p,()=>0),nv=`Level ${M.nivR(p)}. `;return nv+(f.t==='mestre'?`Veste ${n===6?'o set completo':n+' peças do set'} ${SETN[c]}, ${GR(g)}.`:`Veste ${n} peças de um elemento, ${GR(g)}.`)},textoF=f=>")
r("Classe: ${CAM[M.CAMR[pJ(f)]][0]}.`:''} Vença","Classe: ${CAM[M.CAMR[pJ(f)]][0]}. ${trajeF(f)}`:''} Vença")
r("VERP=34","VERP=35")
open(F,'w').write(t)
