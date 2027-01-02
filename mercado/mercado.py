# loja de cosméticos, chapéu na figura, cor da pele e apresentação da luta
import json,re,base64
D='/home/user/duelo/';I=D+'index.html';C=D+'cena.js';t=open(I).read();c=open(C).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
def s(a,b,n=1):
    global c
    assert c.count(a)==n,(c.count(a),a[:90]);c=c.replace(a,b)
MD=json.load(open('mercado_dados.json'));KF=MD['K']
# ---- telas
i=t.index('const cubo=v=>');f=t.index('\n',i);assert t[i:f].endswith('</div>`;');t=t[:i]+'/*CUBO*/'+t[f:]
r("icoV=","icoV=k=>M.COS[k]?cosI(k,'icv'):icoV0(k),icoV0=")
r("SOL=(n,g)=>","SOL=(n,g)=>M.COS[n]?COSN[n]:")
r('/*CUBO*/','const COA='+json.dumps({k:MD[k] for k in('w','h','c','p','b')},separators=(',',':'))+';\n'+open('mercado_ui.js').read())
# abas do mercado
r("[['compra','Comprar'],['venda','Vender']].map(([k,n])=>`<button role=\"tab\" aria-selected=\"${k===abaL}\" data-lj","[['novo','Loja'],['compra','Jogadores'],['venda','Vender']].map(([k,n])=>`<button role=\"tab\" aria-selected=\"${k===abaL}\" data-lj")
r('<p class="mo2"><b>${j.moedas}</b> ${j.moedas===1?\'moeda\':\'moedas\'}</p><div class="abas dois" role="tablist">','<p class="mo2"><b>${j.moedas}</b> ${j.moedas===1?\'moeda\':\'moedas\'}</p><div class="abas" role="tablist">')
r("let VIZ=null,abaL='compra'","let VIZ=null,abaL='novo'")
r(" if(abaL==='venda'){const L=listaV(j),"," if(abaL==='novo'){const[v,q]=vitJ(j),y=app.querySelector('.lojaj .rolo')?.scrollTop||0,m=app.querySelector('.vtk');mol(v,q);if(m)app.querySelector('.rolo').scrollTop=y;provaK();return}\n if(abaL==='venda'){const L=listaV(j),")
# vender os que sobram
r("const GRV=[","const GRV=[['cos','Dados, bags e chapéus'],")
r("listaV=j=>listaI(j).map(","listaV=j=>COSL.filter(k=>M.qtdV(j,k)>0).map(k=>({k:'k:'+k,vk:k,gv:'cos',g:'cos',nm:COSN[k],t:RARN[cosR(k)]+'. Só aparência.'+(M.COS[k].t==='b'?` Dá ${M.BAGC[cosR(k)]} lugares.`:''),c:RARC[cosR(k)],nv:M.qtdV(j,k),n:M.qtdV(j,k)})).concat(listaI(j).map(")
r(".map(x=>({...x,nv:x.vk.includes('@')?1:M.qtdV(j,x.vk)})).filter(x=>x.nv>0),",".map(x=>({...x,nv:x.vk.includes('@')?1:M.qtdV(j,x.vk)})).filter(x=>x.nv>0)),")
r("icoI=x=>x.ic?","icoI=x=>x.g==='cos'?cosI(x.vk):x.ic?")
r("vendP+s*(vendP>=40?5:1)","vendP+s*(vendP>=400?50:vendP>=40?5:1)")
# bag: quantos lugares
r("${cs.length} de ${M.BAGM}</small>","${cs.length} de ${M.bagM(j)}</small>");r(".repeat(M.BAGM-cs.length)",".repeat(Math.max(0,M.bagM(j)-cs.length))")
r("M.totB(j)<M.BAGM","M.totB(j)<M.bagM(j)",2);r("M.totB(j)>=M.BAGM","M.totB(j)>=M.bagM(j)",2)
r("e até ${M.BAGM} itens, como poções e escudos.</p>","e alguns itens, como poções e escudos. Bags melhores têm mais lugares, e você compra no mercado.</p>")
# na luta: a bag de cada um
r("b.innerHTML=BAG+(n?","b.innerHTML=bagI(q==='eu'?cuJ().b:E.cuE?.b)+(n?")
r("<h2>${BAG}${eu?'Sua bag':'Bag dele'}</h2>","<h2>${bagI(eu?cuJ().b:E.cuE?.b)}${eu?'Sua bag':'Bag dele'}</h2>")
r("bar:M.baralho(),dados:[],meu:[],dele:[],hist:[],bon:0,mon:null,...o};","bar:M.baralho(),dados:[],meu:[],dele:[],hist:[],bon:0,mon:null,...o};E.cuE=PV?PV.cu||{}:cuRiv(riv().nome,o.fs!=null?pF(o.fs)/M.PF:.5);if(PV)OPU=null;")
r("await ate(()=>E.img||semPlaca(),25000);return g===GER}","await ate(()=>E.img||semPlaca(),25000);if(g===GER)entraD();return g===GER}")
# perfil
r('<button class="leve" data-at="abre:1">Ateliê</button>','<button class="leve" data-at="abre:1">Ateliê</button><button class="leve" data-a="colecao">Dados, bags e chapéus</button>')
# ---- aparência: pele e chapéu
r("botas:'#6b3a1e',des:'liso'","botas:'#6b3a1e',pele:'orig',des:'liso'")
r("(k==='dcor'&&v==='tom'))","(k==='dcor'&&v==='tom')||(k==='pele'&&v==='orig'))")
r("CORN=['#ffd663'","CORP=['orig','#f6d3bd','#e9b690','#d19a6c','#b57a4c','#8f5a36','#6b3f27','#472819'],CORN=['#ffd663'")
r("doEu=()=>!!H.vis&&!!window.Ate","cabE=()=>H.j?.cu?.h||null,visE=()=>({...(H.vis||{}),h:cabE(),m:raca==='maga'}),doEu=()=>(!!H.vis||!!cabE())&&!!window.Ate")
r("chaveEu=n=>n+JSON.stringify(/_f$/.test(n)?{...H.vis,tr:0,b:0,e:0}:{...H.vis,tr:0,e:0})","chaveEu=n=>n+JSON.stringify(/_f$/.test(n)?{...visE(),tr:0,b:0,e:0}:{...visE(),tr:0,e:0})")
r("Ate.figura(n,H.vis,1.5)","Ate.figura(n,visE(),1)")
r(" VEREU=1;"," VEREU=2;")
r("window.euTex=n=>","window.euTex=n=>/^op_fm?\\.webp$/.test(n)?opU():")
r("return['capa',...(t==='apr'?[]:['cabelo']),","return['capa',...(t==='apr'?[]:['cabelo']),'pele',")
r("['cabelo','Cabelo'],['chapeu'","['cabelo','Cabelo'],['pele','Pele'],['chapeu'")
r("AT.parte==='cabelo'?CORC:CORT","AT.parte==='cabelo'?CORC:AT.parte==='pele'?CORP:CORT")
r("style=\"--k:${c==='tom'?","style=\"--k:${c==='orig'?'linear-gradient(135deg,#f3cfae 50%,#d59a78 50%)':c==='tom'?")
r("V={...v,b:c&&!A.nova?v.b:null}","V={...v,h:cabE(),m:raca==='maga',b:c&&!A.nova?v.b:null}")
r("p=Ate.figura(n,V,c?1.15:1.5)","p=Ate.figura(n,V,1)")
r("{...v,b:null,des:'liso',cost:'lisa'},.5)","{...v,h:cabE(),m:raca==='maga',b:null,des:'liso',cost:'lisa'},.3)")
r("{capa:v.capa,des:x,dcor:v.dcor,cost:'lisa'},.62),h=f.height;return atRec(f,f.width*.10|0,h*.50|0,f.width*.56|0,h*.385|0)","{capa:v.capa,des:x,dcor:v.dcor,cost:'lisa'},.55),K=%s,h=f.height/K,w=f.width/K;return atRec(f,(f.width-w)/2+w*.10|0,f.height-h*.50|0,w*.56|0,h*.385|0)"%KF)
# quem joga contra você em outro celular aparece com a roupa dele
r("gl:temPlaca()?1:0,s:S.s,","gl:temPlaca()?1:0,pt:meuP(),cu:cuJ(),vi:H.vis?{...H.vis,b:0,e:0}:0,tr:meuTr(),s:S.s,")
r("gl:o.gl===1&&temPlaca()};","gl:o.gl===1&&temPlaca(),pt:[0,1,2,3,4,5].includes(o.pt)?o.pt:0,cu:cuLimpo(o.cu),vi:visOk(o.vi)||null,tr:[0,1,2,3].includes(o.tr)?o.tr:0};")
r("const nm=q==='eu'?traje()+'_c':","const nm=q==='ele'&&PV&&OPF()?'op_f':q==='eu'?traje()+'_c':")
r("async function comecaP(){","""// só entra o que existe no jogo
const cuLimpo=o=>M.limpaCu(o,Object.fromEntries(COSL.map(k=>[k,1])));
let OPU=null;const opU=()=>OPU||(OPU=Ate.figura(traje(PV.tr,PV.maga?'maga':'mago')+'_f',{...(PV.vi||{}),b:null,h:PV.cu?.h||null,m:!!PV.maga},1).then(c=>new Promise(r=>c.toBlob(b=>r(URL.createObjectURL(b)),'image/webp',.92)))),
 OPF=()=>{const n=traje(PV.tr,PV.maga?'maga':'mago'),m=MAOF[n];if(!window.Ate||!m)return 0;FIG.op_f={lar:FIG[n+'_f'].lar,mao:[m[0],1-m[1]]};return 1};
async function comecaP(){window.Cena?.esquece?.('op_f.webp');window.Cena?.esquece?.('op_fm.webp');OPU=null;""")
r("if(PV)OPU=null;","")
# simulados também vendem cosméticos de vez em quando
r("function vendeS(id,s,t){const j=s.j,","function vendeS(id,s,t){if(s.j.loja.length<4&&!s.j.loja.some(x=>M.COS[x.k])&&Math.random()<.35){const r=Math.random(),q=r<.1?2:r<.4?1:0,k=umD(COSL.filter(k=>M.COS[k].r===q));M.poeQ(s.j,k,1);if(M.anuncia(s.j,`${id}-${t.toString(36)}c`,k,1,Math.round(M.precoK(k)*(.6+Math.random()*.35))))s.u=[`pôs à venda ${SOL(k)}`,t];return}const j=s.j,")
css=f':root{{--KF:{KF}}}\n'+open('mercado.css').read()
# redondos com o rosto: a folga do chapéu muda o enquadramento
css+=MD.get('css','')
i=t.index('</style>');t=t[:i]+css+t[i:]
# lugares e mãos medidos no corpo, e não na folga
for n,v in MD['fig'].items():
    a=re.search(r'"%s": \{[^}]*\}'%n,t);
    if a:t=t[:a.start()]+f'"{n}": '+json.dumps(v)+t[a.end():]
    else:t=t.replace('"apr_c": {',f'"{n}": {json.dumps(v)}, "apr_c": {{',1)
r('VERP=59','VERP=60')
# o Manto agora olha de frente, com a mão do mesmo lado dos outros
r("MAOF={mago:[.08,.3]","MAOF={mago:[.058,.41]");r("${tr==='mago'?' vi':''}","")
# o botão da bag em casa mostra a bag que a pessoa usa
r('data-a="bolsa" aria-label="Sua bag"><img src="arte/i_bag.webp" alt=""></button>','data-a="bolsa" aria-label="Sua bag">${bagI(cuJ().b)}</button>')
# sem placa gráfica: o jogador com a aparência dele, e a folga do chapéu na medida certa
r("im=(n,x,y,w,h,v)=>`<image href=\"arte/${n}.webp\" x=","im=(n,x,y,w,h,v)=>{const q=n+'.webp',p=window.euTex?.(q);if(/^(apr|mg1|mago|mg3|ma1|maga|ma3|op)_[fc]$/.test(n)){x-=w*(KFS-1)/2;y-=h*(KFS-1);w*=KFS;h*=KFS}if(p&&!SGU[n+p.ik]){const id=p.ik||(p.ik=++SGN);p.then(u=>{if(u){SGU[n+id]=u;if(a.isConnected)semGL(a,st)}})}const hr=p&&SGU[n+p.ik]||`arte/${n}.webp`;return`<image href=\"${hr}\" x=")
r("""`transform="translate(${2*x+w} 0) scale(-1 1)"`:''}/>`;""","""`transform="translate(${2*x+w} 0) scale(-1 1)"`:''}/>`};""")
r("function semGL(a,st){","const KFS=%s,SGU={};let SGN=0;function semGL(a,st){"%KF)
# com a cabeça à mostra o aprendiz também escolhe o cabelo; com chapéu comprado, a cor do chapéu da roupa não aparece
r("...(t==='apr'?[]:['cabelo'])","...(t==='apr'&&!cabE()?[]:['cabelo'])");r("...(/^(mago|mg3)$/.test(t)?['chapeu']:[])","...(/^(mago|mg3)$/.test(t)&&!cabE()?['chapeu']:[])")
# o dado comum vai dentro da página: abre lugar para o arquivo da loja
r('url(arte/i_dado2.webp)','url(data:image/webp;base64,'+base64.b64encode(open(D+'arte/i_dado2.webp','rb').read()).decode()+')')
# ---- cena: a pintura do jogador vai além do corpo
s("uniform vec3 Al2;","uniform vec3 Al2;",1)
s("uniform vec4 Oa[27];","uniform vec3 Kf;uniform vec4 Oa[27];")
s("if(u.x<-.15||u.x>1.15||u.y<-.05||u.y>1.2)return vec4(0);","float Kg=Jo==0?Kf.x:Jo==1?Kf.y:Kf.z;if(u.x<-.15||u.x>1.15||u.y<-.05||u.y>max(1.2,Kg))return vec4(0);")
s("int e=int(E.x);vec4 c=tl(X,t);","int e=int(E.x);vec4 c;if(Kg>1.){vec2 q=vec2(.5+(u.x-.5)/Kg,1.-u.y/Kg);c=q.x<.002||q.x>.998||q.y<.002||q.y>.9985?vec4(0.):tl(X,q);}else c=tl(X,t);")
s("gl.uniform1f(u('Vst'),est.eu.vest||0);","gl.uniform1f(u('Vst'),est.eu.vest||0);gl.uniform3f(u('Kf'),...['eu','ele','al'].map(q=>/^(apr|mg1|mago|mg3|ma1|maga|ma3|op)_[fc]$/.test(est[q]?.img)?%s:1));"%KF)
s("/^n\\d\\dm/.test(n)?masc(i):i","/^n\\d\\dm/.test(n)?masc(i):n==='op_fm.webp'?masc(semFolga(i)):i")
s("const masc=i=>","const semFolga=i=>{const c=document.createElement('canvas');c.width=i.width/%s;c.height=i.height/%s;c.getContext('2d').drawImage(i,(c.width-i.width)/2,c.height-i.height);return c},masc=i=>"%(KF,KF))
open(I,'w').write(t);open(C,'w').write(c)
