# patentes: Iniciante a Ancião, e a trava de raridade por patente
R='/home/user/duelo/regras.js';I='/home/user/duelo/index.html'
t=open(R).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(a[:90],t.count(a));t=t.replace(a,b)
r(" temF(j,k){const p=this.pagaF(j,k);return!!p&&"," // patente: diz até que raridade o mago usa. O que passa disso fica em j.cx, guardado, até a patente chegar. Sem j.pt (rivais, simulados) não há trava\n PTR:[0,0,1,1,2,3],cabe(j,g){return j.pt==null||this.classeR(g)<=this.PTR[j.pt]},patR(g){return this.PTR.findIndex(x=>x>=this.classeR(g))},proxG(j,k){return((this.EQP[k]?j.eq:j.mel[k]!=null&&!this.FCG[k]?j.mel:j.caj)[k]||0)+1},\n limpaX(o){return(Array.isArray(o)?o:[]).filter(x=>Array.isArray(x)&&this.itemV(x[0],x[1])&&x[1]).slice(0,80).map(x=>[x[0],x[1]])},\n sobeP(j,p){j.pt=p;const c=j.cx||[];j.cx=[];for(const[k,g]of c)this.poeQ(j,k,1,g)},\n temF(j,k){const p=this.pagaF(j,k);return!!p&&this.cabe(j,this.proxG(j,k))&&")
r("rg:2,pb:o.pb||o.cam?1:0,","rg:2,cx:this.limpaX(o.cx),...(o.pt>=0&&o.pt<6?{pt:Math.floor(o.pt)}:{}),...(o.ptv>=0?{ptv:Math.floor(o.ptv)}:{}),pb:o.pb||o.cam?1:0,")
r("poeQ(j,k,q,g){if(g){","poeQ(j,k,q,g){if(g&&q>0&&!this.cabe(j,g)){(j.cx||(j.cx=[])).push([k,g]);return}if(g){")
r("recebeQ(j,k,g){const h=j.eq[k]||0;this.poeQ(j,k,1,g);","recebeQ(j,k,g){const h=j.eq[k]||0;this.poeQ(j,k,1,g);if(!this.cabe(j,g))return{eq:k,eqg:g,cx:1};")
r("usaQ(j,k){if(!j.eq[k])return false;","usaQ(j,k){if(!j.eq[k]||!this.cabe(j,j.eq[k]))return false;")
r("usaJ(j,k){if(!j.caj[k])return false;","usaJ(j,k){if(!j.caj[k]||!this.cabe(j,j.caj[k]))return false;")
r("const j=X.jo;this.poeQ(j,k,1,this.grauD(n));delete","const j=X.jo;this.poeQ(j,k,1,this.grauD(n));if(!this.cabe(j,this.grauD(n)))return;delete")
r("anuncia(j,i,k,q,p,g){if(j.loja.length>=this.LOJAMAX||!this.itemV(k,g)||q<1||g&&q!==1||this.qtdV(j,k,g)<q)return false;this.poeQ(j,k,-q,g);","anuncia(j,i,k,q,p,g,z){if(j.loja.length>=this.LOJAMAX||!this.itemV(k,g)||q<1||g&&q!==1)return false;if(z){const n=(j.cx||[]).findIndex(x=>x[0]===k&&x[1]===g);if(n<0)return false;j.cx.splice(n,1)}else{if(this.qtdV(j,k,g)<q)return false;this.poeQ(j,k,-q,g)}")
open(R,'w').write(t)
t=open(I).read()
r("ROUPA=['Aprendiz','Formado','Mago','Arquimago'],nomeR=n=>raca==='maga'?['Aprendiz','Formada','Maga','Arquimaga'][n]:ROUPA[n],","""PATN=[['Iniciante','Iniciante'],['Especialista','Especialista'],['Mago','Maga'],['Mestre','Mestra'],['Arquimago','Arquimaga'],['Ancião','Anciã']],PATL=[1,6,9,13,19,30],PATF=['Começo do jogo','Liberte 4 vilas','Liberte as 7 vilas','Passe pelas 4 cidades e ganhe a 1ª insígnia','Ganhe 6 insígnias','Ganhe as 12 insígnias'],nomeP=n=>PATN[n][raca==='maga'?1:0],
 // patente: o que a história já deu, com o level mínimo. Quem subiu não desce
 calcP=j=>{const q=insigDe(H),ok=[1,H.f>=GV+4,H.f>=GF,q>=1,q>=6,q>=12];let p=0;while(p<5&&ok[p+1]&&j.nj>=PATL[p+1])p++;return Math.max(p,j.pt||0)},
 pedeP=g=>nomeP(M.patR(g)),meuP=()=>pegaJ().pt||0,subiuP=()=>{const j=pegaJ();if(j.pt>j.ptv){j.ptv=j.pt;salvaJ();return true}return false},
 patJ=()=>{const j=pegaJ();folhaT('Patentes',PATN.map((x,n)=>`<li class="uq ptt${n===j.pt?' on':n<j.pt?'':' fe'}"><span><b>${nomeP(n)}</b><small>${PATF[n]}${n?`, level ${PATL[n]}`:''}</small></span><em>itens até <i class="rr r${M.PTR[n]}">${M.CLN[M.PTR[n]]}</i></em></li>`).join('')+'<li class="sth sm">O que passar da sua patente fica guardado no depósito até você subir, e também dá para vender.</li>')},""")
r("""<p>Novo título: <b>${nomeR(NROUPA())}</b></p></div>`""","""<p>${q?'Sua patente':'Nova patente'}: <b>${nomeP(meuP())}</b>${!q&&M.PTR[meuP()]>M.PTR[meuP()-1]?`<br>Agora você pode usar itens <i class="rr r${M.PTR[meuP()]}">${M.CLN[M.PTR[meuP()]]}</i>`:''}</p></div>`""")
r(" novaR=()=>"," novaR=q=>")
r("${novo&&(med&&!f.r||i===FASES.findIndex(x=>x.t==='cidade'))?novaR():''}","${!g?'':subiuP()?novaR():''}" if False else "${subiuP()?novaR():''}")
r("${ok&&novo?novaR()+","${ok&&novo?novaR(1)+")
r("esc3(H.nome||nomeR(NROUPA()))","esc3(H.nome||nomeP(j.pt||0))")
r("<span><u>Level ${j.nj}</u></span>`}","<span><u>${nomeP(j.pt||0)}, level ${j.nj}</u></span>`}")
r("<p class=\"tot\"><b>${nomeR(NROUPA())}</b><br>","<button class=\"leve patb\" data-at=\"patentes:1\">Patente: <b>${nomeP(meuP())}</b></button><p class=\"tot\">")
r("if(b.dataset.at){","if(b.dataset.at==='patentes:1'){toca('toque');patJ();return}if(b.dataset.at){")
r("falF=(j,k)=>{const p=M.pagaF(j,k);return ","falF=(j,k)=>{const p=M.pagaF(j,k),n=M.proxG(j,k);return !M.cabe(j,n)?`Precisa ser ${pedeP(n)}`:")
r("<small>${z.eqm?'melhor que a sua'","<small>${z.cx?`guardado até você ser ${pedeP(z.eqg)}`:z.eqm?'melhor que a sua'")
r("msg(`<b>${z.eqn?'Peça nova'","msg(z.cx?`<b>Peça nova, guardada</b>Ela espera no depósito até você ser ${pedeP(z.eqg)}.`:`<b>${z.eqn?'Peça nova'")
r("return}M.ganhaCaj(m,k,n);n=m.nl;","return}if(m.jo&&!M.cabe(m.jo,M.grauD(n))){const g=M.grauD(n);M.ganhaCaj(m,k,n);$('cols').innerHTML='';pinta();vidas();toca('ganhou');msg(`<b>${ARMA[k][0]} ${GR(g)} guardado</b>Ele espera no depósito até você ser ${pedeP(g)}.`);go('Ir ao mercado',true);await escolhe(false);return}M.ganhaCaj(m,k,n);n=m.nl;")
r(" for(const k of M.BAGK)p('l:'+k,"," (j.cx||[]).forEach(([k,g],i)=>{const q=M.EQP[k];p('z:'+i,q?'eq':'caj',1,q?EQN[k][0]:ARMA[k][0],q?'q_'+k:'caj'+k,q?EQN[k][1]:ARMA[k][2],`${cap(q?fazQ(k,g):fazC(k,g))}. Só dá para usar quando você for ${pedeP(g)}.`,g)});\n for(const k of M.BAGK)p('l:'+k,")
r("if(s.g==='ped')b=bt('ivend','Vender',1,k==='doma')","if(s.k[0]==='z')b=bt('ivend','Vender');else if(s.g==='ped')b=bt('ivend','Vender',1,k==='doma')")
r("abaL='venda';vendK=k;vendA=1;vendQ=1;vendP=M.vale1(k);","abaL='venda';vendK=selI?.[0]==='z'?zVk(H.j,+k):k;vendA=1;vendQ=1;vendP=M.vale1(...partV(vendK));")
r("vk=p==='q'||p==='c'?","vk=p==='z'?zVk(j,+k):p==='q'||p==='c'?")
r("listaV=j=>","zVk=(j,i)=>j.cx[i].join('@')+'@z',ehZ=v=>v.endsWith('@z'),listaV=j=>")
r("const us=x.vk.includes('@')&&","const us=x.vk.includes('@')&&!ehZ(x.vk)&&")
r("u=s&&M.emUso(j,s.vk.split('@')[0])","u=s&&!ehZ(s.vk)&&M.emUso(j,s.vk.split('@')[0])")
r("<div class=\"dj\">${s.vk.includes('@')?(j.gu","<div class=\"dj\">${ehZ(s.vk)?'':s.vk.includes('@')?(j.gu")
r("if(g&&M.emUso(H.j,k))M.guardaU(H.j,k);","if(g&&!ehZ(vendK)&&M.emUso(H.j,k))M.guardaU(H.j,k);")
r("k,vendQ,vendP,g)){","k,vendQ,vendP,g,ehZ(vendK))){")
r("r=`Você comprou ${x.q>1?x.q+' × ':''}${SOL(x.k,x.g)}.`","r=`Você comprou ${x.q>1?x.q+' × ':''}${SOL(x.k,x.g)}.${x.g&&!M.cabe(H.j,x.g)?` Fica no depósito até você ser ${pedeP(x.g)}.`:''}`")
r("j.gu[s.vk.split('@')[0]]&&s.vk.includes('@')?' Está no depósito.'","!ehZ(s.vk)&&j.gu[s.vk.split('@')[0]]&&s.vk.includes('@')?' Está no depósito.'")
r(".roupas{grid-area:o}",".roupas{grid-area:o}.patb{grid-area:auto}") if t.count(".roupas{grid-area:o}")==1 else None
i=t.index('</style>');t=t[:i]+"#folq .ptt{display:flex;flex-direction:row;align-items:center;justify-content:space-between;gap:10px}.ptt>span{flex:1;min-width:0}.ptt em{font-style:normal;flex:none;font-size:14px;white-space:nowrap}.ptt.on{box-shadow:inset 0 0 0 2px #ffd663}.ptt.fe{opacity:.62}.patb b{color:#ffd663}.ci[data-iv^=\"z:\"]::before,.ci[data-vk$=\"@z\"]::before{content:'';position:absolute;inset:0;background:#06181e80;border-radius:inherit}"+t[i:]
i=t.index("if(!j.lcm){j.lcm=1;");t=t[:i]+"{const p=calcP(j);if(j.pt!==p)M.sobeP(j,p);if(j.ptv==null)j.ptv=p}"+t[i:]
r("const pc=L.filter(x=>","const pc=L.filter(x=>x.k[0]!=='z'&&")
r('VERP=57','VERP=58')
open(I,'w').write(t);print('patentes certo')
