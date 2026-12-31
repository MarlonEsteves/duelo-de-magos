# Tempestário na tela: raios guardados, a nuvem e a tempestade, a vila e a classe
import re,json
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:170]);t=t.replace(a,b)
r("VERP=44","VERP=45")
# --- textos da classe
r("ele cura ${M.CLC[l]} de vida no lugar da luz.`]},ESPS","ele cura ${M.CLC[l]} de vida no lugar da luz.`],tempestario:['Tempestário',l=>`tempestade: cada dado 1 ou ${M.RAV} guarda um raio, e o terceiro tira ${M.RAF}`,'#f4f06a',l=>`Todo dado 1 ou ${M.RAV} dele guarda um raio, seja qual for a magia. No terceiro raio, a tempestade cai na hora e tira ${M.RAF}. Os raios ficam guardados de uma rodada para a outra, e nenhum escudo segura a queda.`]},ESPS")
r("clerigo:'do Clérigo',critico","clerigo:'do Clérigo',tempestario:'do Tempestário',critico");r("clerigo:'na luz e na cura do Clérigo'}","clerigo:'na luz e na cura do Clérigo',tempestario:'na queda da tempestade'}")
r("ela devolve tudo o que segurar.`}}","ela devolve tudo o que segurar.`},get tempestario(){return`A tempestade tira ${M.RAF} em qualquer level. Os raios também ficam guardados entre uma criatura e outra, e o dado usado para carregar conta.`}}")
r("ali a luz para de nascer.']}","ali a luz para de nascer.'],tempestario:['Dado baixo é bom para você: junte raios e não gaste carga na hora em que a tempestade já vai cair.','conte os raios dele. Com dois guardados, entre na rodada com vida para aguentar a queda.']}")
r('const ARTI=new Set([','const ARTI=new Set(["tempestario", ')
r("clerigo:'Cria um escudo de luz que","tempestario:'Guarda um raio em cada dado 1 ou 2, e no terceiro a tempestade cai. Nenhum escudo segura, então conte os raios.',clerigo:'Cria um escudo de luz que")
# --- a vila e o mapa
r("quem:'Teodan',fig:16,pal:15,n:0},","quem:'Teodan',fig:16,pal:15,n:0},{t:'vila',rg:1,k:0,id:'vtem',cl:'tempestario',ens:1,nome:'Vila do Trovão',quem:'Nalia',fem:1,fig:17,pal:16,n:0},")
for a,b in(("Liberte as seis vilas","Liberte as sete vilas"),("Seis vilas precisam de ajuda","Sete vilas precisam de ajuda"),("Seis vilas caíram na mesma noite","Sete vilas caíram na mesma noite")):r(a,b)
r(" cter:'Ele sabia"," vtem:'Na noite em que ele chegou, os raios caíram todos no mesmo ponto do céu, bem acima dos reinos. Tem alguma coisa acordando lá em cima.',\n cter:'Ele sabia")
J=json.load(open('mapa12.json'));i=t.index("const MAPH=");j=t.index("\n",i);t=t[:i]+f"const MAPH={J['h']},NODO={json.dumps(J['nodo'])},FAIXA={json.dumps(J['faixa'])},TRILHA={json.dumps(J['trilha'])},TITR={json.dumps(J['tit'])};"+t[j:]
t,n=re.subn(r"aspect-ratio:100/[\d.]+","aspect-ratio:100/"+str(J['h']),t);assert n==1,n
r("arte/mapau.webp","arte/mapat.webp",t.count("arte/mapau.webp"))
# --- a história nova do usuário: os dragões não são os vilões, e quem usa o capuz tem medo de que eles voltem. As falas só dão pistas
r("Ele bebeu da fonte e a água escureceu. Disse que o selo dos dragões foi feito de luz, e que luz também se apaga.","A luz que eu uso é só um resto da que o mundo já teve. Ele quis apagar até isso, e disse que o mundo vive bem sem luz e sem sombra.")
r("Os mortos têm medo dele. Perguntei quem ele é","Os mortos ainda guardam um resto de sombra, e têm medo dele. Perguntei quem ele é")
r("replace('Dragão','Sombra do')","replace('Dragão','Espírito do')")
r("e a sombra do dragão escapou.","e o espírito de um dragão escapou.")
r("e ${M.SGC} cristais do elemento que você escolher.</p><p>Na história,","e ${M.SGC} cristais do elemento que você escolher. Ninguém sabe por que um dragão deixaria a própria força com quem lutou contra ele.</p><p>Na história,")
r("Quebrar as pedras não basta. Para abrir o selo ele precisa","Só as pedras não bastam. Para mexer no selo ele precisa")
r("A nossa ele já quebrou.","A nossa ele levou inteira, com todo o cuidado.")
r("Quem usa o capuz viu a nossa luta inteira e foi embora sorrindo.","Quem usa o capuz viu a nossa luta inteira. Quando ouviu a rachadura, ele teve medo.")
# --- raios guardados e a nuvem em cima do alvo
r("const ativos=m=>","""// Tempestário: raios guardados. E.rah segura o número antigo até a hora certa do golpe
const qD=X=>X===E.eu?'eu':'ele',raN=X=>X.cam==='tempestario'&&X.vida>0?E.rah?.[qD(X)]??X.rai??0:-1,
 raH=X=>{const n=raN(X);return n<0?'':`<span class="rac${n===M.RAX-1?' ja':''}" aria-label="${n} de ${M.RAX} raios">${[...Array(M.RAX)].map((_,i)=>`<i class="${i<n?'on':''}">${RAIO}</i>`).join('')}</span>`};
function ceuRa(){const ar=app.querySelector('.arena');if(!ar)return;const A=ar.getBoundingClientRect();for(const q of['eu','ele']){const id='nu'+q,X=E[q],n=raN(X),m=E.mon,a=m?m.dr||m.q===q?'mon':'':q==='eu'?'ele':'eu',el=a&&$(a);let d=$(id);if(E.tut||n<1||!el||E.fase!=='revela'&&E.fase!=='rola'){d?.remove();continue}if(!ar.mro){ar.mro=new ResizeObserver(()=>ceuMt());ar.mro.observe(ar)}const b=el.getBoundingClientRect();if(!d){d=document.createElement('img');d.id=id;d.className='nuv';d.src='arte/fraio.webp';d.alt='';ar.append(d)}const w=(ar.clientHeight>330?70:50)+n*16;d.style.cssText=`left:${b.left-A.left+b.width/2+(a==='eu'?-1:1)*(m?b.width*.3:0)+(m?.dr&&q==='ele'?-46:0)}px;top:${Math.max(m?84:72,b.top-A.top-w*.5)}px;width:${w}px`;d.classList.toggle('ja',n===M.RAX-1)}}
// um raio torto do alto até o ponto
function riscaRa(x1,y1,x2,y2,n,w){const L=[];let k=9;for(let i=0;i<=k;i++){const z=i/k;L.push([x1+(x2-x1)*z+(i&&i<k?R(-16,16):0),y1+(y2-y1)*z])}poe({k:'x',x:0,y:0,n,fn(p,z){ctx.save();soArena();ctx.globalAlpha=(1-z)*(Math.floor(p.t/2)%2?.55:1);ctx.lineJoin='round';for(const[c,l]of[['#f4f06a66',w*3.4],['#fff27a',w*1.5],['#ffffff',w*.6]]){ctx.strokeStyle=c;ctx.lineWidth=l;ctx.beginPath();L.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.stroke()}ctx.restore()}})}
// o dado baixo virou raio
async function guardaRa(q,rapido){const[x,y]=ponto(q);E.rah&&(E.rah[q]=E[q].rai);toca('carga');faisca(x,y,'#f4f06a',16,6);numero(Math.max(90,Math.min(x,app.clientWidth-90)),y-34,'+1 raio','#f4f06a',1);marcasT();await T(rapido?160:380)}
// a tempestade: escurece, três raios caem no alvo
async function caiRa(a,q){const[x,y]=ponto(a);E.rah&&(E.rah[q]=M.RAX);marcasT();const nv=$('nu'+q),A0=app.getBoundingClientRect(),nb=nv?.getBoundingClientRect(),y0=nb?nb.top-A0.top+nb.height*.6:y-300,x0=nb?nb.left-A0.left+nb.width/2:x;nv?.classList.add('cai');if(!calmo){noite(46,.42);await T(240);for(let i=0;i<3;i++){riscaRa(x0+(i-1)*34,y0,x+R(-14,14),y+R(-10,30),16,i===2?4:2.6);poe({k:'l',x:0,y:0,c:'#fff8b0',f:i===2?.42:.2,n:9});toca(i===2?'b3':'b2');treme(i===2?1:0);faisca(x,y+10,'#fff27a',16,8);await T(130)}}else toca('b3');for(const z of[70,130])onda(x,y,'#f4f06a',z);faisca(x,y,'#fff27a',40,11);if(a!=='mon'&&usaGL())Cena.golpe(a,x,y,'#f4f06a',14);if(E.rah)E.rah[q]=0;marcasT()}
const ativos=m=>""")
r("(E.mon?'':mtH(E[q==='eu'?'ele':'eu'],E[q]))}ceuMt()}","(E.mon?'':mtH(E[q==='eu'?'ele':'eu'],E[q]))+raH(E[q])}ceuMt()}")
r("if(!vis.includes(d.id))d.remove()}","if(!vis.includes(d.id))d.remove();ceuRa()}")
r("function ceuMt(){const ar=app.querySelector('.arena');if(!ar)return;","function ceuMt(){const ar=app.querySelector('.arena');if(!ar||!E?.eu)return;")
r("t=[m.mrc&&!E.mon?bolM(m.mrc):'',","t=[m.mrc&&!E.mon?bolM(m.mrc):'',raH(m),")
# duelo
r("foto();const mv={eu:","foto();E.rah={eu:E.eu.rai||0,ele:E.ele.rai||0};const mv={eu:")
r("   const mt=r['met_'+o];if(mt){","   if(r['rai_'+o]&&!r['tem_'+o])await guardaRa(q);const te=r['tem_'+o];if(te){msg(`<b style=\"color:#f4f06a\">${q==='eu'?'A sua tempestade':'A tempestade dele'} caiu</b>${EPA[o]?'O espectro perde':o==='eu'?'Você perde':'Ele perde'} ${te.d}. Nenhum escudo segura.`);await caiRa(o,q);numero(x,y-20,'−'+te.d,'#f4f06a');desce(o,te.d);vidas();await T(850)}\n   const mt=r['met_'+o];if(mt){")
r("if(q==='ele'){E.mth=null;marcasT();","if(q==='ele'){E.mth=null;E.rah=null;marcasT();")
r("+(r.met_ele?.d||0)+(r.lv_eu||0)","+(r.met_ele?.d||0)+(r.tem_ele?.d||0)+(r.lv_eu||0)");r("+(r.met_eu?.d||0)+(r.lv_ele||0)","+(r.met_eu?.d||0)+(r.tem_eu?.d||0)+(r.lv_ele||0)")
# criaturas
r("mt0=mtG(mo),mn=mo.mef||0,","mt0=mtG(mo),mn=mo.mef||0,ra0=E.rah={eu:E.eu.rai||0,ele:E.ele.rai||0},")
r("const cmt=async()=>{","const cra=async()=>{if(r.rai&&!r.tem)await guardaRa(q,rapido);if(r.tem){if(!rapido)msg(`<b style=\"color:#f4f06a\">A tempestade caiu</b>${nomeMon(mo)} perdeu ${r.tem}.`);await caiRa('mon',q);const[a,b]=ponto('mon');numero(a,b-50,'−'+r.tem,'#f4f06a');placa(mo);await T(rapido?300:650)}E.rah=null;marcasT()};const cmt=async()=>{await cra();")
r("await carga(q);if(r.met){mo.vida-=r.met;seguraD(mo)}","await carga(q);if(r.met||r.tem){mo.vida-=(r.met||0)+(r.tem||0);seguraD(mo)}")
r("'−'+(r.dano-(r.mal||0)-(r.met||0)),COR[e])","'−'+(r.dano-(r.mal||0)-(r.met||0)-(r.tem||0)),COR[e])");r("[(e<4||r.met)&&`monstro","[(e<4||r.met||r.tem)&&`monstro")
# dragão
r("if(sc)await solto(q,sc);{mtG(mo);","if(sc)await solto(q,sc);{E.rah={eu:E.eu.rai||0,ele:E.ele.rai||0};const n0=X.rai,f=M.raio(X,[E.dados,E.dadosE][k][i]);if(f){msg(`<b style=\"color:#f4f06a\">${k?'A tempestade dele':'A sua tempestade'} caiu</b>${nm} perdeu ${f}.`);await caiRa('mon',q);const v=tot[k]+=M.fereDragao(mo,X,k,f),[a,b]=ponto('mon');numero(a,b-50,'−'+v,'#f4f06a');placa(mo);await T(500)}else if(X.rai!==n0)await guardaRa(q,1);E.rah=null;marcasT();if(mo.vida<=0)break}{mtG(mo);")
r("PARTE=['luz','epv',","PARTE=['rai','luz','epv',");r("PARTE.slice(0,43)","PARTE.slice(0,44)",t.count("PARTE.slice(0,43)"))
r("</style>",""".rac{display:inline-flex!important;gap:1px;vertical-align:middle;background:none!important;padding:1px 0!important}.rac i{width:17px;height:19px;color:#8fa0a866;display:block}.rac i svg{width:100%;height:100%;display:block}.rac i.on{color:#f4f06a;filter:drop-shadow(0 0 5px #f4f06a)}.rac.ja i.on{animation:rac 1s ease-in-out infinite}@keyframes rac{50%{filter:drop-shadow(0 0 9px #fff27a) brightness(1.3)}}
.nuv{position:absolute;pointer-events:none;translate:-50% -50%;z-index:1;transition:scale .25s ease-out,width .5s ease-out,top .8s ease-in-out;animation:ceu 2.8s ease-in-out infinite;filter:drop-shadow(0 0 6px #f4f06a66)}.nuv.cai{scale:1.55;filter:drop-shadow(0 0 16px #f4f06a) brightness(1.5);animation:none}.nuv.ja{filter:drop-shadow(0 0 10px #f4f06a) brightness(1.25)}@media (prefers-reduced-motion:reduce){.nuv,.rac.ja i.on{animation:none}}
</style>""")
open(F,'w').write(t)
