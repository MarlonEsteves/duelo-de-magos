# Transmutação na loja e prêmios do dragão. Roda depois do classe_ui.py
p='/home/user/duelo/index.html';t=open(p).read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
s("const cs=M.oferta(E.bar),","const cs=M.oferta(E.bar,Math.random,E.rod),")
s("`${A.pesc%M.PESC} de ${M.PESC}`]},tela=","`${A.pesc%M.PESC} de ${M.PESC}`],trans:['trans','Transmutar','troca o elemento']},tela=")
i=t.index("${ln(p.dano,'Mais dano'");j=t.index("</ul>`",i)
t=t[:i]+"${ln(p.dano,'Mais dano',`você ${st.dano[0]}, ele ${st.dano[1]}`,M.DPR.dano.map(x=>`+${x} cristais`))}${ln(p.fim,'Último golpe','',M.DPR.fim.map(x=>`+${x} ouro`))}${ln(p.menos,'Menos dano tomado',`você ${st.tomou[0]}, ele ${st.tomou[1]}`,['Primordial','Couraça'])}${ln(p.apoio,'Mais apoio',`você ${st.cura[0]}, ele ${st.cura[1]}`,['Revide','Vigor'])}"+t[j:]
s("<b>${nome(k)}</b><em>${k<0?'':c}</em>","<b>${nome(k)}</b><em>Você: ${c[k===0||k===2?0:1]}<small>Ele: ${c[k===1||k===2?0:1]}</small></em>")
s("if(r[k].lv){onda(x,y,'#7dffa8',130);setTimeout(()=>numero(x,y-34,`Level ${E[q].level}`,'#7dffa8'),350)}","if(r[k].lv)sobeLv(q)")
i=t.index("${z.rara?(z.subiu?");j=t.index("${z.lv?",i);t=t[:i]+t[j:]
s("{p,r}=M.pagaDragao","{p,r,sorte}=M.pagaDragao")
s("Sua vida voltou ao que era antes.`);go('Ir ao mercado',true);await escolhe(false);return false}","Sua vida voltou ao que era antes.`);go('Pegar o cajado',true);await escolhe(false);await cajDragao(z.caj,d);return false}\n"+r"""// o cajado que o dragão soltou: o nível já veio, a pessoa escolhe qual
async function cajDragao(n,d){const m=E.eu;E.fase='monta';pinta();vidas();let k=null;$('passos').innerHTML=`<li aria-current="step" style="grid-column:1/-1;background:${d.cor}">Cajado do dragão: nível ${n}</li>`;
 const tela=()=>{$('cols').className='';$('cols').innerHTML=`<div class="magias caj">${M.CAJADOS.map(x=>`<button class="mag${x===M.CAJCL[m.cam]?' meu':''}" style="color:${ARMA[x][2]}" data-p="${x}" aria-pressed="${k===x}">${CAJ}<span>${ARMA[x][0]}<small>${poder(x,n)}</small></span></button>`).join('')}</div>`;msg(k?`<b>${ARMA[k][0]} nível ${n}</b>${cap(poder(k,n))}. +${M.BCAJ[n]} em todo golpe.`:`<b>Escolha qual cajado você quer</b>${m.arma?`Ele toma o lugar do seu ${ARMA[m.arma][0]}${n>m.nl?`, que é nível ${m.nl}`:''}.`:'Ele já vem pronto.'}`);go(k?`Pegar ${ARMA[k][0]}`:'Escolha um cajado',!!k)};tela();
 for(;;){const v=await escolhe();if(v==='go')break;k=k===v?null:v;toca('toque');tela()}
 M.ganhaCaj(m,k,n);$('cols').innerHTML='';pinta();vidas();const[x,y]=ponto('orbe-eu'),cor=ARMA[k][2];toca('forja');toca('ganhou');for(const z of[80,130,180])onda(x,y,cor,z);faisca(x,y,cor,70,12);numero(Math.max(110,x-30),y-20,`Nível ${n}`,cor,1);msg(`<b>Você pegou ${ARMA[k][0]} nível ${n}</b>O outro mago ficou com ${ARMA[E.ele.arma][0]} nível ${E.ele.nl}.`);go('Ir ao mercado',true);await escolhe(false)}""")
s("${CAM[k][3](gr(m))} ${afim(k)}`);go('Continuar',true)","${CAM[k][3](gr(m))} ${m.atk.some((v,e)=>v>4&&e!==M.AFEL[k])?`A Transmutação leva seus cristais e o seu domínio para ${M.NOME[M.AFEL[k]]}.`:afim(k)}`);go('Continuar',true)")
s('</style>','.prd em small{color:#9fb8b5;font:600 12px/1.15 Barlow,sans-serif}.prd li{grid-template-columns:1fr auto 104px!important}@media(orientation:landscape) and (max-height:480px){.cam .mag span{font-size:15px!important;letter-spacing:-.2px}}</style>')
import re
for k,v in[('dano',"M.DPR.dano.map(x=>`+${x} cristais`)"),('fim',"M.DPR.fim.map(x=>`+${x} ouro`)"),('menos',"['Primordial','Couraça']"),('apoio',"['Revide','Vigor']")]:s(v+")}","pz('"+k+"'))}")
s("ln=(k,a,b,c)=>","pz=k=>M.DPR[mo.dr][k].map(o=>{const[q,n]=Object.entries(o)[0];return{ouro:`+${n} ouro`,cri:`+${n} cristais`,refl:'Revide',escudo:'Couraça',primo:'Primordial',cura:n>1?`${n} Vigor`:'Vigor',carga:n>1?`${n} cargas`:'1 carga'}[q]}),ln=(k,a,b,c)=>")
s("poções e cajado Vampiro ajudam.","poções e cajado Vampiro ajudam. Os prêmios são de defesa.")
s("Escudo primordial, Revide e Couraça ajudam.","Escudo primordial, Revide e Couraça ajudam. Os prêmios são de ataque.")
open(p,'w').write(t)
