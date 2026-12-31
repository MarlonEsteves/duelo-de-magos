# reinos mais avançados soltam itens de nível maior; o dragão solta peça e cajado melhores, com raridade
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
r(" EQRARO:.25,",""" // nível do que cai em cada reino da história: [primeiro grau, chance de cada grau dali para cima]
 DGR:[[1,[1]],[1,[.6,.3,.1]],[2,[.5,.35,.15]],[3,[.5,.33,.17]],[4,[.45,.37,.18]]],
 faixaR(k){const[a,l]=this.DGR[k]||this.DGR[0];return[a,a+l.length-1]},sorteR(k,rnd=Math.random){const[a,l]=this.DGR[k]||this.DGR[0];let x=rnd(),i=0;while(i<l.length-1&&(x-=l[i])>=0)i++;return a+i},
 // uma peça chega à jornada. novo = não tinha; melhor = passou a que tinha; o que sobra vira par
 recebeQ(j,k,g){const h=j.eq[k]||0;this.poeQ(j,k,1,g);const s=this.EQP[k].s;if(!h&&!j.us[s])j.us[s]=k;return{eq:k,eqg:g,eqn:!h,eqm:h>0&&g>h}},
 caiPeca(j,k,el,rnd=Math.random){return this.recebeQ(j,this.eqDe(k,el,j,rnd),this.sorteR(k,rnd))},
 EQRARO:.25,""")
r("poeFase(p,cai){this.lugar={...this.lugar,","poeFase(p,cai){this.lugar={...this.lugar,rk:p>>2,")
r("X.ped[caj]=(X.ped[caj]||0)+1;if(so)return{caj};","const nc=X.jo&&!so&&this.lugar.rk?this.valeG(this.sorteR(this.lugar.rk,rnd)):1;X.ped[caj]=(X.ped[caj]||0)+nc;if(so)return{caj};")
r("else X.bag[esc]++;return{caj,esc,pronto:true}}","else X.bag[esc]+=esc==='escudo'?nc:1;return{caj,nc,esc,ne:esc==='escudo'?nc:1,pronto:true}}")
# dragão na história
r("DRJ:[.05,.15],","DRJ:[.02,.08,.2],")
r("Na história é raro: 5% EX e 15% SR; no resto das vezes vem comum (0)","Na história é raro: 2% EX, 8% SR e 20% R; no resto das vezes vem comum (0)")
r("return x<this.DRJ[0]&&mais?4:x<this.DRJ[0]+this.DRJ[1]?3:0},","const[a,b,c]=this.DRJ;return x<a&&mais?4:x<a+b?3:x<a+b+c?2:0},\n // na história: pedaços e nível da peça do dragão, sempre acima do que os monstros do reino soltam\n pedD(X){return X.jo?this.DPED*this.valeG(this.faixaR(this.lugar.rk)[1]):this.DPED},grauD(n){return Math.max(this.GRR[n],this.faixaR(this.lugar.rk)[1]+1)},\n pecaD(X,mais,rnd){const j=X.jo,s=this.EQS[Math.floor(rnd()*6)],f=this.forte(X),c=j.cam&&rnd()<.5?j.cam:String(f<0?Math.floor(rnd()*4):f);return this.recebeQ(j,s+c,this.grauD(this.rarD(X,mais,rnd)))},")
r("it:this.rarD(X,mais,()=>si),el:this.forte(X)}});","it:this.rarD(X,mais,()=>si),el:this.forte(X),...(X.jo&&!X.ia&&!k?{pc:this.pecaD(X,mais,rnd)}:{})}});")
r("j.caj[k]=Math.max(j.caj[k]||0,this.GRR[n]);j.arma=k;this.empunha(X,k);return}","this.poeQ(j,k,1,this.grauD(n));delete j.gu[k];j.arma=k;this.empunha(X,k);return}")
open(F,'w').write(t)
F='/home/user/duelo/index.html';t=open(F).read()
r("VERP=37","VERP=38")
r("esp[0].eq=M.eqDe(FASES[E.fs].k,par[0].el0??par[0].el,E.eu.jo);esp[0].eqn=M.ganhaQ(E.eu.jo,esp[0].eq)","Object.assign(esp[0],M.caiPeca(E.eu.jo,FASES[E.fs].k,par[0].el0??par[0].el))")
r("esp.eq=M.eqDe(FASES[E.fs].k,mo.el,X.jo);esp.eqn=M.ganhaQ(X.jo,esp.eq);","Object.assign(esp,M.caiPeca(X.jo,FASES[E.fs].k,mo.el));")
r("M.ganhaQ(jc,M.EQS[Math.floor(Math.random()*6)]+lvc)","M.recebeQ(jc,M.EQS[Math.floor(Math.random()*6)]+lvc,M.sorteR(f.k))")
r("<b>${ARMA[z.caj][0]}</b><small>${[M.deClasse(z.caj)&&'raro',","<b>${ARMA[z.caj][0]}</b><small>${[z.nc>1&&`${z.nc} pedaços`,M.deClasse(z.caj)&&'raro',")
r("<b>${EQN[z.eq][0]}</b><small>${z.eqn?","<b>${EQN[z.eq][0]} ${GRb(z.eqg)}</b><small>${z.eqm?'melhor que a sua':z.eqn?")
r("`você tem ${z.esc==='pesc'?","`${z.ne>1?`${z.ne} cópias, `:''}você tem ${z.esc==='pesc'?")
r("Pedaços do dragão: ${M.DPED}","Pedaços do dragão: ${M.pedD(m)}")
r("M.meus(m,x)+M.DPED)","M.meus(m,x)+M.pedD(m))")
r("nk=x=>m.jo?Math.max(M.GRR[n],m.jo.caj[x]||0):n;","nk=x=>m.jo?Math.max(M.grauD(n),m.jo.caj[x]||0):n;")
r("`<b>${M.DPED} pedaços de ${ARMA[k][0]}</b>","`<b>${M.pedD(m)} pedaços de ${ARMA[k][0]}</b>")
r("`<b>De qual cajado você quer ${M.DPED} pedaços?</b>","`<b>De qual cajado você quer ${M.pedD(m)} pedaços?</b>")
r("Ele fica com você como ${NC(n)}.","Ele fica com você como ${GR(M.grauD(n))}.")
r("m.ped[k]=(m.ped[k]||0)+M.DPED;","m.ped[k]=(m.ped[k]||0)+M.pedD(m);")
r("`+${M.DPED} de ${ARMA[k][0]}`","`+${M.pedD(m)} de ${ARMA[k][0]}`")
r("await cajDragao(z.caj,d);return false}","if(z.pc)await pecaDr(z.pc,d);await cajDragao(z.caj,d);return false}")
r("// o cajado que o dragão soltou:","""// a peça que o dragão soltou, em uma tela só dela
async function pecaDr(z,d){const cor=EQN[z.eq][1];E.fase='monta';pinta();vidas();$('passos').innerHTML=`<li aria-current="step" style="grid-column:1/-1;background:${d.cor}">Peça do dragão</li>`;$('cols').className='';$('cols').innerHTML=`<div class="pcd" style="--c:${cor}">${icoA('q_'+z.eq,'')}<b>${EQN[z.eq][0]} ${GRb(z.eqg)}</b><small>${cap(fazQ(z.eq,z.eqg))}.</small></div>`;toca('ganhou');msg(`<b>${z.eqn?'Peça nova':z.eqm?'Melhor que a sua':'Você já tem esta'}</b>${z.eqn?E.eu.jo.us[M.EQP[z.eq].s]===z.eq?'Já está no corpo e vale a partir da próxima fase.':'Está na sua bag.':z.eqm?'A antiga virou cópia para o ferreiro.':'Ela virou cópia para o ferreiro.'}`);go('Continuar',true);await escolhe(false)}
// o cajado que o dragão soltou:""")
r("</style>",".pcd{display:grid;justify-items:center;gap:6px;text-align:center;padding:12px;border-radius:14px;background:radial-gradient(circle at 50% 38%,color-mix(in srgb,var(--c) 38%,#07222b),#04141b 76%);box-shadow:inset 0 0 0 2px var(--c);color:#fff}.pcd img{width:120px;height:120px;object-fit:contain}.pcd>b{font:700 26px/1 Teko,sans-serif;color:var(--c)}.pcd small{font-size:15.5px;line-height:1.25}@media (orientation:landscape) and (max-height:540px){.pcd img{width:92px;height:92px}}\n</style>")
r("<small>${REINO[f.k].nome}</small>${ab?","<small>${REINO[f.k].nome}. ${(([a,b])=>a===b?`Itens ${GR(a)}`:`Itens de ${GR(a)} a ${GR(b)}`)(M.faixaR(f.k))}.</small>${ab?")
r("<p>O trabalho custa moedas e cristais do elemento do item. Item comum custa pouco.</p>","<p>O trabalho custa moedas e cristais do elemento do item. Item comum custa pouco.</p><p>Quanto mais avançado o reino, maior o nível do que os monstros soltam.</p>")
r("dá ${M.SGA} de ataque e ${M.SGC} cristais do elemento que você escolher.</p>`]","dá ${M.SGA} de ataque e ${M.SGC} cristais do elemento que você escolher.</p><p>Na história, ele também solta uma peça melhor que as do reino. Às vezes ela vem R, bem raro SR, e raríssimo EX.</p>`]")
open(F,'w').write(t)
