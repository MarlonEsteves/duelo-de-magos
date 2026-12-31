# Clérigo na tela: escudo de luz, a vila e a classe
import re,json,os
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:170]);t=t.replace(a,b)
r("VERP=43","VERP=44")
# --- textos da classe
r("e nenhum escudo segura.`]},ESPS","e nenhum escudo segura.`],clerigo:['Clérigo',l=>`luz: ganha um escudo de ${M.CLC[l]} por rodada, que devolve metade do que segura`,'#ffe9b0',l=>`No fim da rodada, com mais da metade da vida, ganha ${M.CLC[l]} de escudo de luz, até ${M.CLX}. A luz segura os golpes antes da Couraça e devolve sozinha metade do que segurar. Com metade da vida ou menos, ele cura ${M.CLC[l]} de vida no lugar da luz.`]},ESPS")
r("piromante:'do Piromante',critico","piromante:'do Piromante',clerigo:'do Clérigo',critico");r("piromante:'na queda do meteoro'}","piromante:'na queda do meteoro',clerigo:'na luz e na cura do Clérigo'}")
r("ele cai na próxima.`}}","ele cai na próxima.`},get clerigo(){return`A luz passa de uma rodada para a outra, até ${M.CLX}. O Perfurante atravessa parte dela, e a queda do meteoro e as marcas do Bruxo passam direto. Na história, com o set completo do Clérigo, ela devolve tudo o que segurar.`}}")
r("nenhum escudo segura.']}","nenhum escudo segura.'],clerigo:['Fique acima da metade da vida para a luz nascer toda rodada. Uma poção na hora certa traz a luz de volta.','bata forte cedo e leve o Clérigo para menos da metade da vida: ali a luz para de nascer.']}")
r('const ARTI=new Set([','const ARTI=new Set(["clerigo", ')
r("piromante:'Chama um meteoro que cai","clerigo:'Cria um escudo de luz que devolve metade do que segura. Leve a vida para menos da metade e a luz para de nascer.',piromante:'Chama um meteoro que cai")
r("${fazA(c,M.bonusS(c,n,g))}</small>`","${fazA(c,M.bonusS(c,n,g))}${n===6&&c==='clerigo'?'. A luz devolve tudo o que segurar':''}</small>`")
# --- a vila e o mapa
r("quem:'Sira',fem:1,fig:15,pal:14,n:0},","quem:'Sira',fem:1,fig:15,pal:14,n:0},{t:'vila',rg:1,k:0,id:'vcle',cl:'clerigo',ens:1,nome:'Vila da Fonte',quem:'Teodan',fig:16,pal:15,n:0},")
# saves antigos: cada versão (vg) tem uma vila a mais antes da estrada das cidades
r("o.vg>1?o.f:o.vg?o.f+(o.f>=GF-1?1:0):","o.vg?o.f+(o.f>=8+o.vg?Math.max(0,GF-8-o.vg):0):");r("vg:2","vg:GF-8",t.count("vg:2"));r("if(!(s.vg>1)){s.f=convF(s);s.vg=2}","if(!(s.vg>=GF-8)){s.f=convF(s);s.vg=GF-8}")
for a,b in(("Liberte as cinco vilas","Liberte as seis vilas"),("Cinco vilas precisam de ajuda","Seis vilas precisam de ajuda"),("Cinco vilas caíram na mesma noite","Seis vilas caíram na mesma noite")):r(a,b)
r(" cter:'Ele sabia"," vcle:'Ele bebeu da fonte e a água escureceu. Disse que o selo dos dragões foi feito de luz, e que luz também se apaga.',\n cter:'Ele sabia")
# mural: o selo do centro se divide entre o último ancião e quem ensina uma classe nova
i=t.index("pecaM=n=>{if(n>11)");j=t.index("const c=n%4",i)
t=t[:i]+"pecaM=n=>{if(n>11){const q=HUMV.length-12,p=k=>{const a=(k/q*360-90)*Math.PI/180;return`${(200+46*Math.cos(a)).toFixed(1)} ${(150+46*Math.sin(a)).toFixed(1)}`},k=n-12;return`M200 150L${p(k)}A46 46 0 0 1 ${p(k+1)}z`}"+t[j:]
J=json.load(open('mapa11.json'));i=t.index("const MAPH=");j=t.index("\n",i);t=t[:i]+f"const MAPH={J['h']},NODO={json.dumps(J['nodo'])},FAIXA={json.dumps(J['faixa'])},TRILHA={json.dumps(J['trilha'])},TITR={json.dumps(J['tit'])};"+t[j:]
t,n=re.subn(r"aspect-ratio:100/[\d.]+","aspect-ratio:100/"+str(J['h']),t);assert n==1,n
r("arte/mapav.webp","arte/mapau.webp",t.count("arte/mapav.webp"))
# --- escudo de luz
r("const ESQ=['primo','refl'];","const ESQ=['primo','refl','luz'];")
r("async function cobriu(q,n){","""// a luz do Clérigo: segura o golpe, e metade volta sozinha para quem bateu
async function cobreL(q,n){const X=E[q],[x,y]=ponto(q);bateEsc(q,'luz');toca('escudo');onda(x,y,'#ffe9b0',120);faisca(x,y,'#fff3c8',18,6);numero(Math.max(100,Math.min(x,app.clientWidth-100)),y-50,`Luz −${n}`,'#ffe9b0',1);vidas();await T(X.luz?300:420)}
function ganhaL(q){const n=E[q].cam==='clerigo'&&E[q].luzg;if(!n)return 0;E[q].luzg=0;const[x,y]=ponto(q);if(q!=='eu')bateEsc(q,'luz');toca('bom');onda(x,y,'#ffe9b0',110);numero(Math.max(90,Math.min(x,app.clientWidth-90)),y-20,`+${n} de luz`,'#ffe9b0',1);vidas();return n}
async function cobriu(q,n){""")
i=t.index('m.cour>0?`<span class="cou" aria-label');j=t.index("</span>`:''",i)+len("</span>`:''");c=t[i:j]
t=t[:i]+"""(m.luz>0?`<span class="cou luz" aria-label="Escudo de luz: aguenta ${m.luz}"><img src="arte/s_luz.webp" alt="">${m.luz}</span>`:'')+("""+c+")"+t[j:]
# duelo
r("if(c)await cobriu(q,c);if(d>0)await fere(q,d,e);else if(!p&&!c)","const lz=r['luz_'+q]||0;if(lz)await cobreL(q,lz);if(c)await cobriu(q,c);if(d>0)await fere(q,d,e);else if(!p&&!c&&!lz)")
r("a<4?chega('ele',a):0]);await T(450);","a<4?chega('ele',a):0]);await T(450);\n  for(const[q,o]of[['eu','ele'],['ele','eu']])if(r['lv_'+q])await voltaLz(q,o,r['lv_'+q],q==='eu'?b:a);")
r("  const chega=async(q,e)=>","  const voltaLz=async(q,o,n,e)=>{msg(`<b style=\"color:#ffe9b0\">${q==='eu'?'Sua luz':'A luz dele'} devolveu ${n}</b>`);toca('bom');const[x1,y1]=ponto(q),[x2,y2]=ponto(o);onda(x1,y1,'#ffe9b0',90);if(!calmo)await anda(330,k=>{const v=k*k;for(let i=0;i<2;i++)poe({k:'g',x:x1+(x2-x1)*v+R(-6,6),y:y1+(y2-y1)*v+R(-6,6),c:'#ffe9b0',w:R(8,16),cresce:-.4,n:20,vy:R(-1,1),vx:R(-1,1)})});onda(x2,y2,'#ffe9b0',100);faisca(x2,y2,'#fff3c8',30,8);await fere(o,n,e<4?e:0);await T(420)};\n  const chega=async(q,e)=>")
r("if(r.rep[q]||r['rc_'+q]){","if(r.rep[q]||r['rc_'+q]||r['rl_'+q]){");r("if(r['rc_'+q])await cobriu(o,r['rc_'+q]);await fere(o,r.rep[q],2);await T(420)}","if(r['rl_'+q])await cobreL(o,r['rl_'+q]);if(r['rc_'+q])await cobriu(o,r['rc_'+q]);if(r.rep[q])await fere(o,r.rep[q],2);await T(420);if(r['rv_'+q])await voltaLz(o,q,r['rv_'+q],2)}")
r("cour:'da Couraça'}","cour:'da Couraça',luz:'da luz'}");r("SGR={cour:'Couraça',","SGR={luz:'Luz',cour:'Couraça',");r("cour:'#dbe6f2',primo:'#ffd663'","luz:'#ffe9b0',cour:'#dbe6f2',primo:'#ffd663'")
r("return Object.entries(v).filter(x=>x[1]>0).map(([k,n])=>[k,n])}","{const l=r['rl_'+(t==='ele'?'eu':'ele')];if(l)v.luz=(v.luz||0)+l}return Object.entries(v).filter(x=>x[1]>0).map(([k,n])=>[k,n])}")
r("+(r.met_ele?.d||0)+mx('eu')","+(r.met_ele?.d||0)+(r.lv_eu||0)+(r.rv_ele||0)+mx('eu')");r("+(r.met_eu?.d||0)+mx('ele')","+(r.met_eu?.d||0)+(r.lv_ele||0)+(r.rv_eu||0)+mx('ele')")
r("if(f.eu.cu||f.ele.cu){vidas();await T(420)}","{const g=ganhaL('eu')+ganhaL('ele');if(g||f.eu.cu||f.ele.cu){vidas();await T(g?650:420)}}")
# criaturas e dragão
r("if(r.cou){X.cour-=r.cou;await cobriu(q,r.cou)}","if(r.luz)await cobreL(q,r.luz);if(r.cou){X.cour-=r.cou;await cobriu(q,r.cou)}");r("else if(!r.cou&&!r.desv)numero","else if(!r.cou&&!r.luz&&!r.desv)numero")
r("if(r.cou){X.cour-=r.cou;await cobriu('eu',r.cou)}","if(r.luz)await cobreL('eu',r.luz);if(r.cou){X.cour-=r.cou;await cobriu('eu',r.cou)}");r("else if(!r.cou)numero(A,B-10,'0'","else if(!r.cou&&!r.luz)numero(A,B-10,'0'")
r("const g=M.fimLeva(X);recuaE();if(g)cura(mo.q,g)","const g=M.fimLeva(X);recuaE();if(g)cura(mo.q,g);if(X.vida>0&&ganhaL(mo.q)&&!rapido)await T(450)")
r("if(r.cou){X.cour-=r.cou;bateEsc(q,'escudo')","if(r.luz){bateEsc(q,'luz');onda(x,y,'#ffe9b0',120);numero(Math.max(100,Math.min(x,app.clientWidth-100)),y-78,`Luz −${r.luz}`,'#ffe9b0',1)}if(r.cou){X.cour-=r.cou;bateEsc(q,'escudo')")
r("z.cou&&`<i class=\"sgl\">Couraça","z.luz&&`<i class=\"sgl\">Luz segurou ${z.luz}</i>`,z.cou&&`<i class=\"sgl\">Couraça");r("z.volta&&`<i class=\"sgl\">Revide devolveu ${z.volta}</i>`","z.lv&&`<i class=\"sgl\">Luz devolveu ${z.lv}</i>`,z.volta>(z.lv||0)&&`<i class=\"sgl\">Revide devolveu ${z.volta-(z.lv||0)}</i>`")
r("if(gs[0]+gs[1]){vidas();msg('<b style=\"color:#7dffa8\">O Druida curou os dois</b>');await T(700)}","const gl=ganhaL('eu')+ganhaL('ele');if(gs[0]+gs[1]||gl){vidas();if(gs[0]+gs[1]&&P.some(X=>X.cam==='druida'))msg('<b style=\"color:#7dffa8\">O Druida curou os dois</b>');await T(700)}")
r("PARTE=['epv',","PARTE=['luz','epv',");r("PARTE.slice(0,42)","PARTE.slice(0,43)",t.count("PARTE.slice(0,42)"))
r("</style>",".esq.luz{opacity:.62;filter:drop-shadow(0 0 12px #ffe9b0)}.esq.bate.luz{opacity:.95}.cou.luz{color:#ffe9b0;margin-right:5px}\n</style>")
open(F,'w').write(t)
