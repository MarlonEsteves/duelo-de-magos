# Piromante na tela: meteoro no céu, a queda, a vila e a classe
import re,json
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:170]);t=t.replace(a,b)
r("VERP=42","VERP=43")
# --- textos da classe
r("e nenhum escudo segura.`]},ESPS","e nenhum escudo segura.`],piromante:['Piromante',l=>`meteoro: cai a cada ${M.MTR} rodadas, tira ${M.MTB} e fica maior com golpes de Fogo`,'#ffb347',l=>`Chama um meteoro, que cai ${M.MTR} rodadas depois e tira ${M.MTB}. Cada golpe de Fogo que vencer ou empatar até lá deixa o meteoro maior: +${M.MTC}, até ${M.MTX} vezes. Quando um cai, outro já vem. O rival vê a queda chegando, e nenhum escudo segura.`]},ESPS")
r("return k<0||k<n})","return k<0?!VILC[c]||feita(FASES.indexOf(VILC[c])):k<n})")
r("bruxo:'do Bruxo',critico","bruxo:'do Bruxo',piromante:'do Piromante',critico");r("bruxo:'quando as marcas do Bruxo estouram'}","bruxo:'quando as marcas do Bruxo estouram',piromante:'na queda do meteoro'}")
r("${M.MRX*M.MRV} de uma vez.`}}","${M.MRX*M.MRV} de uma vez.`},get piromante(){return`O meteoro tira ${M.MTB} em qualquer level, e chega a ${M.forcaMt({},M.MTX)} com ${M.MTX} golpes de Fogo. Nas caçadas, se a criatura cair antes, ele cai na próxima.`}}")
r("guarde vida para aguentar o estouro.']}","guarde vida para aguentar o estouro.'],piromante:['Jogue Fogo nas rodadas antes da queda, para o meteoro cair maior. Só não insista quando o outro responder com Água.','responda ao Fogo com Água, para o meteoro não crescer, e entre com vida na rodada da queda: nenhum escudo segura.']}")
r("${q<0?'Está aberta desde o começo.'","${VILC[c]?`Quem ensina esta classe é ${VILC[c].quem}, da ${VILC[c].nome}. Vença ${VILC[c].fem?'ela':'ele'} na história para aprender. No PVP, já está aberta.`:q<0?'Está aberta desde o começo.'")
r("`vença ${REINO[q].mestre}`","`vença ${VILC[x]?VILC[x].quem:REINO[q].mestre}`",2)
r("<p>Vença ${REINO[q].mestre}, ${REINO[q].do}, para conhecer esta classe.</p>","<p>Vença ${VILC[c]?`${VILC[c].quem}, da ${VILC[c].nome}`:`${REINO[q].mestre}, ${REINO[q].do}`}, para conhecer esta classe.</p>")
r('const ARTI=new Set([','const ARTI=new Set(["piromante", ')
# --- a vila e o mapa
r("{t:'vila',rg:1,k:0,id:'vagu',cl:'druida',nome:'Vila do Rio',quem:'Edda',fem:1,fig:12,pal:7,n:0},","{t:'vila',rg:1,k:0,id:'vagu',cl:'druida',nome:'Vila do Rio',quem:'Edda',fem:1,fig:12,pal:7,n:0},{t:'vila',rg:1,k:0,id:'vpir',cl:'piromante',ens:1,nome:'Vila da Cratera',quem:'Sira',fem:1,fig:15,pal:14,n:0},")
r("HUMV=FASES.filter(f=>f.id),","HUMV=FASES.filter(f=>f.id),VILC=Object.fromEntries(FASES.filter(f=>f.ens).map(f=>[f.cl,f])),")
r("n<GF?(n-GV)>>1:","n<GF?Math.min(1,(n-GV)>>1):")
r("o.vg?o.f:q<=0","o.vg>1?o.f:o.vg?o.f+(o.f>=GF-1?1:0):q<=0")
r("const f=convF(o),C=FASES","const f=convF(o),C=FASES");r("vg:1","vg:2",t.count("vg:1"));r("if(!s.vg){s.f=convF(s);s.vg=1}","if(!(s.vg>1)){s.f=convF(s);s.vg=2}")
r(":'As quatro vilas estão livres. A estrada das cidades abriu.'",":H.f>GF?`A ${f.nome} está livre.`:'As vilas estão livres. A estrada das cidades abriu.'")
r("Liberte as quatro vilas para","Liberte as cinco vilas para");r("Quatro vilas precisam de ajuda","Cinco vilas precisam de ajuda");r("Quatro vilas caíram na mesma noite","Cinco vilas caíram na mesma noite")
r("arcanista:'Muda os dados de lugar,","piromante:'Chama um meteoro que cai duas rodadas depois. Nenhum escudo segura a queda, então responda ao Fogo com Água para ele não crescer.',arcanista:'Muda os dados de lugar,")
r("lvc=g&&jc&&ehChefe(f)?classeF(f):null","lvc=g&&jc&&(ehChefe(f)||novo&&f.ens)?classeF(f):null");r("if(novo)jc.pb=1}","if(novo&&ehChefe(f))jc.pb=1}")
r("${med&&novo?`<p>Você aprendeu a classe <b style=\"color:${CAM[M.CAMR[pJ(f)]][2]}\">${CAM[M.CAMR[pJ(f)]][0]}</b>.","${novo&&(med||f.ens)?`<p>Você aprendeu a classe <b style=\"color:${CAM[classeF(f)][2]}\">${CAM[classeF(f)][0]}</b>.")
r(" cter:'Ele sabia"," vpir:'A pedra que caiu do céu nesta vila é mais velha do que os reinos. Ele encostou a mão nela, e ela acendeu como se reconhecesse alguém.',\n cter:'Ele sabia")
# mural: o selo do centro se divide entre quem ensina uma classe nova e o último ancião
r("pecaM=n=>{if(n===12)return'M200 104a46 46 0 1 0 .1 0z';","pecaM=n=>{if(n>11)return`M200 104a46 46 0 0 ${n===12?1:0} 0 92V162c12 5 12-29 0-24z`;")
r(" muralS=nova=>"," HUMO=(l=>[...l.filter(f=>!f.ens),...l.filter(f=>f.ens)])(HUMV),\n muralS=nova=>")
i=t.index(" muralS=nova=>");j=t.index("\n",i);s=t[i:j];s=s.replace("${HUMV.map((f,n)","${HUMO.map((f,n)").replace("n===12?","n>11?");assert s.count("HUMO.map")==2,s.count("HUMO.map");t=t[:i]+s+t[j:]
J=json.load(open('mapa9.json'));i=t.index("const MAPH=");j=t.index("\n",i);t=t[:i]+f"const MAPH={J['h']},NODO={json.dumps(J['nodo'])},FAIXA={json.dumps(J['faixa'])},TRILHA={json.dumps(J['trilha'])},TITR={json.dumps(J['tit'])};"+t[j:]
t,n=re.subn(r"aspect-ratio:100/[\d.]+","aspect-ratio:100/"+str(J['h']),t);assert n==1,n
r("arte/mapaw.webp","arte/mapav.webp",t.count("arte/mapaw.webp"))
# --- meteoro: rodadas que faltam, força e desenho no céu
r("const ativos=m=>","""// meteoro do Piromante. X = quem chamou, T = quem vai levar, c = de qual mago (só no dragão)
const FMT=new Image();FMT.src='arte/fmet.webp';
const mtDe=(X,T,c='')=>{const h=E.mth,z=h&&h.T===T?h['c'+c]:null,m=z?z[0]:T['met'+c]||0,n=z?z[1]:T['mef'+c]||0;if(X.cam!=='piromante'||!m||X.vida<=0)return null;const k=X.pos==null||z&&X.pos===0?m-1:m;return{n,f:M.forcaMt(X,n),q:Math.max(0,k),t:k<=0?'cai nesta rodada':k===1?'cai na próxima':`cai em ${k} rodadas`,c:k<=0?'agora':`em ${k}`}},
 mtH=(X,T,c,cu)=>{const z=mtDe(X,T,c);return z?`<span class="mtc${z.q?'':' ja'}"><img src="arte/fmet.webp" alt="Meteoro"><b>${z.f}</b>${cu?z.c:z.t}</span>`:''},
 // cada mago em luta e o alvo dele agora
 mtL=()=>{const m=E.mon;return m?m.dr?[[E.eu,m,'0','mon'],[E.ele,m,'1','mon']]:[[E[m.q],m,'','mon']]:[[E.eu,E.ele,'','ele'],[E.ele,E.eu,'','eu']]},
 // guarda como estava antes do golpe, para o céu só mudar na hora certa
 mtG=T=>{E.mth={T,c:[T.met||0,T.mef||0],c0:[T.met0||0,T.mef0||0],c1:[T.met1||0,T.mef1||0]}},mtS=()=>{E.mth=null;ceuMt()};
function ceuMt(){const ar=app.querySelector('.arena');if(!ar)return;const A=ar.getBoundingClientRect(),L=E.tut||E.fase!=='revela'&&E.fase!=='rola'?[]:mtL();const vis=[];L.forEach(([X,T,c,a],i)=>{const z=mtDe(X,T,c),el=$(a);if(!z||!el||T.vida<=0)return;const b=el.getBoundingClientRect();vis.push('mt'+i);if(!ar.mro){ar.mro=new ResizeObserver(()=>ceuMt());ar.mro.observe(ar)}if(a==='mon')setTimeout(()=>{if(el.isConnected&&Math.abs(el.getBoundingClientRect().top-b.top)>4)ceuMt()},260);let d=$('mt'+i);if(!d){d=document.createElement('img');d.id='mt'+i;d.className='ceu';d.src='arte/fmet.webp';d.alt='';ar.append(d)}const lado=a==='eu'?1:-1,w=(30+z.n*9)*(z.q>1?.8:z.q?1:1.25),x=b.left-A.left+b.width/2+lado*(b.width*.35+14)+(c==='1'?-34:0),y=Math.max(a==='mon'?84:62,b.top-A.top-b.height*(z.q>1?.62:z.q?.5:.36)-w*.6);d.style.cssText=`left:${x}px;top:${y}px;width:${w}px;--v:${lado}`;d.classList.toggle('ja',!z.q)});for(const d of ar.querySelectorAll('.ceu'))if(!vis.includes(d.id))d.remove()}
// a queda: vem do alto, pelo lado de dentro da arena, e estoura no alvo
async function caiMtA(a,n,k=0){const[x2,y2]=ponto(a),s=a==='eu'?1:-1,w=(70+n*20),d=$('mt'+k),x1=x2+s*150,y1=y2-300;d?.remove();toca('v2');toca('v3');if(!calmo&&ctx&&FMT.complete&&FMT.naturalWidth){let x=x1,y=y1;const p={k:'x',x:0,y:0,n:1e9,t:0,fn(){ctx.save();soArena();ctx.translate(x,y);ctx.scale(s,1);ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';ctx.drawImage(FMT,-w*.3,-w*.72,w,w*FMT.naturalHeight/FMT.naturalWidth);ctx.restore()}};P.push(p);vai();await anda(520,z=>{const v=z*z*.7+z*.3;x=x1+(x2-x1)*v;y=y1+(y2-y1)*v;window.Cena?.magia(x,y,COR[1],2.4);if(Math.random()<.6)parte(1,x+s*w*.2,y-w*.2,2,10)});p.n=p.t;window.Cena?.magia(0,0,COR[1],0);poe({k:'l',x:0,y:0,c:'#ffb35c',f:.4,n:14})}
 toca('b3');treme(1);impacto(1,x2,y2,16);lascas?.(x2,y2+40,8);for(const z of[70,130,190])onda(x2,y2,'#ffb347',z);faisca(x2,y2,'#ffb347',46,11);if(a!=='mon'&&usaGL())Cena.golpe(a,x2,y2,COR[1],16)}
const ativos=m=>""")
r("if(d)d.innerHTML=n?bolM(n):''}},naLuta","if(d)d.innerHTML=(n?bolM(n):'')+(E.mon?'':mtH(E[q==='eu'?'ele':'eu'],E[q]))}ceuMt()},naLuta")
r("t=[m.mrc&&!E.mon?bolM(m.mrc):'',","t=[m.mrc&&!E.mon?bolM(m.mrc):'',E.mon||E.curto?'':mtH(E[q==='eu'?'ele':'eu'],m),")
r("${(z=>z?bolM(z):'')(mo.dr?(mo.mr0||0)||(mo.mr1||0):mo.mrc||0)}</li>`","${(z=>z?bolM(z):'')(mo.dr?(mo.mr0||0)||(mo.mr1||0):mo.mrc||0)}${E.mon===mo?mtL().map(([X,T,c])=>mtH(X,T,c,1)).join(''):''}</li>`")
# duelo
r("foto();const ev0=[E.eu.epv,E.ele.epv],r=M.aplica(","foto();const mv={eu:[E.eu.met,E.eu.mef],ele:[E.ele.met,E.ele.mef]},ev0=[E.eu.epv,E.ele.epv],r=M.aplica(")
r("const mtDe=(X,T,c='')=>{const h=E.mth,z=h&&h.T===T?h['c'+c]:null,","const mtDe=(X,T,c='')=>{const h=E.mth,z=h?.v?h.v[T===E.eu?'eu':'ele']:h&&h.T===T?h['c'+c]:null,")
r("ca,cb,vb);['eu','ele'].forEach((q,k)=>{if(r['epc_'+q])","ca,cb,vb);E.mth={v:mv};['eu','ele'].forEach((q,k)=>{if(r['epc_'+q])")
r("desce(o,nc);vidas();await T(760)}}\n","""desce(o,nc);vidas();await T(760)}
   const mt=r['met_'+o];if(mt){msg(`<b style="color:#ffb347">O meteoro ${q==='eu'?'que você chamou':'do Piromante'} caiu</b>${EPA[o]?'O espectro perde':o==='eu'?'Você perde':'Ele perde'} ${mt.d}. Nenhum escudo segura.`);await caiMtA(o,mv[o][1],q==='eu'?0:1);numero(x,y-20,'−'+mt.d,'#ffb347');desce(o,mt.d);vidas();await T(900)}
   if(q==='ele'){E.mth=null;marcasT();for(const[z,w]of[['eu','ele'],['ele','eu']])if(r['mec_'+w]){const d=$('mt'+(z==='eu'?0:1));if(d){d.classList.add('cresce');setTimeout(()=>d.classList.remove('cresce'),500)}}}}
""")
r("+(r.nec_ele||0)+mx('eu')","+(r.nec_ele||0)+(r.met_ele?.d||0)+mx('eu')");r("+(r.nec_eu||0)+mx('ele')","+(r.nec_eu||0)+(r.met_eu?.d||0)+mx('ele')")
# criaturas
r("r=M.golpeia(E.dados[i],e,mo,X,f,sc),","mt0=mtG(mo),mn=mo.mef||0,r=M.golpeia(E.dados[i],e,mo,X,f,sc),")
r("if(e===4){if(!rapido)msg('<b>Você carrega</b>Pulou o ataque. Agora ele ataca.');await carga(q)}else{","const cmt=async()=>{if(!r.met){mtS();placa(mo);return}if(!rapido)msg(`<b style=\"color:#ffb347\">O meteoro caiu</b>${nomeMon(mo)} perdeu ${r.met}.`);await caiMtA('mon',mn);const[a,b]=ponto('mon');numero(a,b-50,'−'+r.met,'#ffb347');mtS();placa(mo);await T(rapido?300:650)};if(e===4){if(!rapido)msg('<b>Você carrega</b>Pulou o ataque. Agora ele ataca.');await carga(q);if(r.met){mo.vida-=r.met;seguraD(mo)}await cmt()}else{")
r("numero(x,y-24,'−'+(r.dano-(r.mal||0)),COR[e])","numero(x,y-24,'−'+(r.dano-(r.mal||0)-(r.met||0)),COR[e])")
r("await T(130);g.style.filter=''}","await T(130);g.style.filter='';await cmt()}")
r("[e<4&&`monstro −${","[(e<4||r.met)&&`monstro −${")
r("pinta();$('est').innerHTML='';placa(mo);const[x,y]=ponto('mon');","pinta();$('est').innerHTML='';M.herdaMt(E[q],mo);marcasT();placa(mo);const[x,y]=ponto('mon');")
# dragão: um meteoro para cada mago
r("if(sc)await solto(q,sc);if(e===4){await carga(q);continue}","if(sc)await solto(q,sc);{mtG(mo);const mn=mo['mef'+k]||0,f=M.caiMt(X,mo,k);if(f){msg(`<b style=\"color:#ffb347\">O meteoro ${k?'dele':'que você chamou'} caiu</b>${nm} perdeu ${f}.`);await caiMtA('mon',mn,k);const v=tot[k]+=M.fereDragao(mo,X,k,f),[a,b]=ponto('mon');numero(a,b-50,'−'+v,'#ffb347');mtS();placa(mo);await T(500);if(mo.vida<=0)break}mtS()}if(e===4){await carga(q);continue}")
r(",v=tot[k]=M.fereDragao(mo,X,k,dn),[x,y]=ponto('mon');",",v=M.fereDragao(mo,X,k,dn),[x,y]=ponto('mon');tot[k]+=v;M.cresceMt(X,mo,e===1&&dn>0,k);") if t.count(",v=tot[k]=M.fereDragao(mo,X,k,dn),[x,y]=ponto('mon');") else r("const v=tot[k]=M.fereDragao(mo,X,k,dn),[x,y]=ponto('mon');","const v=M.fereDragao(mo,X,k,dn),[x,y]=ponto('mon');tot[k]+=v;M.cresceMt(X,mo,e===1&&dn>0,k);")
r("</style>",""".mtc{display:inline-flex!important;align-items:center;gap:5px;color:#ffd9a0!important;font:600 15px/1.1 Barlow,sans-serif;white-space:nowrap;text-shadow:0 1px 3px #000}.mtc img{width:20px;height:20px;object-fit:cover;object-position:0 100%}.mtc b{font:700 20px/1 Teko,sans-serif;color:#ffb347;padding-top:2px}.mtc.ja{color:#fff!important}.mtc.ja b{color:#ff8a4a}.plc .mtc{background:#06181e!important;border-radius:8px;padding:3px 7px!important;font-size:14px}.passos .plc:has(.mtc){grid-template-columns:auto 1fr auto auto}.vida.ele .mrb .mtc{flex-direction:row-reverse}
.ceu{position:absolute;pointer-events:none;translate:-50% -50%;scale:var(--v,1) 1;z-index:1;transition:width .5s ease-out,top .8s ease-in-out;animation:ceu 2.6s ease-in-out infinite;filter:drop-shadow(0 0 7px #ff8a2a88)}.ceu.cresce{filter:brightness(1.8) drop-shadow(0 0 12px #ffb347)}@keyframes ceu{50%{transform:translateY(5px)}}@media (prefers-reduced-motion:reduce){.ceu{animation:none}}
</style>""")
open(F,'w').write(t)
