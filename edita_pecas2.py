D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]);return t.replace(a,b)
def corta(t,a,b,novo):
    i=t.index(a);j=t.index(b,i);return t[:i]+novo+t[j:]
r=open(D+'regras.js').read()
r=s(r,"VELEM:10,","PESC:2,")
r=s(r,"{elem:true,v:this.VELEM},","")
r=s(r," elem=escudo elemental (anula golpes de um elemento, à escolha, só nesta rodada; o outro vê a compra, não o elemento),","")
r=s(r,"Com 4 peças se monta um cajado,","Com 2 se monta um escudo elemental (selo: anula golpes de um elemento, só nesta rodada; o outro vê que há escudo, não o elemento). Com 4 peças se monta um cajado,")
r=s(r,"else if(c.elem)X.selo=op;","")
r=corta(r,"if(c.elem){","if(!c.ops){const am","")
r=s(r,"X.arma?.2:","X.arma?(X.pecas<this.PESC?this.ameaca(X,O).v*.45:.2):")
r=s(r," monta(X,tipo){",""" // quanto um escudo elemental valeria agora para X, e de qual elemento
 ameaca(X,O){const f=[0,1,2,3].map(e=>Math.max(0,3.5+this.forca(O,e)-X.def[e])),t=f.indexOf(Math.max(...f)),so=O.atk.reduce((a,b)=>a+b,0);return{e:t,v:f[t]*.25*(O.atk[t]+1)/(so+1)+O.cargas.length*.4}},
 montaEscudo(X,e){if(X.pecas<this.PESC||X.selo!==null)return false;X.pecas-=this.PESC;X.selo=e;return true},
 escudaSo(X,O,n,rnd=Math.random){if(X.pecas<this.PESC||X.selo!==null)return false;const a=this.ameaca(X,this.visto(O));return a.v+(1-n)*(rnd()*4-2.5)>(X.arma?2:X.pecas===3?3.6:2.9)?this.montaEscudo(X,a.e):false},
 monta(X,tipo){""")
open(D+'regras.js','w').write(r)
t=open(D+'index.html').read()
t=s(t,"'Peça de cajado',`${M.PECAS} montam um cajado`","'Peça',`${M.PESC} montam escudo, ${M.PECAS} cajado`")
t=s(t,":c.elem?'um escudo elemental':",":")
t=s(t,"c.ops||c.elem?0:item(c)","c.ops?0:item(c)")
t=corta(t,"c.elem?`<div class=","c.ops.map(","")
t=s(t,"cs[m.i].elem||cs[m.i].ops","cs[m.i].ops")
t=s(t,"const fez=M.montaSo(B,A);","const fez=M.montaSo(B,A),esc=M.escudaSo(B,A,riv().n);")
t=s(t,"`:oc?'Qual elemento?","`:esc?'Ele montou um escudo elemental. Contra qual elemento? Você só descobre na luta.':oc?'Qual elemento?")
t=s(t,"`<span>${m.pecas} de ${M.PECAS} peças</span>`","`<span>${m.pecas} ${m.pecas>1?'peças':'peça'}</span>`")
# montagem: 2 peças = escudo, 4 = cajado, ou guardar
i=t.index("if(m.pecas>=M.PECAS){E.fase='monta'");j=t.index("\n if(!m.solto.some",i)
t=t[:i]+"""while(m.pecas>=M.PECAS||(m.pecas>=M.PESC&&m.selo===null)){E.fase='monta';passo(1);pinta();vidas();let k=null;const caj=m.pecas>=M.PECAS,esc=m.selo===null,nm=x=>x[0]==='s'?`escudo de ${M.NOME[+x[1]]}`:ARMA[x][0].toLowerCase();
  const tela=()=>{$('cols').className='';$('cols').innerHTML=`${caj?`<div class="magias caj">${M.CAJADOS.map(x=>`<button class="mag" style="color:${ARMA[x][2]}" data-p="${x}" aria-pressed="${k===x}">${CAJ}<span>${ARMA[x][0].replace('Cajado de ','').replace('Cajado ','').replace(/^./,y=>y.toUpperCase())}<small>${ARMA[x][1]}</small></span></button>`).join('')}</div>`:''}${esc?`<div class="escs ${caj?'mini':''}"><strong>Escudo elemental: ${M.PESC} peças</strong>${[0,1,2,3].map(e=>`<button class="mag e${e}" data-p="s${e}" aria-pressed="${k==='s'+e}">${ESC2}<span>${M.NOME[e]}</span></button>`).join('')}</div>`:''}`;
   msg(k===null?`<b>Você tem ${m.pecas} peças</b>${caj?`Cajado gasta ${M.PECAS}${esc?`, escudo gasta ${M.PESC}`:''}.${m.arma?' O cajado novo troca o atual.':''}`:`Monte um escudo ou junte ${M.PECAS} para um cajado.`}`:k[0]==='s'?`<b>Escudo de ${M.NOME[+k[1]]}</b>Anula ${ART[+k[1]]==='a'?'a':'o'} ${M.NOME[+k[1]]} dele, só nesta rodada. Ele não vê o elemento.`:`<b>${ARMA[k][0]}</b>${cap(ARMA[k][1])}.`);go(k===null?'Guardar as peças':`Montar ${nm(k)}`,true)};tela();
  for(;;){const v=await escolhe();if(v==='go')break;k=k===v?null:v;toca('toque');tela()}
  if(k===null)break;const es=k[0]==='s',e=+k[1],cor=es?COR[e]:ARMA[k][2];if(es)M.montaEscudo(m,e);else M.monta(m,k);pinta();vidas();const[x,y]=ponto(es?'eu':'orbe-eu');toca('ganhou');onda(x,y,cor,120);faisca(x,y,cor,50,10);numero(Math.max(110,x-30),y-20,cap(nm(k)),cor,1);await T(700)}"""+t[j:]
t=corta(t,".esel{display",".extra{display:grid",".escs{display:grid;grid-template-columns:1fr 1fr;gap:8px}.escs strong{grid-column:1/-1;text-align:center;font:700 20px/1 Teko,sans-serif;padding-top:4px}.escs .mag{min-height:76px;grid-template-columns:30px 1fr}.escs.mini{grid-template-columns:repeat(4,1fr);gap:6px;margin-top:6px}.escs.mini .mag{min-height:44px;display:flex;justify-content:center;gap:4px;padding:3px}.escs.mini svg{width:17px;height:17px}.escs.mini .mag span{font-size:20px}.caj .mag[aria-pressed=true],.escs .mag[aria-pressed=true]{outline:4px solid #fff;outline-offset:-1px}@media(max-height:660px){.caj .mag{min-height:70px!important}}")
t=s(t,"Peça de cajado. Junte ${M.PECAS} e escolha: vampiro, mercenário, perfurante ou de veneno","Peça. Com ${M.PESC}, monte um escudo contra um elemento, por uma rodada. Com ${M.PECAS}, um cajado")
t=s(t,"poção de 12, luneta ou escudo elemental","poção de 12 ou luneta para ver uma magia dele")
open(D+'index.html','w').write(t)
m=open(S+'mk.js').read()
m=s(m,"for(const X of[A,B])if(X.selo!==null)S.es=(S.es||0)+1;M.montaSo(A,B)&&","M.montaSo(A,B)&&")
m=s(m,"M.montaSo(B,A)}","M.montaSo(B,A);if(est!=='semelem')M.escudaSo(A,B,1);M.escudaSo(B,A,n);for(const X of[A,B])if(X.selo!==null)S.es=(S.es||0)+1}")
m=s(m,"if(est==='semelem')return M.compras(X,O,cs.map(c=>c.elem?{...c,v:999}:c),rod,1,px);","")
open(S+'mk.js','w').write(m)
i=m.index("for(const[e,q]of[[");k=m.index("){S.R=S.g=0",i)
open(S+'me.js','w').write(m[:i]+"for(const[e,q]of[process.argv[4].split(',')]"+m[k:].replace("[0,1,2].map(L=>","[2].map(L=>"))
q=open(S+'mm.js').read()
q=s(q,"x=x.replace('NPECAS:16','NPECAS:16').replace('{elem:true,v:this.VELEM}','...Array(22).fill({elem:true,v:this.VELEM})')","x=x.replace('NPECAS:16','NPECAS:60')")
q=s(q,"if(await p.$('.esel')){await foto('esc');if(await p.$('.esel button[aria-pressed=true]'))await foto('esc2')}","")
q=s(q,"q('.caj .mag')?'cajado'","q('.caj .mag,.escs .mag')&&q('.go:not([disabled])')?'cajado'")
import re
i=q.index("  if(s==='cajado'){");j=q.index("  if(s==='monta'){")
q=q[:i]+"""  if(s==='cajado'){const tem=await p.$('.caj .mag');await foto(tem?'caj':'escs');if(Math.random()<(tem?.9:.55)){const ks=await p.$$eval('.caj .mag,.escs .mag',x=>x.map(y=>y.dataset.p)),k=ks[Math.random()*ks.length|0];await cl(`[data-p="${k}"]`);await foto(tem?'cajb':'escsb');ev[k[0]==='s'?'montouEscudo':'montou']=(ev[k[0]==='s'?'montouEscudo':'montou']||0)+1}else ev.guardou=(ev.guardou||0)+1;await cl('.go');await p.waitForTimeout(calmo?110:800);continue}
"""+q[j:]
q=q.replace("if(/[6-9] de 4/.test(q))errs.push('pecas demais '+q);","")
open(S+'mm.js','w').write(q);print('ok')
