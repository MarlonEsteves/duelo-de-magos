D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"PECAS:4,","PECAS:4,VOLTA:2,")
r=s(r," monta(X,tipo){if(X.pecas<this.PECAS)return false;X.pecas-=this.PECAS;"," // desmontar devolve VOLTA peças. Montar outro por cima também, porque o antigo é desmontado\n desmonta(X){if(!X.arma)return false;X.arma=null;X.pecas+=this.VOLTA;return true},\n // o computador só desmonta se já puder montar outro na hora e a defesa que viu pedir o perfurante\n desmontaSo(X,O){return!!X.arma&&X.arma!=='perfurante'&&X.pecas+this.VOLTA>=this.PECAS&&this.visto(O).def.reduce((a,b)=>a+b,0)>=9&&this.desmonta(X)},\n monta(X,tipo){if(X.pecas<this.PECAS)return false;this.desmonta(X);X.pecas-=this.PECAS;")
open(D+'regras.js','w').write(r)
t=open(D+'index.html').read()
t=s(t,"""<div class="verso"><b>${v}</b></div>`).join('')}</div></div>`;""","""<div class="verso"><b>${v}</b></div>`).join('')}</div></div>${vez&&A.arma?`<button class="desm" data-p="x" style="--c:${ARMA[A.arma][2]}">Desmontar o ${ARMA[A.arma][0].toLowerCase()}</button>`:''}`;""")
t=s(t,"const r=await escolhe();if(r==='go')break;const i=+r[0],o=+r[1];sel[i]","const r=await escolhe();if(r==='go')break;if(r==='x'){await desmontar();passo(0);tela(true);continue}const i=+r[0],o=+r[1];sel[i]")
t=s(t,"async function oferta(){","""// trocar de caminho: desmontar o cajado devolve 2 peças
async function desmontar(){const m=E.eu,n=m.pecas+M.VOLTA,nm=ARMA[m.arma][0].toLowerCase(),cor=ARMA[m.arma][2];$('cols').className='';$('cols').innerHTML=`<div class="fuga"><button data-p="n"><strong>Manter</strong><small>o ${nm}</small></button><button data-p="s"><strong>Desmontar</strong><small>devolve ${M.VOLTA} peças</small></button></div>`;msg(`<b>Desmontar o ${nm}?</b>${n>=M.PECAS?`Você fica com ${n} peças e já pode montar outro nesta rodada.`:`Você fica com ${n} peças. ${M.PECAS-n>1?`Faltam ${M.PECAS-n}`:'Falta 1'} para montar outro.`}`);go('Manter ou desmontar?',false);
 if(await escolhe()==='s'){const[x,y]=ponto('orbe-eu');M.desmonta(m);toca('v1');faisca(x,y,cor,40,9);onda(x,y,cor,90);pinta();vidas();numero(Math.max(100,x),y-10,`+${M.VOLTA} peças`,'#ffd663',1)}}
async function oferta(){""")
t=s(t,"const fez=M.montaSo(B,A),","const velho=B.arma,dsm=M.desmontaSo(B,A),fez=M.montaSo(B,A),")
t=s(t,"${fez?`Ele montou o","${fez?`Ele ${dsm?`desmontou o ${ARMA[velho][0].toLowerCase()} e `:''}montou o")
t=s(t,"""data-p="${x}" aria-pressed="${k===x}">${CAJ}""","""data-p="${x}" ${m.arma===x?'disabled':''} aria-pressed="${k===x}">${CAJ}""")
t=s(t,"'Escolha qual montar. Ele troca o atual.'","`Ele entra no lugar do atual, que devolve ${M.VOLTA} peças.`")
t=s(t,"else M.monta(m,k);pinta()","else{M.monta(m,k);pulo=true}pinta()")
i=t.index("</style>");t=t[:i]+".desm{display:block;width:100%;min-height:44px;margin-top:8px;border:2px solid var(--c);border-radius:11px;background:#06222a;color:var(--c);font:700 20px/1 Teko,sans-serif;padding:4px 8px 0;cursor:pointer;touch-action:manipulation}.caj .mag:disabled{opacity:.35}"+t[i:]
open(D+'index.html','w').write(t)
for f in('mk.js','mz.js'):
    m=open(S+f).read()
    m=s(m,"M.montaSo(B,A);","if(M.desmontaSo(B,A))S.ds=(S.ds||0)+1;M.montaSo(B,A);")
    m=s(m,"(/^a_/.test(est)?","if(/^t_/.test(est)&&A.arma&&A.arma!==est.split('_')[2]&&A.pecas+M.VOLTA>=4&&rod>=+est.split('_')[3]){M.desmonta(A);S.dA=(S.dA||0)+1;M.monta(A,est.split('_')[2])}(/^[at]_/.test(est)?")
    m+="\nconsole.log('ele desmontou',S.ds||0,'eu desmontei',S.dA||0,'de',S.J);"
    # quem planeja trocar continua comprando peças
    a="return M.compras(X,O";k=m.rindex(a);m=m[:k]+"if(/^t_/.test(est)&&X.arma===est.split('_')[1]&&X.pecas<2)cs=cs.map(c=>c),X={...X,arma:null};"+m[k:]
    open(S+f,'w').write(m)
q=open(S+'mm.js').read()
q=s(q,"await foto('carta',2);await cl('.go');continue","if(await p.$('.desm')){await foto('desm');if(Math.random()<.5){await cl('.desm');await foto('desm2');const v=Math.random()<.7?'s':'n';ev['desmonta '+v]=(ev['desmonta '+v]||0)+1;await cl(`.fuga [data-p=${v}]`);await p.waitForSelector('.mercado')}}await foto('carta',2);await cl('.go');continue") if "await foto('carta',2);await cl('.go');continue" in q else q
q=q.replace("'NPECAS:16','NPECAS:16'","'NPECAS:16','NPECAS:40'").replace("x.map(y=>y.dataset.p)),k=ks","x.filter(y=>!y.disabled).map(y=>y.dataset.p)),k=ks")
open(S+'mm.js','w').write(q);print('desm' in q)
