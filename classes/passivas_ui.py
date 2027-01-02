import json,re
I='/home/user/duelo/index.html';t=open(I).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(a[:110],t.count(a));t=t.replace(a,b)
r("VERP=58","VERP=59")
bac=json.load(open('bac.json'))
js=open('passivas_ui.js').read()+open('classe_tela.js').read().replace('/*BAC*/{}',json.dumps(bac,ensure_ascii=False))
r("async function revela(){",js+"async function revela(){")
# dados e começo da rodada
r("async function joga(){if(!calmo)await animaDados();","async function joga(){if(!calmo)await animaDados();await acendeP();")
r("async function rola(){E.solta=E.soltaEle=E.sac=E.sacEle=-1;{const g=","async function rola(){E.solta=E.soltaEle=E.sac=E.sacEle=-1;if(!E.final&&!E.tut){M.sobeCal(E.eu);M.sobeCal(E.ele);E.ele.cto=[]}{const g=")
r("M.bebeSo(E.ele,E.eu),mb=","M.bebeSo(E.ele,E.eu);if(!E.tut&&!E.final)for(const p of E.ele.cto||[])await tomouC('ele',p);const mb=")
# confrontos
r("if(!E.final&&!E.tut)await rolaEp('duelo');\n  for(let i=0;i<E.dados.length;i++){","if(!E.final&&!E.tut){await ecoP(soma);await rolaEp('duelo')}\n  for(let i=0;i<E.dados.length&&(E.final||E.eu.vida>0&&E.ele.vida>0);i++){")
r("if(cb)await solto('ele',cb);if(a<4&&M.seis","if(cb)await solto('ele',cb);const sq=E.final?[0,0]:[M.seqPa(E.eu,a,i),M.seqPa(E.ele,b,i)];if(sq[0])await seqP('eu',sq[0]);if(sq[1])await seqP('ele',sq[1]);if(a<4&&M.seis")
r("r=M.aplica(v,a,b,E.eu,E.ele,ca,cb,vb);E.mth={v:mv};","r=M.aplica(v,a,b,E.eu,E.ele,ca+sq[0],cb+sq[1],vb);segTro('eu',ev0[0]);segTro('ele',ev0[1]);E.mth={v:mv};")
r("r.g0=M.venceu(a,b);","r.g0=r.ceg?null:M.venceu(a,b);")
r("`${M.NOME[a]} ${a===b?'contra':'e'} ${M.NOME[b]}: sem vantagem`","r.ceg?'Cegado pela luz: o golpe não leva vantagem':`${M.NOME[a]} ${a===b?'contra':'e'} ${M.NOME[b]}: sem vantagem`")
r("eu=a<4&&b===(a+1)%4,ele=b<4&&a===(b+1)%4;app.querySelector('.conf')?.remove()","cg=!E.mon&&M.cegou(a,b,E.eu,E.ele),eu=!cg&&a<4&&b===(a+1)%4,ele=!cg&&b<4&&a===(b+1)%4;app.querySelector('.conf')?.remove()")
r("`<i>${eu?'vantagem contra':ele?'desvantagem contra':'contra'}</i>`","`<i>${eu?'vantagem contra':ele?'desvantagem contra':cg?'cegado, sem vantagem':'contra'}</i>`")
r("  for(const q of['eu','ele'])if(r.vive[q]&&V(q).vida<=0)await segunda(q);await trocaC();\n  const eA=","  await passaP(r,a,b);for(const q of['eu','ele'])if(r.vive[q]&&V(q).vida<=0)await segunda(q);await trocaC();\n  const eA=")
r("desce(o,md);vidas();await T(760)}","desce(o,md);vidas();await T(760);if(r['mrf_'+o]){piscaP(q);numero(Math.max(100,Math.min(x,app.clientWidth-100)),y+14,'uma marca fica','#c78bff',1);onda(x,y,'#c78bff',70);await T(560)}}")
r("desce(o,mt.d);vidas();await T(900)}","desce(o,mt.d);vidas();await T(900);if(r['bra_'+o]){piscaP(q);brasaP(o,26);numero(Math.max(100,Math.min(x,app.clientWidth-100)),y+14,'chão em brasa','#ffb347',1);await T(620)}}")
r("const seqP=async","const brasaP=(q,n)=>{if(calmo)return;const g=$(q)?.getBoundingClientRect(),p=app.getBoundingClientRect();if(!g)return;for(let i=0;i<n;i++)setTimeout(()=>poe({k:'f',x:g.left-p.left+g.width*R(.1,.9),y:g.bottom-p.top-R(0,12),vx:R(-.3,.3),vy:R(-1.3,-.3),g:-.02,w:R(5,11),n:R(20,44),c:um(['#ff7a2a','#ffb347','#ffd98f'])}),i*38)};\nconst seqP=async")
r("+(r.tem_ele?.d||0)+","+(r.tem_ele?.d||0)+(r.chq_ele||0)+");r("+(r.tem_eu?.d||0)+","+(r.tem_eu?.d||0)+(r.chq_eu||0)+")
r("async function trocaC(){const n=","async function trocaC(){await trocaAl();const n=")
# fim da rodada: casca do Druida e troca de almas por veneno ou fogo
r("foto();const f=fx={eu:M.fimRodada(E.eu),ele:M.fimRodada(E.ele)};","foto();const v0=[E.eu.epv,E.ele.epv],f=fx={eu:M.fimRodada(E.eu),ele:M.fimRodada(E.ele)};segTro('eu',v0[0]);segTro('ele',v0[1]);")
r("{const g=ganhaL('eu')+ganhaL('ele');","for(const q of['eu','ele'])if(f[q].csg){const[x,y]=ponto(q);piscaP(q);toca('escudo');onda(x,y,'#7ddf8a',110);if(f[q].cu)await T(300);numero(x,y-14,`casca +${f[q].csg}`,'#a8e6a0',1);await T(420)}{const g=ganhaL('eu')+ganhaL('ele');")
# brasão, vida do espectro, situação de cada um
r("let preM='';function vidas(){naLuta();","let preM='';function vidas(){naLuta();psvT();")
r("scaleX(${v/M.EPVD})","scaleX(${v/(X.epx||M.EPVD)})")
r("m.nfo?`<span style=\"color:${ELXN.fo[1]}\">+${M.XFO*m.nfo} por golpe</span>`:'',m.nca?`<span style=\"color:${ELXN.ca[1]}\">toma ${M.XCA*m.nca} a menos</span>`:''","m.nfo||m.cfo?`<span style=\"color:${ELXN.fo[1]}\">+${vFo(m)} por golpe</span>`:'',m.nca||m.cca?`<span style=\"color:${ELXN.ca[1]}\">toma ${vCa(m)} a menos</span>`:'',m.bra&&!E.mon?'<span style=\"color:#ffb347\">em brasa: cura pela metade</span>':'',m.ceg&&!E.mon?'<span style=\"color:#ffe9b0\">cego: sem vantagem</span>':''")
r("k==='fo'?`+${M.XFO*X.nfo} por golpe`:k==='ca'?`−${M.XCA*X.nca} por golpe`","k==='fo'?`+${vFo(X)} por golpe`:k==='ca'?`−${vCa(X)} por golpe`")
r("ELXD=k=>({fo:`+${M.XFO} em cada golpe seu na rodada`,ca:`tira ${M.XCA} de cada golpe","vFo=X=>M.forcaCl(X)-M.forcaCl({...X,nfo:0,cfo:0}),vCa=X=>M.defCl(X)-M.defCl({...X,nca:0,cca:0}),poV=k=>{const X=E?.eu;return X?.jo&&X.cam==='alquimista'&&app.querySelector('.arena')?k==='fo'?vFo({...X,nfo:1,cfo:0}):vCa({...X,nca:1,cca:0}):k==='fo'?M.XFO:M.XCA},ELXD=k=>({fo:`+${poV('fo')} em cada golpe seu na rodada`,ca:`tira ${poV('ca')} de cada golpe")
# caldeirão
r("M.alq(X)&&tiposP(X)>0),","M.alq(X)&&(tiposP(X)>0||!E.mon&&X.cal?.length>0)),")
r("</h2><div class=\"bebs\">${l.map(","</h2>${calH(X)}<div class=\"bebs\">${l.map(")
# números de verdade nos textos
r("estourar`"  if 0 else "Todas as marcas que estiverem nele estouram, e cada uma tira ${M.MRV}.","Todas as marcas que estiverem nele estouram, e cada uma tira ${M.tirM(E.eu,1)}.")
r("forca2=X=>X.cam?`${CAM[X.cam][0]}, ${CAM[X.cam][1](gr(X)).replace(/^[^:]*: /,'')}`:''","forca2=X=>X.cam?`${CAM[X.cam][0]}, ${comN(X,gr(X),()=>CAM[X.cam][1](gr(X))).replace(/^[^:]*: /,'')}`:''")
r("cap(CAM[c][1](l).replace(/^[^:]*: /,''))}. ","cap(comJ(j,c,l,()=>CAM[c][1](l)).replace(/^[^:]*: /,''))}. ")
r("${k?`${CAM[k][3](l)} ${afim(k)}`:'Cada uma","${k?`${comJ(j,k,l,()=>CAM[k][3](l))} ${afim(k)}`:'Cada uma")
# fora do PVP, os números crescem com a vida cheia
r("por rodada, em qualquer level. Cada vez","por rodada. Cada vez")
r("Cada marca tira ${M.MRV}, em qualquer level.","Cada marca tira ${M.MRV}.")
r("O meteoro tira ${M.MTB} em qualquer level, e chega","O meteoro tira ${M.MTB}, e chega")
r("A tempestade tira ${M.RAF} em qualquer level.","A tempestade tira ${M.RAF}.")
r("[`Como ela cresce`,`<p>${CRE[c]}</p>`]","[`Como ela cresce`,`<p>${CRE[c]}</p><p>Esses são os números do PVP. Na história, o poder também cresce com a sua vida cheia, e o número certo aparece na luta.</p>`],[`Passiva: ${PAS[c][0]}`,`<p>${PAS[c][1]}</p><p>Ela acende quando a rodada traz dois dados iguais, e fica até o fim da luta. Só vale nos duelos da história.</p>`]")
# tela das barras
r("classeJ();app.querySelector('.rolo').scrollTop=y;return}if(b.dataset.cjok){","classeJ();app.querySelector('.rolo').scrollTop=y;if(selC&&!pegaJ().cam)apreJ(selC);return}if(b.dataset.cjok){$('apre')?.remove();")
r("para conhecer esta classe.</p></div>`:`<div><b>Virar ${CAM[c][0]}</b>","para conhecer esta classe.</p></div><div class=\"dj\"><button class=\"go leve2\" data-apj=\"${c}\">Ver a classe</button></div>`:`<div><b>Virar ${CAM[c][0]}</b>")
r("${at?'':`<button class=\"go${M.podeTr(j,c,ab)?' leve2':''}\" data-a=\"estuda\">","<button class=\"go leve2\" data-apj=\"${c}\">Ver a classe</button>${at?'':`<button class=\"go${M.podeTr(j,c,ab)?' leve2':''}\" data-a=\"estuda\">")
r("o que você já fez fica guardado.</p></div>`;","o que você já fez fica guardado.</p></div><div class=\"dj\"><button class=\"go leve2\" data-apj=\"${j.cam}\">Ver a minha classe</button></div>`;")
css=open('passivas.css').read()
# nenhum nome de estilo novo pode já existir no jogo
for c in sorted(set(re.findall(r'\.(k[a-z]{2}|ap-z[a-z]{1,2}|ps[a-z]|cald|clarao|pari)\b',css))):
    assert not re.search(r'\.'+c+r'(?![\w-])[^(]*?\{',t[:t.index('</style>')]) ,('estilo repetido',c)
i=t.index('</style>');t=t[:i]+css+t[i:]
open(I,'w').write(t)
