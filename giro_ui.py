F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
# o limite do Primordial é o de quem está jogando
t=t.replace("M.PRIMO}","M.limP(E?.eu||{})}");assert "M.PRIMO" not in t.replace("M.PRIMOJ","")
# montar no duelo
r("async function montar(){const m=E.eu;jogada();let pulo=false;","""const listaD=o=>(l=>l.length>1?l.slice(0,-1).join(', ')+' e '+l.at(-1):l[0]||'')(o.map(([q,n])=>`${n} de ${ARMA[q][0]}`));
// história: montar ou melhorar um cajado ali mesmo, sem esperar a fase acabar
async function montaJ(){const m=E.eu,j=m.jo,sig=()=>JSON.stringify(j.ped),ha=()=>M.CAJADOS.some(k=>M.podeJ(j,k)||!m.arma&&M.podeD(j,k));while(ha()&&m.vi!==sig()){E.fase='monta';passo(1);pinta();vidas();let k=null;const usa=x=>!m.arma||m.arma===x||(j.caj[x]||0)+1>=m.nl;
  const tela=()=>{$('cols').className='';$('cols').innerHTML=`<div class="magias caj">${M.CAJADOS.map(x=>{const n=j.caj[x]||0,c=M.custoJ(j,x),f=M.faltaJ(j,x);return `<button class="mag" style="color:${ARMA[x][2]}" data-p="${x}" ${M.podeD(j,x)?'':'disabled'} aria-pressed="${k===x}">${figCaj(x)}<span>${ARMA[x][0]}${E.fs!=null&&fortF(FASES[E.fs])===x?'<em class="fta">forte aqui</em>':''}<small>${c==null?'nível máximo':`${n?`nível ${n}, `:''}${Math.min(c,j.ped[x]||0)} de ${c}`}</small></span></button>`}).join('')}</div>`;
   if(k===null)msg(`<b>Você já pode ${m.arma?'montar ou melhorar':'montar'} um cajado</b>Faltou pedaço? ${M.TROCAP} de outros cajados valem 1.`);else{const f=M.faltaJ(j,k),n=(j.caj[k]||0)+1;msg(`<b>${ARMA[k][0]}${n>1?` nível ${n}`:''}</b>${f?`Desmancha ${listaD(M.desmancho(j.ped,k,f))}. `:''}${cap(poder(k,n))}.`)}
   go(k===null?'Montar depois':`${j.caj[k]?'Melhorar':'Montar'} e ${usa(k)?'usar':'guardar'}`,true)};tela();
  for(;;){const v=await escolhe();if(v==='go')break;k=k===v?null:v;toca('toque');tela()}
  if(k===null){m.vi=sig();break}const u=usa(k);M.forjaJ(j,k);if(u){j.arma=m.arma=k;m.nl=j.caj[k]}guardaJ();toca('forja');pinta();vidas();const cor=ARMA[k][2],[x,y]=ponto('orbe-eu');toca('ganhou');onda(x,y,cor,120);faisca(x,y,cor,50,10);numero(Math.max(110,x-30),y-20,j.caj[k]>1?`Nível ${j.caj[k]}`:ARMA[k][0],cor,1);await T(700)}}
async function montar(){const m=E.eu;jogada();if(m.jo)await montaJ();const sigP=()=>JSON.stringify([m.ped,m.pecas]);let pulo=!!m.arma&&m.vi===sigP()&&!M.podeSubir(m);""")
r("if(k===null){if(caj){pulo=true;continue}break}","if(k===null){if(caj){m.vi=sigP();pulo=true;continue}break}")
r("`${M.jun(m,x)} de ${M.PECAS} peças`:'nível máximo':M.jun(m,x)<M.PECAS?`${M.jun(m,x)} de ${M.PECAS} peças`:poder(x,","`${M.meus(m,x)} de ${M.PECAS} peças`:'nível máximo':M.meus(m,x)<M.PECAS?`${M.meus(m,x)} de ${M.PECAS} peças`:poder(x,")
r("devolve ${M.volta(m)} peças.`:'Escolha qual montar.'}`","devolve ${M.volta(m)} peças.`:`Faltou peça? ${M.TROCAP} pedaços de outros cajados valem 1.`}`")
r("nasce no nível ${M.NCL}. `:''}","nasce no nível ${M.NCL}. `:''}${M.sobraF(m,k)?`Desmancha ${listaD(M.desmancho(m.ped,k,M.sobraF(m,k)))}. `:''}")
# o que caiu do monstro
r("`${Math.min(custoCaj(X,z.caj),M.jun(X,z.caj))} de ${custoCaj(X,z.caj)}`","M.meus(X,z.caj)>=custoCaj(X,z.caj)?'pronto para montar':`${M.meus(X,z.caj)} de ${custoCaj(X,z.caj)}`")
r('M.jun(m,x)+M.DPED','M.meus(m,x)+M.DPED')
assert t.count('<em class="fta">forte aqui</em>')==2
t=t.replace('<em class="fta">forte aqui</em>','<em class="fta fq">forte<i> aqui</i></em>')
i=t.index('</style>');t=t[:i]+'.fq i{font-style:normal}@media(orientation:portrait){.caj .fq{display:table;margin:2px 0 0}}@media(orientation:landscape){.fq i{display:none}}\n'+t[i:]
open(F,'w').write(t)
