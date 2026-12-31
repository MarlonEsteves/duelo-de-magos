# os 12 reinos na tela: um ancião, uma arena e uma insígnia para cada classe
import json,re
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;c=t.count(a);assert (c==n if n else c>0),(c,a[:170]);t=t.replace(a,b)
r("VERP=45","VERP=46")
# --- os reinos. k = o que cai ali (peças e cristal), pal = pintura da arena
R=[('Vale da Lua','do Vale da Lua','Ossian',0,'#7dffe0','xama',0,0,'r0'),('Ruínas do Sol','das Ruínas do Sol','Baltar',0,'#ffc65c','alquimista',1,1,'r1'),
('Cachoeiras Antigas','das Cachoeiras Antigas','Morwen',1,'#5ec8ff','druida',0,17,'rdru'),('Planalto dos Gigantes','do Planalto dos Gigantes','Brannor',0,'#c9b07a','guardiao',1,18,'rgua'),
('Montanha de Fogo','da Montanha de Fogo','Nerus',0,'#ff7a4d','necromante',2,2,'r2'),('Floresta Rubra','da Floresta Rubra','Velkan',0,'#ff5a4a','feiticeiro',2,19,'rfei'),
('Ilhas do Céu','das Ilhas do Céu','Zefira',1,'#c9b6ff','arcanista',3,20,'rarc'),('Picos de Gelo','dos Picos de Gelo','Isolda',1,'#a8dcff','cronomante',3,4,'r3'),
('Vale dos Meteoros','do Vale dos Meteoros','Kaldor',0,'#ff9a3c','piromante',2,21,'rpir'),('Costa das Tormentas','da Costa das Tormentas','Varok',0,'#f4f06a','tempestario',3,22,'rtem'),
('Santuário da Aurora','do Santuário da Aurora','Alba',1,'#ffe9b0','clerigo',1,23,'rcle'),('Abismo de Cristal','do Abismo de Cristal','Goran',0,'#7dff9c','bruxo',4,5,'r4')]
FIGS={'r0':1,'r1':2,'r2':3,'r3':7,'r4':8,'rdru':18,'rgua':19,'rfei':20,'rarc':21,'rpir':22,'rtem':23,'rcle':24}
LG={'r0':1,'r1':3,'rdru':2,'rgua':6,'r2':5,'rfei':0,'rarc':4,'r3':7,'rpir':5,'rtem':3,'rcle':8,'r4':9}
CA={'r0':[('Lago',[0,0,0],None)],'r1':[('Templo',[1,1,1],[1,1,1])],'rdru':[('Bosque',[0,3,0],[1,0,1])],'rgua':[('Desfiladeiro',[3,3,3],[0,1,0])],'r2':[('Rio de lava',[1,1,1],None)],'rfei':[('Clareira Rubra',[1,1,1],[0,1,1])],
'rarc':[('Ponte das Nuvens',[2,2,2],[1,0,1])],'r3':[('Geleira',[0,0,0],[1,1,1])],'rpir':[('Campo de Crateras',[1,3,1],[1,1,0])],'rtem':[('Rochedos',[0,2,0],[0,1,1])],'rcle':[('Campos Brancos',[2,0,2],[1,1,0])],'r4':[('Mina',[3,3,3],[0,0,1]),('Salão de Cristal',[1,3,2],[0,1,1])]}
i=t.index(" {nome:'Vale da Lua'");j=t.index("}];",i)+3
t=t[:i]+',\n'.join(" {nome:'%s',do:'%s',mestre:'%s',%scor:'%s',cl:'%s',k:%d,pal:%d,id:'%s'}"%(n,d,m,'fem:1,' if fe else '',c,cl,k,pal,id) for n,d,m,fe,c,cl,k,pal,id in R)+'];'+t[j:]
i=t.index(" {t:'caca',rg:3,k:0,p:10,nome:'Lago'");j=t.index("}];",i)+3;L=[]
for n,x in enumerate(R):
    k,pal,id=x[6],x[7],x[8];o=[]
    for nm,el,s in CA[id]:o.append("{t:'caca',rg:%d,r:%d,k:%d,p:%d,pal:%d,nome:'%s',el:%s%s}"%(3+n,n,k,10+2*n,pal,nm,json.dumps(el),',s:'+json.dumps(s) if s else ''))
    o.append("{t:'mestre',rg:%d,r:%d,k:%d,p:%d,lg:%d,id:'%s',fig:%d,pal:%d,n:%s}"%(3+n,n,k,11+2*n,LG[id],id,FIGS[id],pal,'.9' if n==0 else '1'));L.append(' '+','.join(o))
t=t[:i]+',\n'.join(L)+'];'+t[j:]
# --- quem é quem: f.r = número do reino na viagem
r("f.rg?REINO[f.k].nome:'Escola de Magia'","f.rg?REINO[f.r].nome:'Escola de Magia'");r("f.t==='mestre'?REINO[f.k].fem:f.fem","f.t==='mestre'?REINO[f.r].fem:f.fem");r("f.t==='mestre'?REINO[f.k].mestre:nomeF(f)","f.t==='mestre'?REINO[f.r].mestre:nomeF(f)")
r("`${CAM[classeF(f)][0]} ${REINO[f.k].fem?'Anciã':'Ancião'}`","`${CAM[classeF(f)][0]} ${REINO[f.r].fem?'Anciã':'Ancião'}`");r("f.nome||REINO[f.k].mestre","f.nome||REINO[f.r].mestre");r("f.t==='mestre'&&f.k===k)","f.t==='mestre'&&f.r===k)")
r("f.nome||REINO[f.k].nome}</small>","f.nome||REINO[f.r].nome}</small>");r("CAM[f.cl][2]:REINO[f.k].cor","CAM[f.cl][2]:f.r!=null?REINO[f.r].cor:'#7dffe0'");r("Conquiste ${REINO[f.k-1].nome}","Conquiste ${REINO[f.r-1].nome}")
r("O reino ${REINO[p.k].nome} está aberto","O reino ${REINO[p.r].nome} está aberto");r("R=REINO[f.k],novo=","R=REINO[f.r],novo=");r("med&&novo&&f.k===1","med&&novo&&f.r===1");r("novo&&(med&&!f.k||","novo&&(med&&!f.r||")
r("fu=f?palF(f)??f.k:3","fu=f?palF(f)??f.k:3")
r('<img class="ins" src="arte/b${f.k}.webp" alt="">','<span class="ins" role="img" aria-label="Insígnia" style="aspect-ratio:1;${insB(f.r)}"></span>')
r('${novo&&(med||f.ens)?`<p>Você aprendeu a classe','${novo&&(med&&reiA(classeF(f))>=0||f.ens)?`<p>Você aprendeu a classe')
# --- insígnias: cada ancião dá a sua
r("const insigDe=f=>REINO.filter((r,k)=>f>ultima(k)).length","const insigDe=x=>REINO.filter((r,k)=>temI(x,k)).length")
r(" primeira=k=>k?ultima(k-1)+1:0,"," temI=(x,k)=>x.f>ultima(k)&&!(x.pe||[]).includes(REINO[k].id),insI=k=>`<span class=\"insg\" style=\"${insB(k)}\"></span>`,insB=k=>`background:url(arte/ins.webp) ${k%4*100/3}% ${(k>>2)*50}%/400% 300%`,reiA=c=>M.CAMA.includes(c)?REINO.findIndex(r=>r.cl===c):-1,primeira=k=>k?ultima(k-1)+1:0,")
r("ms=REINO.filter((r,k)=>H.f>ultima(k)).length","ms=insigDe(H)");r("ms=insigDe(x.f)","ms=insigDe(x)");r("mestres vencidos","insígnias",2)
r("const g=H.f>ultima(k);return `<div class=\"${g?'':'fe'}\"><img src=\"arte/b${k}.webp\" alt=\"\">","const g=temI(H,k);return `<div class=\"${g?'':'fe'}\">${insI(k)}");r("const g=x.f>ultima(k);return `<div class=\"${g?'':'fe'}\"><img src=\"arte/b${k}.webp\" alt=\"\">","const g=temI(x,k);return `<div class=\"${g?'':'fe'}\">${insI(k)}")
r("REINO.map((r,k)=>x.f>ultima(k)?`<img src=\"arte/b${k}.webp\" alt=\"${r.nome}\">`:'').join('')","REINO.map((r,k)=>temI(x,k)?insI(k):'').join('')");r("abaR==='ins'?insigDe(x.f)","abaR==='ins'?insigDe(x)",2);r("q.filter(x=>insigDe(x.f))","q.filter(x=>insigDe(x))")
r("style=\"background-image:url(arte/${ok&&f.t==='mestre'?`b${f.k}.webp`:retrato(f)})\"","style=\"${ok&&f.t==='mestre'?insB(f.r):`background-image:url(arte/${retrato(f)})`}\"")
r("apC=()=>{const n=insigDe(H.f);return M.CAMINHOS.filter(c=>{const k=Object.values(M.CAMR).indexOf(c);return k<0?!VILC[c]||feita(FASES.indexOf(VILC[c])):k<n})}","apC=()=>M.CAMINHOS.filter(c=>{const k=reiA(c);return k<0?!VILC[c]||feita(FASES.indexOf(VILC[c])):temI(H,k)})")
r("q=Object.values(M.CAMR).indexOf(p.c);","q=REINO.findIndex(r=>r.cl===p.c);");t=t.replace("Object.values(M.CAMR).indexOf(","reiA(")
r("{if(H.f>ultima(k))M.livro(j,c)}","{if(temI(H,k))M.livro(j,c)}")
# --- progresso guardado: quem já passou pelos 5 reinos continua com eles, e os 7 novos ficam abertos para fazer
r("return Math.max(0,Math.min(FASES.length,o.vg?o.f+(o.f>=8+o.vg?Math.max(0,GF-8-o.vg):0):q<=0?o.f:q>=20?FASES.length:q>3?ultima((q>>2)-1)+1:GV))},","return migR(o.rn?o.f:o.vg?o.f+(o.f>=8+o.vg?Math.max(0,GF-8-o.vg):0):q<=0?o.f:q>=20?99:q>3?RVE[(q>>2)-1]+1:GV,o.rn)},\n // no mapa de 5 reinos os anciãos eram as fases 21, 23, 25, 27 e 30\n RVE=[21,23,25,27,30],RVN=['r0','r1','r2','r3','r4'],migR=(f,rn)=>{f=Math.max(0,f);if(!rn&&f>25){const n=RVE.filter(x=>x<f).length;f=n?ultima(REINO.findIndex(r=>r.id===RVN[n-1]))+1:f}return Math.min(FASES.length,f)},\n peR=o=>{if(!o)return[];const p=Array.isArray(o.pe)?o.pe.filter(x=>typeof x==='string'):[];return o.rn||convF(o)<=ultima(4)?p:[...new Set([...p,...REINO.filter((r,k)=>convF(o)>ultima(k)&&!RVN.includes(r.id)).map(r=>r.id)])]},")
r("pe=o.vg?Array.isArray(o.pe)?o.pe:[]:f>GF?C:[]","pe=[...new Set([...peR(o),...(o.vg||f<=GF?[]:CI)])]");r("C=FASES.filter(x=>x.t==='cidade').map(x=>x.id)","CI=FASES.filter(x=>x.t==='cidade').map(x=>x.id),C=[...CI,...REINO.map(x=>x.id)]")
r("vg:GF-8,","vg:GF-8,rn:12,",0)
r("const dadosH=()=>({f:H.f,vg:GF-8,rn:12,","const dadosH=()=>({f:H.f,vg:GF-8,rn:12,")
r("{nome:H.nome,f:H.f,vg:GF-8,rn:12,","{nome:H.nome,f:H.f,vg:GF-8,rn:12,...(H.pe?.length?{pe:H.pe}:{}),",2)
r("f:convF(x),maga:x.r===1","f:convF(x),pe:peR(x),maga:x.r===1")
r("if(!(s.vg>=GF-8)){s.f=convF(s);s.vg=GF-8}","if(!(s.vg>=GF-8)||!s.rn){const pe=peR(s);s.f=convF(s);s.pe=pe;s.vg=GF-8;s.rn=12}")
r("c==='rank'?{nome:s.nome,f:s.f,","c==='rank'?{nome:s.nome,...(s.pe?.length?{pe:s.pe}:{}),f:s.f,")
# --- força por fase
r("pJ(FASES[E.fs])>>2","M.rkF(pJ(FASES[E.fs]))",2);r("M.faixaR(pJ(f)>>2)","M.faixaR(M.rkF(pJ(f)))");r("M.sorteR(pJ(f)>>2)","M.sorteR(M.rkF(pJ(f)))");r("kr=Math.min(4,p>>2)","kr=M.rkF(p)");r("M.NVF[Math.min(19,p+1)]","M.NVF[Math.min(M.PF,p+1)]")
r("p>16?.22:p>4?.28:.35","p>27?.22:p>4?.28:.35");r("p<14?1050:1400","p<18?1050:1400")
r("M.rivalV(f.cl,pJ(f))","M.rivalV(f.cl,pJ(f),qV(f))");r("const pJ=f=>","const qV=f=>Math.min(6,(H.vl||[]).filter(x=>x!==f.id).length),pJ=f=>")
r("nv=`Level ${M.nivR(p)}. `","nv=`Level ${f.t==='vila'?M.NVV[qV(f)]:M.nivR(p)}. `")
r("f=FASES[ultima([0,2,3,1][B.el])]","f=FASES[ultima([0,4,7,1][B.el])]");r("k=[0,2,3,1][x.gd[0].el]","k=[0,4,7,1][x.gd[0].el]");r("k=[0,2,3,1][B.el]","k=[0,4,7,1][B.el]")
# --- onde cai cada coisa
r("ondeC=k=>REINO[M.REGC.indexOf(k)].nome","reiK=k=>REINO.filter(r=>r.k===k),ouL=l=>l.join(', ').replace(/, ([^,]*)$/,' ou $1'),ondeC=k=>ouL(reiK(M.REGC.indexOf(k)).map(r=>r.nome))")
r("que vêm ${REINO[M.REGC.indexOf(ke)].do}.","que vêm ${ouL(reiK(M.REGC.indexOf(ke)).map(r=>r.do))}.")
r("R=REINO[p.k],o=ondeQ(k)","R={do:ouL(reiK(p.k).map(r=>r.do))},o=ondeQ(k)")
r("[0,1,2,3,4].map(k=>`<b>${REINO[k].nome}:</b> ${M.EQS.filter(s=>M.EQK[s]===k)","REINO.map(R=>`<b>${R.nome}:</b> ${M.EQS.filter(s=>M.EQK[s]===R.k)")
r("REINO[umD([...Array(kr+1).keys()])].do","REINO[umD([...Array(Math.max(1,Math.min(12,insigDe(s)))).keys()])].do")
r("{t:'Os cinco reinos',i:'b1',","{t:'Os doze reinos',i:'q_reino',");r("im('fundo'+(k>2?k+1:k),'gr')","im('fundo'+R.pal,'gr')");r("<p>${R.fem?'Mestra':'Mestre'}: <b>${R.mestre}</b>.${M.CAMR[pJ(FASES[ultima(k)])]?` Vencer ${R.fem?'ela':'ele'} ensina a classe ${CAM[M.CAMR[pJ(FASES[ultima(k)])]][0]}.`:''}</p>","<p>${CAM[R.cl][0]} ${R.fem?'Anciã':'Ancião'}: <b>${R.mestre}</b>.${reiA(R.cl)>=0?` Vencer ${R.fem?'ela':'ele'} ensina a classe ${CAM[R.cl][0]}.`:''}</p>")
r("FASES.filter(f=>f.k===k&&ehReino(f)&&f.t==='caca')","FASES.filter(f=>f.r===k&&f.t==='caca')");r("${CRN[M.REGC[k]][0].toLowerCase()}.</p>`])","${CRN[M.REGC[R.k]][0].toLowerCase()}.</p>`])")
# --- as costas de quem luta ao seu lado contra o dragão são de quem está ali de verdade
r("const n='mago'+figL(l)+'_c';return FIG[n]?n:","const n='mago'+(E?.fig||figL(l))+'_c';return FIG[n]?n:")
# --- a história: doze anciãos
r("Só os cinco anciãos dos reinos","Só os doze anciãos dos reinos");r("da força dos cinco anciãos","da força dos doze anciãos")
FA={'rdru':'A água lembra de tudo. Ela me mostrou dois recém-nascidos na noite do selo, e depois ficou turva.','rgua':'No salão onde o selo foi feito existem dois berços de pedra. Os guardiões vigiam aquela porta há gerações, e nenhum soube me dizer para que eles serviam.','rfei':'O fogo dele não quer queimar o mundo. Ele quer manter apagada uma coisa que está tentando acender de novo.',
'rarc':'O vento daqui já foi muito mais forte. Desde o selo, falta alguma coisa no céu, e nenhum mago sabe dizer o que é.','rpir':'Os meteoros só começaram a cair depois que o selo foi feito. Os mais velhos dizem que o céu ficou com um buraco naquele dia.','rtem':'Lutei contra o capuz por três noites. Quando ele caiu, por um instante a voz mudou, e um homem pediu socorro. Depois o outro voltou.','rcle':'O livro mais antigo do santuário fala de dois meninos com uma febre que nenhum remédio tirava. Quem cuidou deles anotou que não era febre: tinha alguém dormindo ali dentro.'}
r(" r4:'Você chegou tarde."," "+',\n '.join(f"{k}:'{v}'" for k,v in FA.items())+",\n r4:'Você chegou tarde.")
# mural: 5 colunas, 4 linhas e o selo no centro
i=t.index(" pecaM=n=>{");j=t.index("\n",i)
t=t[:i]+""" pecaM=n=>{if(n>19){const q=HUMV.length-20,p=k=>{const a=(k/q*360-90)*Math.PI/180;return`${(200+46*Math.cos(a)).toFixed(1)} ${(150+46*Math.sin(a)).toFixed(1)}`},k=n-20;return`M200 150L${p(k)}A46 46 0 0 1 ${p(k+1)}z`}const c=n%5,l=n/5|0,X=.8,Y=.75,x=c*80,y=l*75,s=(a,b)=>(a*7+b*5)%2?1:-1,H1=(d,k)=>k?`h${38*d*X}c${-6*d*X} ${-20*k*Y} ${30*d*X} ${-20*k*Y} ${24*d*X} 0h${38*d*X}`:`h${80*d}`,V1=(d,k)=>k?`v${38*d*Y}c${20*k*X} ${-6*d*Y} ${20*k*X} ${30*d*Y} 0 ${24*d*Y}v${38*d*Y}`:`v${75*d}`;return`M${x} ${y}${H1(1,l?s(c,l):0)}${V1(1,c<4?s(c+9,l):0)}${H1(-1,l<3?s(c,l+1):0)}${V1(-1,c?s(c+8,l):0)}z`},"""+t[j:]
r("n>11?'#122a31'","n>19?'#122a31'")
# --- sons num arquivo só: menos idas à internet
S=json.load(open('som.json'))
r("const pega=n=>fetch(`som/${n}.mp3`).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()})","const SOMI="+json.dumps(S,separators=(',',':'))+",sonsT=fetch('som/sons.mp3').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}),pega=n=>(SOMI[n]?sonsT.then(b=>b.slice(SOMI[n][0],SOMI[n][0]+SOMI[n][1])):fetch(`som/${n}.mp3`).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}))")
# --- desenho da insígnia
r(".insig img{width:100%;max-width:112px;",".insg{display:inline-block;width:100%;aspect-ratio:1}.insig .insg{max-width:88px;margin:auto;display:block;");r(".insig .fe img{",".insig .fe .insg{");r(".insig{display:grid;grid-template-columns:repeat(6,minmax(0,1fr))",".insig{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))");r(".insig>div{grid-column:span 2}.insig>div:nth-child(4){grid-column:2/span 2}","");r(".insig b{display:block;font:700 19px/1 Teko,sans-serif}",".insig b{display:block;font:700 17px/1 Teko,sans-serif;margin-top:3px}")
open(F,'w').write(t)
# --- mapa com os 12 reinos, em duas imagens (uma só passaria do tamanho que o celular aceita)
t=open(F).read()
J=json.load(open('mapa13.json'));i=t.index("const MAPH=");j=t.index("\n",i);t=t[:i]+f"const MAPH={J['h']},NODO={json.dumps(J['nodo'])},FAIXA={json.dumps(J['faixa'])},TRILHA={json.dumps(J['trilha'])},TITR={json.dumps(J['tit'],ensure_ascii=False)};"+t[j:]
r(".terra>img{display:block;width:100%;aspect-ratio:100/1417.9}",f".terra>img{{display:block;width:100%;aspect-ratio:100/{J['m']}}}.terra>img+img:not(.viaj){{aspect-ratio:100/{round(J['h']-J['m'],1)}}}")
r('<img src="arte/mapat.webp" alt="">','<img src="arte/mapaw1.webp" alt=""><img src="arte/mapaw2.webp" alt="">')
open(F,'w').write(t)
t=open(F).read()
r("duelo-viagem'","duelo-viagem12'",2);r("const D=17000","const D=24000")
r("</style>",".insig small{display:block;line-height:1.2;margin-top:1px}.ficha .go[data-pas]{align-self:end;max-height:58px}\n</style>")
open(F,'w').write(t)
