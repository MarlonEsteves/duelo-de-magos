# dragão que carrega como os magos: no terceiro dado puxa o ar em vez de atacar, e o golpe seguinte é o sopro forte. A vida dele não sobe
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
r(" preparaD(X,mo){this.classeMo(X);this.usa(X,'primo')||this.usa(X,'refl')},"," SOPF:2.4,SOPH:2,"
"\n // puxa o ar no terceiro dado, a não ser que um golpe comum já derrube alguém"
"\n puxaD(mo,P,i){if(i!==2||mo.ar||mo.vida<=0||P.some(X=>X.vida+(X.cour||0)+(X.luz||0)<=mo.dano+3))return false;mo.ar=1;return true},"
"\n // força do próximo golpe, sem contar o dado; soltaD devolve a força e gasta o ar"
"\n forcaD(mo){return Math.round(mo.dano*(mo.ar?mo.sf||this.SOPF:1))},soltaD(mo){const f=this.forcaD(mo);mo.ar=0;return f},"
"\n // o maior estrago que os três próximos golpes podem fazer em cada um"
"\n piorD(mo){return mo.ar?this.forcaD(mo)+mo.dano+12:mo.dano*2+12},"
"\n // o computador guarda o escudo para o sopro forte, ou usa antes se a vida estiver no fim"
"\n preparaD(X,mo){this.classeMo(X);if(mo.ar||X.vida<=this.piorD(mo))this.usa(X,'primo')||this.usa(X,'refl')},")
r("apoiaD(X,Y,mo,k){const pior=mo.dano+6,","apoiaD(X,Y,mo,k){const pior=Math.ceil(this.piorD(mo)/3),")
r("return{dr:tipo,tipo:'xp',","return{dr:tipo,sf:A.jo||B.jo?this.SOPH:this.SOPF,tipo:'xp',")
r("DRDV:[0,.13,.36]","DRDV:[0,.05,.26]")
open(F,'w').write(t)
# ---- tela
F='/home/user/duelo/index.html';t=open(F).read()
r("async function sopro(mo){const d=DRA[mo.dr],ab=mo.dr==='abissal',r=","async function sopro(mo,fo){const d=DRA[mo.dr],ab=mo.dr==='abissal',r=")
r("await anda(800,k=>{const ag=performance.now(),N=Math.min(26,Math.max(3,(ag-ut)/3.2|0))","await anda(fo?1150:800,k=>{const ag=performance.now(),N=Math.min(fo?38:26,Math.max(fo?5:3,(ag-ut)/(fo?2.2:3.2)|0))")
r("w=R(7,24),on","w=R(7,24)*(fo?1.65:1),on")
r("window.Cena?.magia(tx,ty,d.cor,ab?2.4:1.1);if(k-u>.24){u=k;treme(0)}","window.Cena?.magia(tx,ty,d.cor,(ab?2.4:1.1)*(fo?1.7:1));if(k-u>(fo?.14:.24)){u=k;treme(fo?1:0)}")
r("{onda(x,y,d.cor,130);faisca(x,y,d.cor,22,9)}treme(1);toca(ab?'b3':'b2')","{onda(x,y,d.cor,fo?210:130);faisca(x,y,d.cor,fo?48:22,fo?13:9)}treme(1);if(fo)treme(1);toca(ab?'b3':'b2')")
# puxar o ar: a luz corre para a boca e fica acesa ali até o sopro sair
r("async function lutaDragao(){","""// onde fica a boca do dragão na tela
const bocaD=mo=>{const d=DRA[mo.dr],r=$('mon').getBoundingClientRect(),a=app.getBoundingClientRect(),W=r.height*2*FIG[d.img].lar;return[r.left+r.width/2-a.left+(d.boca[0]-.5)*W,r.bottom-a.top+r.height*.5-d.boca[1]*r.height*2]};
// o ar que o dragão guardou: a boca fica acesa enquanto o sopro forte não sai
let arT=0;const arD=mo=>{clearInterval(arT);if(!mo?.ar||calmo||!ctx)return;arT=setInterval(()=>{if(E?.mon!==mo||!mo.ar||!$('mon'))return clearInterval(arT);{const[x,y]=bocaD(mo),c=um(DRA[mo.dr].luz);for(let i=0;i<2;i++){const a=R(0,6.3),z=R(16,44);poe({k:'x',x,y,n:R(16,26),fn(p,q){modo(1);luz(c,x+Math.cos(a)*z*q,y+Math.sin(a)*z*q,R(7,12)*(1.2-q*.6),.5*(1-q)+.12)}})}}},90)};
async function puxaAr(mo){const d=DRA[mo.dr],[x,y]=bocaD(mo);toca('rugido');if(calmo||!ctx)return T(500);Cena.monstro(.8,1);const c=um(d.luz);await anda(900,k=>{corpo('ele',0,-14*Math.sin(k*1.57),1+.07*k);for(let i=0;i<5;i++){const a=R(0,6.3),z=R(70,170);poe({k:'x',x,y,n:R(14,22),fn(p,q){modo(1);const e=q*q;luz(c,x+Math.cos(a+(1-q))*z*e,y+Math.sin(a+(1-q))*z*e,R(5,10)+8*(1-q),.65*(1-q)+.1)}})}window.Cena?.magia(x,y,d.cor,1.5*k)});onda(x,y,d.cor,90);window.Cena?.magia(0,0,d.cor,0);Cena.monstro(.35,0);anda(260,k=>corpo('ele',0,-14*(1-k),1.07-.07*k));arD(mo)}
async function lutaDragao(){""")
r("<li>Os dois entram com a vida cheia e saem com o dano que levaram.</li><li>O golpe dele pega os dois. Se um cair, os dois perdem.</li><li>Quem lutar bem abaixo da própria força paga a derrota sozinho.</li><li>4 prêmios: mais dano, último golpe, menos dano tomado e mais apoio.</li>","<li>O golpe dele pega os dois. Se um cair, os dois perdem.</li><li>No terceiro dado ele puxa o ar. O golpe seguinte é bem mais forte.</li><li>Quem lutar abaixo da própria força paga a derrota sozinho.</li><li>4 prêmios: dano, último golpe, defesa e apoio.</li>")
i=t.index("async function lutaDragao(){");j=t.index("async function pecaDr",i);z=t[i:j]
for a,b in(("Couraça segurou ${z.cou}","Couraça −${z.cou}"),("Luz segurou ${z.luz}","Luz −${z.luz}")):assert z.count(a)==1;z=z.replace(a,b)
t=t[:i]+z+t[j:]
r("const f3=(mo.dano+6)*3;msg(","requestAnimationFrame(()=>requestAnimationFrame(()=>{alturaA();cenaGL()}));const f3=(mo.dano+6)*3;msg(")
r("const f3=(mo.dano+6)*3;msg(",'''const f3=M.piorD(mo),fs=M.forcaD(mo);msg(mo.ar?`<b style="color:${d.cor}">O sopro forte vem agora</b>Tira de ${fs+1} a ${fs+6} de cada um, antes das defesas.${B.vida<=f3?' Ele pode cair.':A.vida<=f3?' Você pode cair.':''}`:''')
r("const f=mo.dano+1+Math.floor(fd()*6);await sopro(mo);",'''if(M.puxaD(mo,P,i)){msg(`<b style="color:${d.cor}">${nm} puxou o ar</b>O próximo golpe dele é o sopro forte. Preparem-se.`);E.res[i][2].push('<i class="sgl">puxou o ar</i>');colunas();await puxaAr(mo);await T(900);break}const fo=!!mo.ar,f=M.soltaD(mo)+1+Math.floor(fd()*6);arD(mo);if(fo)msg(`<b style="color:${d.cor}">O sopro forte</b>`);await sopro(mo,fo);''')
r("Contra ele, pode beber quantas poções quiser.</p>`]","Contra ele, pode beber quantas poções quiser.</p>`],['O sopro forte',`<p>No terceiro dado o dragão puxa o ar em vez de atacar, e a boca dele fica acesa.</p><p>O golpe seguinte é um sopro duas vezes mais forte, ou até um pouco mais. Guarde o Primordial ou o Revide para essa hora, cuide da vida dos dois, ou derrube o dragão antes.</p>`]")
r("</style>",""".res .sgl{white-space:normal!important;margin-left:0!important;display:block;line-height:1.15}
.regd li{padding-block:7px!important}
@media(orientation:portrait) and (max-height:740px){.jogo:has(.plc) .passos{margin-bottom:1px!important}.jogo:has(.plc) .extra{margin-top:3px!important}.jogo:has(.plc) .magias:has(+.extra) .mag{min-height:42px!important}}
</style>""")
open(F,'w').write(t)
