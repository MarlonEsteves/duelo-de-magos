import re
A='antigas/cena_antes/'
# ---- regras
t=open(A+'regra_novas.py').read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
def corta(i0,fim,novo):
    global t;i=t.index(i0);j=t.index(fim,i);t=t[:i]+novo+t[j:]
r("XAV:.5,ANV:1,ANF:2,ANA:[11,13,15,17],CACA:2.2","XAV:.75,ANV:.8,CACA:1.2")
corta(" // ---- Xamã: tem menos vida"," classeSo(X,O",""" // ---- Xamã: tem menos vida, mas duas. Quando cai, volta no corpo de um animal (pel) e fica preso ao elemento dele (esp)
 // dom do animal. Lobo: perder no elemento não enfraquece o golpe dele, e ainda soma 10. Urso: perder no elemento não o fere mais. Águia: desvia do primeiro golpe da rodada. Anaconda: quem ganha dela no elemento fica preso, e o golpe seguinte dele sai mais fraco
 APERTO:.5,ACUADO:10,venceu(a,b){return a>3||b>3?null:b===(a+1)%4?'eu':a===(b+1)%4?'ele':null},bicho(X,e){return!!X.pel&&!X.fin&&X.esp===e},
 dom(r,A,B){for(const[k,q,X]of[['eu','ele',A],['ele','eu',B]]){if(!X.pel||X.fin)continue;const per=r.g===q;if(per&&X.esp===1){r[q]=r.cheio=Math.max(r[q],r.cheio+this.ACUADO);r['dom_'+k]='bateu com tudo'}if(per&&X.esp===3){r[k]=Math.max(0,r[k]-this.VEL);r['dom_'+k]='segurou '+this.VEL}if(X.esp===2&&X.pos===0&&r[k]>0){r[k]=0;r['desv_'+k]=1}if(X.esp===0&&X.aperta&&r[k]>0){r[k]=Math.ceil(r[k]*(1-this.APERTO));r['ape_'+k]=1}}return r},
 vidaAn(X){return Math.round(X.max/this.XAV*this.ANV)},
 podeCair(X){return X.cam==='xama'&&!X.pel&&!X.fin},
 viraAn(X){const m=this.vidaAn(X);X.esp=X.atk.indexOf(Math.max(...X.atk));X.pel=1;X.max=X.vida=m;X.veneno=X.queima=0},
 // animal do computador: o elemento mais forte dele, a não ser que perca para o do outro e haja um bom que vença
 escolheAn(X,O){const f=X.atk.indexOf(Math.max(...X.atk)),a=this.visto(O).atk,m=Math.max(...a),g=m>0?a.indexOf(m):-1,k=(g+3)%4;return g>=0&&f===(g+1)%4?(X.atk[k]>=X.atk[f]*.6?k:X.atk[g]>=X.atk[f]*.6?g:f):f},
 // o Caçador bate mais no corpo do animal
 noAnimal(d,X,O){return O.pel&&!O.fin&&X.arma==='cacador'&&d>0?Math.round(d*Math.min(this.CACA,this.fc(X))):d},
""")
corta("  if(this.podeCha(X))this.chama(X,this.escolheAn(X,O,n,rnd))"," extra(A){","},\n classeMo(X){},\n")
r(" af(X){return X.cam==='xama'?X.esp:this.AFEL[X.cam]},"," af(X){return X.cam==='xama'?X.pel?X.esp:undefined:this.AFEL[X.cam]},")
r("+this.forcaAn(X,m);if(e<4)",";if(e<4)")
r("r[(this.naFera(X,O)?'neca_':'nec_')+k]=n","r['nec_'+k]=n")
r("if(this.naFera(X,O)&&X.cam==='necromante'){r['an_'+k]=(r['an_'+k]||0)+d}else{const v=this.tira(O,d);if(v)r.vive[k]=true}","const v=this.tira(O,d);if(v)r.vive[k]=true")
corta("for(const[X,O,k]of[[A,B,'ele'],[B,A,'eu']]){let d=r['ax_'+k]","if(a<4)A.buf=0;if(b<4)","if(A.pel&&!p0)A.esp=this.escolheAn(A,B);if(B.pel&&!p1)B.esp=this.escolheAn(B,A);")
r("if(X.aw)X.aw--;","")
r("X.esp=e>=0?e:1;X.av=X.aw=X.pel=0;","X.pel=0;");r("X.cam=j.cam||null;X.esp=1;","X.cam=j.cam||null;X.pel=0;")
r("esp:1,av:0,am:0,aw:0,pel:0,alvo:0,","esp:1,pel:0,")
corta('r("const r=this.choque1(','r("aplica(',"""r("const r=this.choque1(v,a,b,A,B,ca,cb,vb);","const r=this.choque1(v,a,b,A,B,ca,cb,vb);r.eu=this.noAnimal(r.eu,B,A);r.ele=this.noAnimal(r.ele,A,B);")
""")
corta('r("{if(X.sacF&&e<4)','r("{X.usouVida=true','')
r("if(this.vivoAn(X)){X.pel=1;X.max=X.am;X.vida=X.av;X.av=0;X.veneno=0;X.queima=0;return false}","if(this.podeCair(X)){this.viraAn(X);return false}")
corta('r("{for(const X of[A,B]){X.fin=true;',"open(F,'w')","""# preso ao elemento do animal: vale no duelo, nos monstros e no dragão
r("calado(X,O,e){return e<4&&O.selo!=null&&O.selo===e}","calado(X,O,e){return e<4&&(X.pel&&!X.fin?e!==X.esp:O.selo!=null&&O.selo===e)},preso(X,l){return X.pel&&!X.fin?l.map(e=>e<4?X.esp:e):l}")
r(" pensa(vals,A,B,...r){A=this.iguala(A);"," pensa(vals,A,B,...r){if(A.pel&&!A.fin)return vals.map(()=>A.esp);A=this.iguala(A);")
r("X.pos=p0;return l}","X.pos=p0;return this.preso(X,l)}")
# o dom de cada animal
r("const r=this.choque1(v,a,b,A,B,ca,cb,vb);r.eu=this.noAnimal","const r=this.dom(this.choque1(v,a,b,A,B,ca,cb,vb),A,B);r.eu=this.noAnimal")
r("const r=this.choque(v,a,b,A,B,ca,cb,vb);for(const[X,O,k,e]of","const gan=this.venceu(a,b);for(const X of[A,B])if(!X.pos)X.aperta=0;const r=this.choque(v,a,b,A,B,ca,cb,vb);A.aperta=gan==='ele'&&this.bicho(A,0)?1:b<4?0:A.aperta;B.aperta=gan==='eu'&&this.bicho(B,0)?1:a<4?0:B.aperta;for(const[X,O,k,e]of")
r("e===(m+1)%4?{dano:Math.floor(d/2),leva:g*2}","e===(m+1)%4?{dano:this.bicho(X,1)?d+this.ACUADO:Math.floor(d/2),leva:this.bicho(X,3)?g:g*2}")
r("segura(X,r){r.volta=0;","segura(X,r){r.volta=0;if(this.bicho(X,2)&&X.pos===0&&r.leva){r.leva=0;r.desv=1}if(this.bicho(X,0)&&X.pos&&X.aperta&&r.leva){r.leva=Math.ceil(r.leva*(1-this.APERTO));r.ape=1}")
r("r.men=r.cheio-r.so}","r.men=Math.max(0,r.cheio-r.so)}")
r("golpeia(v,e,mo,X,f,c=0){const r=this.golpeia0(v,e,mo,X,f,c);","golpeia(v,e,mo,X,f,c=0){const r=this.golpeia0(v,e,mo,X,f,c);X.aperta=e<4&&e===(mo.el+1)%4&&this.bicho(X,0)?1:0;")
r("if(X.pesc<this.PESC||X.selo!==null)return false;const V","if(X.pesc<this.PESC||X.selo!==null||O.pel)return false;const V")
""")
r('"cacador:[1.6,1.8,2,2.2]"','"cacador:[1.6,1.8,2,2.2]"')
r('ALQC:1,D10','ALQC:1.25,D10')
# o monstro é fiel ao elemento dele: só ataca com o que é. Quem não derruba entrega o prêmio (dono)
r("muda:true,sq:[Math.random(),Math.random(),Math.random()],","dono:true,");r("MD0:2,","MD0:5,")
r("mo.vida>0&&mo.muda?{ouro","mo.vida>0&&mo.dono?{ouro")
open('regra_novas.py','w').write(t)
# ---- telas
t=open(A+'novas_ui.py').read()
corta("xama:['Xamã',","alquimista:['Alq","xama:['Xamã',l=>'duas vidas: quando cai, volta no corpo de um animal','#ffc861',l=>`Tem menos vida, mas duas. Quando cai, escolhe um animal da floresta e volta no corpo dele. O animal só ataca com o seu elemento, mas tem um dom. Lobo (Fogo) bate mais quando perde no elemento, urso (Terra) aguenta o golpe, águia (Ar) desvia do primeiro, anaconda (Água) aperta quem ganha dela. O cajado Caçador bate um pouco mais nele.`],")
r("mas é melhor no do animal: se perder nele","mas é melhor no do animal em que virar: se perder nele")
i=t.index("async function preparo(mo)");j=t.index("async function eleVirou(c){",i)
t=t[:i]+r"""async function preparo(){const X=E.eu;if(E.final||E.tut||X.cam!=='bruxo')return;const l=gr(X);let k=X.mal;if(k==null){const a=M.visto(E.ele).atk;k=a.indexOf(Math.max(...a))}E.fase='carta';jogada();pinta();vidas();
 $('passos').innerHTML=`<li aria-current="step" style="grid-column:1/-1">Maldição</li>`;
 const tela=()=>{$('cols').className='';$('cols').innerHTML=`<div class="magias mons">${[0,1,2,3].map(e=>`<button class="mag e${e}" data-p="${e}" aria-pressed="${k===e}">${icoA('i_e'+e)}<span>${M.NOME[e]}<small>${M.visto(E.ele).atk[e]>0?'ele já usou':'ele ainda não usou'}</small></span></button>`).join('')}</div>`;
  msg(`<b style="color:${COR[k]}">Amaldiçoar ${M.NOME[k]}</b>Se ele usar ${M.NOME[k]} nesta rodada, perde ${M.MALD[l]} de vida, uma vez só. Ele vai saber antes de escolher.`);go(`Amaldiçoar ${M.NOME[k]}`,true)};tela();
 for(;;){const v=await escolhe();if(v==='go')break;k=+v;toca('toque');tela()}
 X.mal=k;$('cols').innerHTML='';pinta();vidas();const[x,y]=ponto('ele');toca('bom');for(const z of[60,110,160])onda(x,y,COR[k],z);faisca(x,y,COR[k],36,9);numero(Math.max(90,Math.min(x,app.clientWidth-90)),y-20,`${M.NOME[k]} amaldiçoad${k===0||k===3?'a':'o'}`,COR[k],1);await T(700)}
// o Xamã caiu: escolhe o animal e volta no corpo dele
const DOMA=['Se ele ganhar no elemento, a anaconda aperta: o golpe seguinte dele sai pela metade.',`Se perder no elemento, o lobo não enfraquece: bate com tudo e mais ${M.ACUADO}.`,'Voa e desvia do primeiro golpe de cada rodada.',`Se perder no elemento, o couro do urso segura os ${M.VEL} de dano a mais.`];
async function escolheB(){const X=E.eu,c=$('cols'),ps=$('passos'),f0=E.fase,m0=[...c.childNodes],p0=[...ps.childNodes],k0=c.className,g=$('msg')?.innerHTML;let k=X.esp;const q=E.mon?-1:M.visto(E.ele).atk,mx=q<0?0:Math.max(...q),z=mx>0?q.indexOf(mx):-1;E.fase='carta';jogada();ps.innerHTML='<li aria-current="step" style="grid-column:1/-1">Escolha o seu animal</li>';
 const tela=()=>{c.className='';c.innerHTML=`<div class="magias caj cam esps">${[1,3,2,0].map(e=>`<button class="mag pint" style="color:${COR[e]};--a:url(arte/i_b${e}.webp)" data-p="${e}" aria-pressed="${k===e}"><span>${ESPS[e][0]}<small>${M.NOME[e]}: ${X.atk[e]} de ataque</small></span></button>`).join('')}</div>`;msg(`<b style="color:${COR[k]}">Voltar no corpo ${ESPS[k][2]}</b>${X.vida} de vida, só ataca com ${M.NOME[k]}. ${DOMA[k]}${z>=0?` Ele investe em ${M.NOME[z]}.`:''}`);go(`Virar ${ESPS[k][1].slice(2)}`,true)};tela();
 for(;;){const v=await escolhe();if(v==='go')break;k=+v;toca('toque');tela()}
 X.esp=k;E.fase=f0;ps.replaceChildren(...p0);c.className=k0;c.replaceChildren(...m0)}
async function trocaC(){const n=['eu','ele'].filter(q=>E[q].pel&&!E['pv'+q]);if(!n.length)return;for(const q of n){E['pv'+q]=1;const[x,y]=ponto(q);toca('b3');faisca(x,y,'#ffc861',40,9);msg(`<b style="color:#ffc861">${q==='eu'?'Você caiu':'O Xamã caiu'}</b>${q==='eu'?'Mas ainda não acabou: você tem um segundo corpo.':'Mas ele volta no corpo de um animal.'}`);await T(1300);if(q==='eu')await escolheB()}
 if(PV){if(E.mon&&!E.mon.dr){if(n[0]==='ele')E.ele.esp=de4(E.lo?.x?.esp)}else{const o=await troca('corpo',{p:E.eu.esp},false);if(n.includes('ele'))E.ele.esp=de4(o.p)}}
 for(const q of n){const X=E[q],e=X.esp,l=E.mon&&!E.mon.dr?E.meu:q==='eu'?E.meu:E.dele;if(Array.isArray(l))for(let i=Math.max(0,E.vez+1);i<l.length;i++)if(l[i]!=null&&l[i]<4)l[i]=e;pinta();vidas();colunas();botao();const[x,y]=ponto(q);toca('ganhou');toca('v'+e);for(const z of[70,120,170])onda(x,y,COR[e],z);faisca(x,y,COR[e],50,10);parte(e,x,y,12,60);msg(`<b style="color:${COR[e]}">${q==='eu'?'Você voltou':'Ele voltou'} no corpo ${ESPS[e][2]}</b>${X.vida} de vida. Agora só ataca com ${M.NOME[e]}. ${M.NOME[(e+3)%4]} vence ${M.NOME[e]}.`);numero(Math.max(100,Math.min(x,app.clientWidth-100)),y-20,ESPS[e][0],COR[e],1);await T(q==='eu'?1500:2200)}}
"""+t[j:]
corta('r("async function caca(){{const g="',"# o que fica à vista","")
corta(":m.cam==='xama'&&m.aw","m.cam==='cronomante'?`<span",":'',")
r("na=r['neca_'+o],nc=r['nec_'+o]||na,","nc=r['nec_'+o],");r("${na?'O animal perde':o==='eu'","${o==='eu'")
r("(r.nec_ele||0)+(r.ax_ele||0),y=","(r.nec_ele||0),y=");r("(r.nec_eu||0)+(r.ax_eu||0),\")","(r.nec_eu||0),\")")
r("'esp','av','am','aw','pel'","'esp','pel'");r("PARTE.slice(0,16)","PARTE.slice(0,13)");r("VERP=9","VERP=12")
i=t.index(".fera{position:absolute");j=t.index("@media (orientation:landscape) and (max-height:540px){.extra",i);k=t.index("</style>",j);t=t[:i]+t[k:]
r('r("function vidas(){requestAnimationFrame(escudos);","function vidas(){requestAnimationFrame(escudos);requestAnimationFrame(feras);")\n','')
corta('r("E.dele=E.tut?[...E.tut.e]:PV?"','r("return M.bate(v+E.bon',"")
r("return M.naFera(X,E.ele)?M.golpeAn(v+E.bon,c,e,X,E.ele):M.bate(v+E.bon,c,e,X,{def:[0,0,0,0],cam:null})}","return M.noAnimal(M.bate(v+E.bon,c,e,X,{def:[0,0,0,0],cam:null}),X,E.ele)}")
corta('r("`<small>vence ${M.NOME[(e+1)%4]}${k}</small>`};"','r("  for(const[q,o,d,e]of[[\'eu\'','r("const mudoE=e=>!E.mon&&!E.final&&M.calado(E.eu,E.ele,e);","const mudoE=e=>!E.final&&(E.eu.pel?e!==E.eu.esp:!E.mon&&M.calado(E.eu,E.ele,e));")\nr("const lo=PV&&await troca(\'caca\',{l:LOG},false);","const lo=PV&&await troca(\'caca\',{l:LOG},false);E.lo=lo;")\n')
corta("""  for(const[q,o,b2]of[['eu','ele',b]""","  for(const[q,o,d,e]of[['eu'","  for(const[q,o]of[['eu','ele'],['ele','eu']]){const X=E[q],w=X.pel&&!X.fin&&E['pv'+q]?r['desv_'+q]?'desviou':r['ape_'+q]?'apertou':r['dom_'+q]:0;if(w){const[x,y]=ponto(w==='apertou'?o:q),k=X.esp;toca('bom');for(const z of[60,100])onda(x,y,COR[k],z);numero(x,y-46,w,COR[k],1);await T(620)}}\n  await trocaC();\n")
corta('r("d=danos(x,y);soma','r("for(const q of',"")
corta('r("app.addEventListener(\'pointerdown\'',"open(F,'w')","")
r("const mudoE=e=>!E.final&&(E","const mudoE=e=>!E.final&&(E")
i=t.rindex("open(F,'w')")
t=t[:i]+'''r("x.h=H/s;x.y=Y(longe?chaoE:chaoP);","x.h=H/s;x.y=Y(x.bicho&&!longe?h*.985:longe?chaoE:chaoP);")
r("longe?Math.max(w*.23,l*.5+4):Math.max(w*.27,l*.4));x.orbe=null;","longe?Math.max(w*.23,l*.5+4):Math.max(w*.27,l*(x.bicho?.47:.4)));x.orbe=null;")
r("if(mudoE(e))return'<small class=\\"mal\\">silenciado</small>';","if(mudoE(e))return`<small class=\\"mal\\">${E.eu.pel?`só ${M.NOME[E.eu.esp]}`:'silenciado'}</small>`;")
'''+t[i:]
r("FIG['an'+m.esp])return{img:'an'+m.esp,f:FIG['an'+m.esp],","FIG['an'+m.esp])return{img:'an'+m.esp+(q==='ele'?'':'c'),f:FIG['an'+m.esp+(q==='ele'?'':'c')],")
r("esc:q==='eu'?.62:q==='al'?.7:.72,","bicho:1,esc:(E.mon?.dr?.6:q==='eu'?.74:q==='al'?.78:1.02)*(m.esp===2?.88:1),")
i=t.rindex("open(F,'w')")
t=t[:i]+'''r("const voa2=voa;voa=async function(e,de,q,forca,alvo){if(!Ef.ok||!usaGL()||calmo||de==='mon')return voa2(e,de,q,forca,alvo);",r"""const voa2=voa;
// ataque do animal do Xamã: ele recua, salta no alvo com o seu elemento e volta. Fogo do lobo, pedra do urso, vento da águia, água da anaconda
const CORPOE=[(x,y,h)=>{gota(x,y,3,h*.22);poe({k:'g',x:x+R(-h,h)*.15,y:y+R(-h,h)*.15,c:COR[0],w:h*.2,n:10})},(x,y,h)=>{for(let i=0;i<4;i++)P.push({k:'f',x:x+R(-h,h)*.24,y:y+R(-h,h)*.2,vx:R(-1,1),vy:R(-2.4,-.6),g:-.04,w:h*R(.05,.1),t:0,n:R(14,26)});brasa(x,y,3,h*.25);vai()},(x,y,h)=>{for(let i=0;i<2;i++)RASTRO[2](x+R(-h,h)*.2,y+R(-h,h)*.2,h*.12)},(x,y,h)=>{lascas(x,y+h*.3,1,.8);poeira(x,y+h*.4,1,h*.25)}],
 GOLPEE=[(x,y,h,f)=>{gota(x,y,44*f,30);poca(x,y+h*.4,h*.7,60);if(FX.fx_ia)anima(28,(p,k)=>pfx('fx_ia',x,y,h*.95*f*(1.3-k*.7),{a:Math.min(1,k*2)}))},(x,y,h,f)=>{brasa(x,y,44*f,34);for(let i=0;i<16;i++)P.push({k:'f',x:x+R(-h,h)*.3,y:y+R(.2,.5)*h,vx:R(-1.6,1.6),vy:R(-4,-1),g:-.05,w:h*R(.06,.13),t:0,n:R(20,36)});vai();},(x,y,h,f)=>{if(FX.fx_tornado){const F=FX.fx_tornado,H=h*1.15*f,w=H*F.width/F.height;anima(36,(p,k)=>pfx('fx_tornado',x+3*Math.sin(p.t*.6),y+h*.45,w*(1+.08*Math.sin(p.t*.6)),{h:H,ay:.97,an:.05*Math.sin(p.t*.4),a:Math.min(1,k*3,(1-k)*8)}))}parte(2,x,y,10*f,40)},(x,y,h,f)=>{const b=Math.min(y+h*.45,fimDaArena()-6);racha(x,b,h*.8,80);for(const[d,z]of[[-.36,.34],[.36,.36],[0,.5]])brota(x+d*h,b,h*z*f);lascas(x,b,6,1)}];
// três rasgos de garra que se abrem de cima para baixo, feitos do elemento do animal. No lobo pegam fogo
const RASGO={1:['#ff3a0a','#ff8a1e','#ffd84a','#fff6c8'],3:['#6b4316','#b9822c','#e8c06a','#fff0c4'],2:['#1f8f74','#4fd6b0','#a8f5dc','#ffffff']};
function garras(e,x,y,h,v){const C=RASGO[e],L=[-1,0,1].map(i=>({x0:x+(i*.24+.2)*h*v,y0:y-h*(.5-.05*Math.abs(i)),x1:x+(i*.24-.22)*h*v,y1:y+h*(.44-.08*Math.abs(i)),cx:x+(i*.24-.13)*h*v,cy:y-h*.12,d:(i+1)*.05,l:h*(i?.05:.062)*(e===1?1:.52)})),em=(c,k)=>{const j=1-k;return[j*j*c.x0+2*j*k*c.cx+k*k*c.x1,j*j*c.y0+2*j*k*c.cy+k*k*c.y1]};
 anima(46,(p,k)=>{const g=1-k,al=Math.min(1,k*2.4);ctx.save();soArena();ctx.lineJoin='round';for(const c of L){const f=sua(Math.max(0,Math.min(1,(g-c.d)*5.5)));if(f<=0)continue;const N=16,P0=[];for(let i=0;i<=N;i++){const u=i/N*f,[a,b]=em(c,u),[a2,b2]=em(c,Math.min(1,u+.02)),q=Math.hypot(a2-a,b2-b)||1;P0.push([a,b,-(b2-b)/q,(a2-a)/q,Math.pow(Math.sin(Math.min(1,i/N)*3.1416),.7)])}
   for(const[z,cor,a]of[[2.7,C[0],.22],[2.1,C[0],.4],[1.65,C[1],.9],[1,C[2],1],[.45,C[3],1]]){ctx.globalCompositeOperation=z>2?'lighter':'source-over';ctx.globalAlpha=al*a;ctx.fillStyle=cor;ctx.beginPath();const lado=(s,i)=>{const[a,b,nx,ny,w]=P0[i],t=e===1&&z>.9?1+.55*Math.sin(p.t*.9+i*2.1+z*3)*Math.sin(p.t*.53+i*1.3):1;return[a+nx*s*c.l*z*w*t,b+ny*s*c.l*z*w*t-(e===1&&s*ny<0?c.l*z*.5*w*Math.abs(Math.sin(p.t*.7+i*1.9)):0)]};const V=[];for(let i=0;i<=N;i++)V.push(lado(1,i));for(let i=N;i>=0;i--)V.push(lado(-1,i));ctx.moveTo(...V[0]);for(let i=1;i<V.length-1;i++)ctx.quadraticCurveTo(...V[i],(V[i][0]+V[i+1][0])/2,(V[i][1]+V[i+1][1])/2);ctx.closePath();ctx.fill()}
   if(k>.3)for(let n=0;n<(e===1?2:1);n++){const[a,b]=em(c,Math.random()*f);if(e===1){P.push({k:'f',x:a,y:b,vx:R(-.6,.6),vy:R(-3,-1.2),g:-.05,w:h*R(.04,.08),t:0,n:R(14,24)});if(Math.random()<.4)brasa(a,b,1,6)}else if(e===3){if(Math.random()<.3)lascas(a,b,1,.5)}else RASTRO[2](a,b,h*.05)}}
  ctx.restore()})}
async function boteA(e,de,q,forca,alvo){const meu=de==='eu',[x0,y0]=ponto(de),[x2,y2]=ponto(alvo||(meu?'ele':'eu')),s=Cena.escala()||1,nc=SOLTA[de]||0,f=(.85+Math.min(.45,forca*.02))*(1+.2*nc),ha=($(de)?.getBoundingClientRect().height||80)*2,ht=($(alvo||(meu?'ele':'eu'))?.getBoundingClientRect().height||80)*2,X=naTela(x0),v=meu?1:-1,D=.74*q,dx=(x2-x0)*D/s,dy=(y2-y0)*D/s,z1=meu?.78:1.28;SOLTA[de]=0;++vezCorpo;if(nc)noite(40+16*nc,.08+.05*nc);
 numero(x0,Math.max(120,y0-ha*.45),M.NOME[e],COR[e],1);toca('c'+e,X,1,1);
 await anda(300+130*nc,k=>{const z=saiR(k);Cena.desloca(de,-dx*.1*z,7*z,1-.03*z);if(Math.random()<.7)CORPOE[e](x0-dx*.1*z*s,y0,ha*.8);Cena.magia(x0,y0,COR[e],.5+k*1.6)});
 toca('garra',X);toca('v'+e,X,1,1);
 await anda(250,k=>{const z=k*k*(3-2*k),a=Math.sin(k*3.1416);Cena.desloca(de,dx*(-.1+1.1*z),7*(1-z)+dy*z-26*a,.97+(z1-.97)*z*q);CORPOE[e](x0+dx*s*(-.1+1.1*z),y0+(dy*z-26*a)*s,ha*(meu?.8-.25*z:.8));Cena.magia(x0+dx*s*z,y0+dy*s*z,COR[e],2.6)});
 const gx=x0+(x2-x0)*q,gy=y0+(y2-y0)*q;if(e)garras(e,gx,gy,ht*.95*f,v);GOLPEE[e](gx,gy,ht*.8,f);treme(forca>12?1:0);Cena.magia(0,0,COR[e],0);if(nc){CHOQ.n=nc;CHOQ.x=x2;CHOQ.t=performance.now()}
 const vo=anda(400,k=>{const z=1-ease(k);Cena.desloca(de,dx*z,dy*z-14*Math.sin(k*3.1416),1+(z1-1)*z*q)}).then(()=>Cena.desloca(de,0,0,1));if(q<1)await vo;else await T(90)}
voa=async function(e,de,q,forca,alvo){if(!Ef.ok||!usaGL()||calmo||de==='mon')return voa2(e,de,q,forca,alvo);if(E[de]?.pel&&e===E[de].esp&&e<4)return E.mon?.dr&&de==='ele'?voa2(e,de,q,forca,alvo):boteA(e,de,q,forca,alvo);""")
'''+t[i:]
r("lado:q==='eu'?1:-1,manto:-2,bicho","lado:1,manto:-2,bicho")
r("bicho:1,esc:","rig:window.ANR?.['an'+m.esp+(q==='ele'?'':'c')],...(m.esp===2?{voa:.2,bate:5}:{}),bicho:1,esc:")
r("// ataque do animal do Xamã:",open('an_rig.js').read().replace("const ANR","var ANR")+"// ataque do animal do Xamã:")
r('.esps .mag.pint{height:44vh!important}','.esps .mag.pint{height:44vh!important}.extra button>.ico{width:20px!important;height:20px!important}.extra button{font-size:15px!important;gap:2px!important}')
i=t.rindex("open(F,'w')")
t=t[:i]+"""r("E.res[i]=[...(r.pele?","E.res[i]=[...(r.desv_eu?['g','Desviou']:r.desv_ele?['p','Ele desviou']:r.pele?")
r("`${M.NOME[el]} vence ${M.NOME[e]}: metade do dano`","`${M.NOME[el]} vence ${M.NOME[e]}: ${M.bicho(X,1)?'mas o lobo bate com tudo':'metade do dano'}`")
r("'Seu elemento perde para o dele: ferida dobrada.'","M.bicho(X,3)?'O couro do urso segurou o dano a mais.':r.desv||r.ape?'':'Seu elemento perde para o dele: ferida dobrada.'")
r("await bote(mo,q,r.leva);if(r.bl){","await bote(mo,q,r.leva);if(r.desv||r.ape){const[a,b]=ponto(q);toca('bom');onda(a,b,COR[X.esp],100);numero(a,b-46,r.desv?'desviou':'apertou',COR[X.esp],1)}if(r.bl){")
r("+${M.VEL} do elemento${r['sac_'+o]","${E[o].pel&&M.bicho(E[o],3)?'(o couro do urso segurou os '+M.VEL+' do elemento)':`+${M.VEL} do elemento`}${r['ape_'+o]?', pela metade porque a anaconda apertou':''}${r['sac_'+o]")
r(", −${(X=>X.cam&&M.af(X)===(eu?b:a)?M.VELC:M.VEL)(E[eu?'ele':'eu'])} ${eu?'para ele':'para você'}","${M.bicho(E[eu?'ele':'eu'],1)?', mas o lobo bate com tudo':`, −${(X=>X.cam&&M.af(X)===(eu?b:a)?M.VELC:M.VEL)(E[eu?'ele':'eu'])} ${eu?'para ele':'para você'}`}")
"""+t[i:]
r("Cada poção que ele bebe deixa o próximo golpe","As poções curam 25% a mais nele, e cada uma deixa o próximo golpe")
i=t.rindex("open(F,'w')")
t=t[:i]+"""# a poção cura mais no Alquimista: a tela mostra o valor de quem joga
for a,n in(('M.CURA1',2),('M.CURA2',2),('c.cura',1)):
    r("M.cu("+a+")","M.cu("+a+",E?.eu)",n)
"""+t[i:]
r("`Começa em ${M.NOME[el]} e muda a cada golpe. Se ele derrubar, ganha cristais de ${M.NOME[el]}. Se não, o prêmio é seu.`","`${fraco(el)} Se ele não derrubar, o prêmio vai para você.`")
r("para você</b>${MUDA} Se você","para você</b>${fraco(X)} Se você")
r("`${MUDA} Bate de","`${fraco(el)} Bate de")
r("MUDA='Ele muda de elemento a cada golpe.',","")
r('r("fraco=el=>`Forte","fraco=el=>`Forte")',"")
r("${mo.muda?', e o prêmio vai para ele':''}","${mo.dono?', e o prêmio vai para ele':''}")
r('"VERP=12"','"VERP=13"')
open('novas_ui.py','w').write(t)
