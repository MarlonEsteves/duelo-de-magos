D='/home/user/duelo/'
def abre(f):
    global t,F;F=D+f;t=open(F).read()
def fecha(): open(F,'w').write(t)
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:140]);t=t.replace(a,b)
# ---- regras: cada golpe guarda a conta (par), o valor cheio (ini) e tudo o que somou ou tirou depois (log)
abre('regras.js')
i=t.index(" choque(v,a,b,A,B,ca=0,cb=0,vb=v){");j=t.index(" // escudos primordiais à vista do outro")
t=t[:i]+""" // o que mudou no golpe em cada passo: r.log.eu é o golpe contra A, r.log.ele o golpe contra B
 lg(r,n,f){const z={eu:r.eu,ele:r.ele};f();for(const k of['eu','ele'])if(r[k]!==z[k])r.log[k].push([typeof n==='function'?n(k,r[k]-z[k]):n,r[k]-z[k]])},
 // as parcelas de um golpe antes do elemento; a soma delas é o bate()
 partes(v,c,e,A,B){if(e>3)return[];const t=this.bate(v,c,e,A,B),l=[['dado',v],['el',this.forca(A,e)],['lv',this.dado(A)],['caj',this.extraC(A)],['cam',this.forcaCl(A)],['sg',this.sgF(A)],['carga',c],['casca',A.arma==='perfurante'?0:-(B.casca||0)],['def',-this.defCl(B)],['crit',this.seis(v,A)?Math.round(this.golpe(v,e,A,B)*(this.fc(A)-1)):0]].filter(x=>x[1]),s=t-l.reduce((a,x)=>a+x[1],0);if(s)l.push(['min',s]);return l},
 choque(v,a,b,A,B,ca=0,cb=0,vb=v){const r=this.choque1(v,a,b,A,B,ca,cb,vb);r.log={eu:[],ele:[]};r.par={eu:this.partes(vb,cb,b,B,A),ele:this.partes(v,ca,a,A,B)};r.ini={eu:r.eu,ele:r.ele};
  this.lg(r,(k,d)=>d>0?'lobo':r['desv_'+k]?'desv':r['ape_'+k]?'ape':'urso',()=>this.dom(r,A,B));this.lg(r,'caca',()=>{r.eu=this.noAnimal(r.eu,B,A);r.ele=this.noAnimal(r.ele,A,B)});this.lg(r,'es',()=>{r.eu=this.aparaE(A,b,r.eu);r.ele=this.aparaE(B,a,r.ele)});
  this.lg(r,'meia',()=>{for(const[k,X]of[['eu',A],['ele',B]])if(X.meia&&r[k])r[k]=Math.ceil(r[k]*(1-X.meia)-1e-9)});this.lg(r,'terra',()=>{for(const[k,X]of[['eu',A],['ele',B]])r[k]=this.terra(X,r[k])});if(r.g){r.so=r.g==='eu'?r.eu:r.ele;r.men=Math.max(0,r.cheio-r.so)}
  this.lg(r,'selo',()=>{for(const[k,X]of[['eu',A],['ele',B]])if(X.selo!=null&&r[k]&&this.selR(X))r[k]=Math.ceil(r[k]*(1-this.selR(X))-1e-9)});
  this.lg(r,'primo',()=>{for(const[k,X,g]of[['eu',A,'ele'],['ele',B,'eu']]){const d=r[k];if(X.primo&&d>this.limP(X)){const f=Math.round(d*this.fura(X===A?B:A));r['p'+k]=d-f;r[k]=f;if(f)r['fu_'+k]=f;if(r.g===g)r.g=null}}});
  return r},
"""+t[j:]
r("else{r[k]+=X.sacF;r['sac_'+k]=X.sacF}}","else{r[k]+=X.sacF;r['sac_'+k]=X.sacF;r.log[k].push(['sac',X.sacF])}}")
r("r.eu+=A.lido;r.lido=A.lido","r.eu+=A.lido;r.lido=A.lido;r.log.eu.push(['lido',A.lido])")
r("r.eu-=vl}","r.eu-=vl;r.log.eu.push(['refl',-vl])}");r("r.ele-=ve}","r.ele-=ve;r.log.ele.push(['refl',-ve])}")
r("if(r[k]&&X.pedra){r[k]=Math.ceil(r[k]/2);","if(r[k]&&X.pedra){r.log[k].push(['pedra',Math.ceil(r[k]/2)-r[k]]);r[k]=Math.ceil(r[k]/2);")
r("X.cour-=c;r[k]-=c;r['cou_'+k]=c}","X.cour-=c;r[k]-=c;r['cou_'+k]=c;r.log[k].push(['cour',-c])}")
r("if(X.primo&&r.leva>this.limP(X)){r.leva=0;r.bl=true;return r}","if(X.primo&&r.leva>this.limP(X)){r.blv=r.leva;r.leva=0;r.bl=true;return r}")
r("if(this.mestre(X,e)&&Y.vida>0){","if(this.mestre(X,e)&&Y.vida>0&&X.vida>0){")
fecha()
# ---- tela
abre('index.html')
r("VERP=29","VERP=30")
# a vida na tela anda junto com os golpes: VIS é o que já foi mostrado; as regras já calcularam tudo
r("let preM='';function vidas(){","""let VIS=null;const V=q=>VIS?.[q]||E[q],desce=(q,n)=>{if(VIS?.[q])VIS[q].vida=Math.max(0,VIS[q].vida-n)},subiu=(q,n)=>{if(VIS?.[q])VIS[q].vida=Math.min(VIS[q].max,VIS[q].vida+n)},foto=()=>{VIS={};for(const q of['eu','ele'])VIS[q]={vida:E[q].vida,max:E[q].max}};
let preM='';function vidas(){""")
r("['ve','be','se',E.eu],['vd','bd','sd',E.ele]","['ve','be','se',V('eu')],['vd','bd','sd',V('ele')]")
r("m.cam==='xama'&&m.pel?`","m.cam==='xama'&&m.pel&&E['pv'+q]?`")
r("if(!(d>0))return;toca('b'+e);","if(!(d>0))return;desce(quem,d);toca('b'+e);")
r("async function segunda(q){vidas();","async function segunda(q){if(VIS?.[q])VIS[q].vida=E[q].vida;vidas();")
r("filter(q=>E[q].pel&&!E['pv'+q]);if(!n.length)return;for(const q of n){E['pv'+q]=1;","filter(q=>E[q].pel&&!E['pv'+q]&&!(VIS?.[q]?.vida>0));if(!n.length)return;for(const q of n){if(VIS?.[q]){VIS[q].vida=0;vidas()}E['pv'+q]=1;if(VIS?.[q])VIS[q]={vida:E[q].max,max:E[q].max};")
r("</b>${X.vida} de vida. Agora só ataca","</b>${V(q).vida} de vida. Agora só ataca")
r("</b>${X.vida} de vida, só ataca com","</b>${V('eu').vida} de vida, só ataca com")
r("numero(cx,y-20,w.v?'+'+w.v:'vida cheia','#8fd0ff',!w.v);vidas()","subiu(q,w.v);numero(cx,y-20,w.v?'+'+w.v:'vida cheia','#8fd0ff',!w.v);vidas()")
# a conta de um golpe, do dado até a vida
r("const danos=(ele,eu)=>","""const NLG={dado:'do dado',lv:'do level',caj:'do cajado',cam:'da classe',sg:'do Sangue',carga:'da carga',casca:'da casca de pedra',crit:'do crítico',min:'do golpe mínimo',lobo:'do lobo',desv:'da águia, que desviou',ape:'do aperto da anaconda',urso:'do couro do urso',caca:'do cajado Caçador',es:'da Proteção',meia:'do Primordial que quebrou',terra:'do manto de Terra',selo:'do Selo',primo:'do Primordial',sac:'do sacrifício',lido:'porque ele estudou você',refl:'do Revide',pedra:'do escudo de pedra',cour:'da Couraça'};
// t = quem leva o golpe; X = quem bateu, O = quem levou
const contaT=(r,t,e,X,O)=>{if(e>3)return'';const l=r.par[t],s=l.reduce((a,x)=>a+x[1],0),d=r.ini[t]-s,g=(r.g0==='eu'?'ele':r.g0==='ele'?'eu':0),q=[...l,...(d?[[g===t?'+el':g?'-el':'nin',d]]:[]),...r.log[t]],n=k=>k==='el'?`de ${M.NOME[e]}`:k==='def'?O.cam==='guardiao'?'do Guardião':O.cam==='alquimista'?'das poções':'da defesa':k==='cam'&&X.cam==='alquimista'?'das poções':k==='+el'?'por vencer no elemento':k==='-el'?'por perder no elemento':k==='nin'?'porque ninguém venceu':NLG[k];return`${t==='ele'?'Seu golpe':'Golpe dele'}: ${q.map(([k,v],i)=>`${i&&v>0?'+':v<0?'−':''}${Math.abs(v)} ${n(k)}`).join(' ')} = <u class="tot">${r[t]}</u>. `};
// linhas embaixo do dado: o que cada um perdeu e o que segurou o resto
const SGR={cour:'Couraça',primo:'Primordial',refl:'Revide',pedra:'Pedra'},segL=(r,t)=>{const v={};for(const[k,n]of r.log[t])if(SGR[k])v[k]=(v[k]||0)-n;if(r['p'+t])v.primo=r['p'+t];if(r['rc_'+(t==='ele'?'eu':'ele')])v.cour=(v.cour||0)+r['rc_'+(t==='ele'?'eu':'ele')];return Object.entries(v).filter(x=>x[1]>0).map(([k,n])=>[k,n])},escN=(k,n)=>`<i class="sgl" style="color:${{cour:'#dbe6f2',primo:'#ffd663',refl:'#7dffa8',pedra:'#e0a03c'}[k]}" title="${SGR[k]} segurou ${n}"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 1.5l9 3.2v7c0 5.6-3.8 9.3-9 11-5.2-1.7-9-5.4-9-11v-7z"/></svg>${n}</i>`,linD=(r,t,x,v)=>v?[`${t==='ele'?'ele':'você'} −${x}${segL(r,t).map(z=>escN(...z)).join('')}`]:[];
const danos=(ele,eu)=>""")
i=t.index("const r=M.aplica(v,a,b,E.eu,E.ele,ca,cb,vb);");j=t.index("  if(!E.eu.vida||!E.ele.vida)break}app.querySelector('.conf')?.remove()")
t=t[:i]+r"""foto();const r=M.aplica(v,a,b,E.eu,E.ele,ca,cb,vb);r.g0=M.venceu(a,b);
  const ct=`${r.lido?`Ele estudou você: +${r.lido}. `:''}${contaT(r,'ele',a,E.eu,E.ele)}${contaT(r,'eu',b,E.ele,E.eu)}`,pb=[r.peu&&`Seu Primordial bloqueou ${r.peu} e quebrou`,r.pele&&`O Primordial dele bloqueou ${r.pele} e quebrou`].filter(Boolean),eu=r.g0==='eu',q0=r.g0,o0=eu?'ele':'eu';
  // chegada do golpe: desvio, escudos, vida. Se não tirou nada, aparece o zero
  const chega=async(q,e)=>{const p=r['p'+q],c=r['cou_'+q]||0,d=r[q],[x,y]=ponto(q),X1=Math.max(100,Math.min(x,app.clientWidth-100));if(r['desv_'+q]){toca('bom');for(const z of[60,100])onda(x,y,COR[2],z);numero(X1,y-46,'desviou',COR[2],1);return T(500)}
   if(p){bateEsc(q,'primo');toca('bom');for(const k of[60,95,130])onda(x,y,'#ffd663',k);numero(X1,y-20,`bloqueou ${p}`,'#ffd663',1);await T(d||c?380:560)}if(c)await cobriu(q,c);if(d>0)await fere(q,d,e);else if(!p&&!c){toca('b'+e);onda(x,y,'#c9d6e2',60);numero(x,y-20,'0','#c9d6e2');await T(230)}};
  msg(`<b>${pb.length>1?'Os dois escudos seguraram e quebraram':pb.length?pb[0]:a===4||b===4?a===4&&b===4?'Os dois carregam':a===4?'Você carrega':'Ele carrega':q0?`${M.NOME[eu?a:b]} vence ${M.NOME[eu?b:a]}: +${M.VEL} ${eu?'para você':'para ele'}`:`${M.NOME[a]} ${a===b?'contra':'e'} ${M.NOME[b]}: ninguém vence`}</b>${ct}`);
  await Promise.all([a===4?carga('eu'):voa(a,'eu',q0?eu?1:.45:b===4?1:.5,Math.max(3,r.ini.ele)),b===4?carga('ele'):voa(b,'ele',q0?eu?.45:1:a===4?1:.5,Math.max(3,r.ini.eu))]);
  if(!q0&&a<4&&b<4){const[x1,y1]=ponto('eu'),[x2]=ponto('ele');onda((x1+x2)/2,y1-30,'#fff',70)}
  await Promise.all([b<4?chega('eu',b):0,a<4?chega('ele',a):0]);await T(450);
  for(const[q,o,d,e]of[['eu','ele',r.volta.eu,a],['ele','eu',r.volta.ele,b]])if(d){bateEsc(o,'refl');const[x,y]=ponto(o);msg(`<b>${o==='eu'?'Seu Revide':'O Revide dele'} devolveu ${d}</b>`);toca('bom');onda(x,y,'#7dffa8',110);numero(x,y-50,'refletiu','#7dffa8',1);await T(260);await voa(e<4?e:0,o,1,d);await fere(q,d,e<4?e:0);await T(420)}
  for(const q of['eu','ele'])if(r.vive[q]&&V(q).vida<=0)await segunda(q);await trocaC();
  if(r.g){const q=r.g,o=q==='eu'?'ele':'eu',e=q==='eu'?a:b;
   if(r.roubo){const[x,y]=ponto(q),[X,Y]=ponto(o);toca('bom');faisca(X,Y,'#ff5470',16,7);onda(x,y,'#ff5470',90);numero(x,y-20,'+'+r.roubo,'#ff8fa3');subiu(q,r.roubo);vidas();await T(520)}if(r.ouro){const[x,y]=ponto(q),[X,Y]=ponto(o);toca('moeda');faisca(X,Y,'#ffd663',22,8);numero(X,Y+20,'−'+r.ouro+' ouro','#ffd663',1);numero(x,y+20,'+'+r.ouro+' ouro','#ffd663',1);vidas();await T(560)}if(r.veneno){const[x,y]=ponto(o);onda(x,y,'#8fdc3f',80);numero(x,y+20,'veneno','#8fdc3f',1);vidas();await T(420)}
   if(r.efeito!==undefined&&(e>0||r.cura)){const[x,y]=ponto(e===1?o:q);toca('bom');onda(x,y,COR[e],90);parte(e,x,y,5,16);numero(x,y-20,[`+${r.cura}`,'queimando','vai espiar','escudo de pedra'][e],COR[e],e>0);if(e===0)subiu(q,r.cura);vidas();await T(520)}}
  for(const[q,o]of[['eu','ele'],['ele','eu']]){const md=r['mal_'+o],nc=r['nec_'+o],[x,y]=ponto(o),e=o==='eu'?a:b;if(md){msg(`<b style="color:#c78bff">A maldição pegou</b>${o==='eu'?'Você usou':'Ele usou'} ${M.NOME[e]}: −${md} de vida.`);toca('b2');for(const z of[60,100,140])onda(x,y,'#c78bff',z);faisca(x,y,'#c78bff',34,8);numero(x,y-20,'−'+md,'#c78bff');desce(o,md);vidas();await T(760)}
   if(nc){msg(`<b style="color:#7df0b0">O espírito ${q==='eu'?'que você trouxe':'do Necromante'} atacou</b>${o==='eu'?'Você perde':'Ele perde'} ${nc}.`);const[X,Y]=ponto(q);toca('v2');faisca(X,Y-30,'#7df0b0',26,8);await T(260);toca('b2');for(const z of[60,100,140])onda(x,y,'#7df0b0',z);faisca(x,y,'#7df0b0',34,8);numero(x,y-20,'−'+nc,'#7df0b0');treme(0);desce(o,nc);vidas();await T(760)}}
  for(const[q,o]of[['eu','ele'],['ele','eu']]){const X=E[q],w=X.pel&&!X.fin&&E['pv'+q]?r['ape_'+q]?'apertou':r['dom_'+q]:0;if(w){const[x,y]=ponto(w==='apertou'?o:q),k=X.esp;toca('bom');for(const z of[60,100])onda(x,y,COR[k],z);numero(x,y-46,w,COR[k],1);await T(620)}}
  await trocaC();
  for(const[q,o]of[['eu','ele'],['ele','eu']])if(r.rep[q]||r['rc_'+q]){msg(`<b style="color:${COR[2]}">O manto de Ar repetiu ${q==='eu'?'seu golpe':'o golpe dele'}</b>${r['rc_'+q]?`A Couraça segurou ${r['rc_'+q]}. `:''}${o==='eu'?'Você perde':'Ele perde'} mais ${r.rep[q]}.`);const[x,y]=ponto(q);toca('v2');onda(x,y,COR[2],110);await voa(2,q,1,r.rep[q]);if(r['rc_'+q])await cobriu(o,r['rc_'+q]);await fere(o,r.rep[q],2);await T(420)}
  for(const[q,o]of[['eu','ele'],['ele','eu']])if(r.man[q])await desperta(q,r.man[q],o);
  for(const q of['eu','ele'])if(r.vive[q]&&V(q).vida<=0)await segunda(q);await trocaC();
  {E.dv=[VIS.eu.vida-E.eu.vida,VIS.ele.vida-E.ele.vida];VIS=null;vidas();const mx=k=>(r.rep[k]||0)+(r.man[k]?.e===1?r.man[k].v:0),x=r.ele+r.volta.ele+(r.mal_ele||0)+(r.nec_ele||0)+mx('eu'),y=r.eu+r.volta.eu+(r.mal_eu||0)+(r.nec_eu||0)+mx('ele');soma[0]+=x;soma[1]+=y;const tomo=r.eu+(r.cou_eu||0)+(r.volta?.eu||0),causo=r.ele+(r.cou_ele||0)+(r.volta?.ele||0);E.res[i]=[...(r.desv_eu&&a<4&&r.desv_ele?['m','Desviaram']:r.desv_eu?['g','Desviou']:r.desv_ele?['p','Ele desviou']:r.pele&&r.peu?['m','Seguraram']:r.pele?['p','Ele segurou']:r.peu?['g','Defendeu']:a===4&&b===4?['m','Carregaram']:a===4?['m','Carregou']:b===4?['g','Acertou']:r.men&&(r.g==='eu'?tomo>causo:causo>tomo)?['m',r.g==='eu'?`Cortou ${r.men}`:`Ele cortou ${r.men}`]:q0==='eu'?['g','Venceu']:q0?['p','Perdeu']:['m','Empate']),[...linD(r,'ele',x,a<4||x),...linD(r,'eu',y,b<4||y)]];E.dbg?.push({a,b,r,res:E.res[i],dv:E.dv});colunas();await T(650)}
"""+t[j:]
# fim da rodada: queimadura, veneno, calor e cura, um de cada vez
r("if(E.eu.vida&&E.ele.vida){const f=fx=","if(E.eu.vida&&E.ele.vida){foto();const f=fx=")
r("numero(x,y-20,'−'+f[q][k],cor)}treme(0);vidas();","numero(x,y-20,'−'+f[q][k],cor);desce(q,f[q][k])}treme(0);vidas();")
r("if(f[q].cu)cura(q,f[q].cu);if(f.eu.cu||f.ele.cu){vidas();await T(420)}for(const q of['eu','ele'])if(f[q].vive)await segunda(q);await trocaC()}","if(f[q].cu){cura(q,f[q].cu);subiu(q,f[q].cu)}if(f.eu.cu||f.ele.cu){vidas();await T(420)}for(const q of['eu','ele'])if(f[q].vive)await segunda(q);await trocaC();VIS=null;vidas()}")
# caça, invasão e boss
r("[e<4&&`monstro −${r.dano}`,lv&&`${q==='eu'?'você':'ele'} −${lv}`].filter(Boolean)]","[e<4&&`monstro −${r.dano+(r.volta&&lv!=null?r.volta:0)+(mo.mfx||0)}`,lv!=null&&`${q==='eu'?'você':'ele'} −${lv}${r.bl?escN('primo',r.blv):''}${r.cou?escN('cour',r.cou):''}${r.volta?escN('refl',r.volta):''}`,lv!=null&&r.desv&&'a águia desviou'].filter(Boolean)]")
r("placa(mo);nota(0);M.mostra","mo.mfx=0;placa(mo);nota();M.mostra")
r("if(r.cou){X.cour-=r.cou;await cobriu(q,r.cou)}const p=","if(r.cou){X.cour-=r.cou;await cobriu(q,r.cou)}foto();const p=")
r("vv=M.tira(X,r.leva);if(vv)setTimeout","vv=M.tira(X,r.leva);desce(q,r.leva);if(vv)setTimeout")
r("if(p)numero(A,B-10,'−'+p,COR[el]);vidas()","if(p)numero(A,B-10,'−'+p,COR[el]);else if(!r.cou&&!r.desv)numero(A,B-10,'0','#c9d6e2');vidas()")
r("if(vv)await T(1200);await trocaC();const mw=","if(vv)await T(1200);await trocaC();VIS=null;const mw=")
r("if(mw.e===1){mo.vida-=mw.v;placa(mo)}}if(r.volta","if(mw.e===1){mo.vida-=mw.v;mo.mfx=mw.v;nota(p);placa(mo)}}if(r.volta")
# dragão: também mostra o que você tomou
r("vv[k]=M.tira(X,r.leva);mo.st.tomou","VIS??foto();vv[k]=M.tira(X,r.leva);desce(q,r.leva);r.q=0;E.lv=E.lv||[];E.lv[k]=[p,r];mo.st.tomou")
r("for(const k of[0,1])if(vv[k])await segunda(QS[k]);await trocaC();if(A.vida&&B.vida)","{const[p,z]=E.lv[0];E.res[i][2]=[E.res[i][2].slice(0,2).join(', '),`sofreu ${p}`,z.bl&&'<i class=\"sgl\">Primordial segurou</i>',z.cou&&`<i class=\"sgl\">Couraça segurou ${z.cou}</i>`,z.volta&&`<i class=\"sgl\">Revide devolveu ${z.volta}</i>`].filter(Boolean);colunas()}for(const k of[0,1])if(vv[k])await segunda(QS[k]);await trocaC();VIS=null;if(A.vida&&B.vida)")
r(".res strong{font:700 21px/1 Teko",".res .sgl{font-style:normal;color:#b9d4ea;margin-left:4px;white-space:nowrap}.res .sgl svg{width:15px;height:15px;vertical-align:-2px;margin-right:2px}.linha:has(.ddv){position:relative;z-index:1}.linha .ddv{margin:1px auto -3px;width:max-content;padding:1px 5px 0;border-radius:6px;background:#0b2c2be0}@media (orientation:landscape) and (max-height:540px){.res small{font-size:12px!important;white-space:normal!important;text-align:center;max-width:78px}.res i.sgl{margin-left:2px}.res i.sgl svg{width:12px;height:12px}}#msg .tot{text-decoration:none;font-size:inherit!important;color:#ffd663}.res strong{font:700 21px/1 Teko")

# ---- Xamã: a transformação. O corpo cai, a luz do espírito cobre, o bicho cresce dentro dela e aparece
r("if(!outro&&m?.pel&&FIG['an'+m.esp])","if(!outro&&m?.pel&&E['pv'+(q==='eu'?'eu':'ele')]&&!E['qd'+(q==='eu'?'eu':'ele')]&&FIG['an'+m.esp])")
r("E['pv'+q]=1;if(VIS?.[q])","E['qd'+q]=1;E['pv'+q]=1;if(VIS?.[q])")
r("'Mas ele volta no corpo de um animal.'}`);await T(1300);","'Mas ele volta no corpo de um animal.'}`);await cai(q);")
r("if(l[i]!=null&&l[i]<4)l[i]=e;pinta();vidas();colunas();botao();const[x,y]=ponto(q);toca('ganhou');toca('v'+e);for(const z of[70,120,170])onda(x,y,COR[e],z);faisca(x,y,COR[e],50,10);parte(e,x,y,12,60);msg(","if(l[i]!=null&&l[i]<4)l[i]=e;await vira(q,e);vidas();colunas();botao();const[x,y]=ponto(q);msg(")
r("async function trocaC(){","""const lugQ=q=>q==='ele'&&E.mon?.dr?null:q,mexe=(q,s)=>{if(usaGL()&&lugQ(q))Cena.desloca(q,0,0,s)};
// o corpo perde as forças
async function cai(q){const[x,y]=ponto(q);if(calmo)return T(700);circulo(q,'#ffc861');for(const z of[60,110])onda(x,y,'#ffc861',z);await anda(650,k=>mexe(q,1-.2*k*k));await T(500)}
async function vira(q,e){const g=$(q),ar=app.querySelector('.arena'),n='an'+e+(q==='ele'&&!E.mon?.dr?'':'c'),c=COR[e],pronto=()=>{E['qd'+q]=0;pinta()};if(usaGL())await Promise.race([Cena.carrega(n+'.webp').catch(()=>{}),T(2500)]);if(calmo||!g||!ar){pronto();mexe(q,1);const[x,y]=ponto(q);toca('v'+e);onda(x,y,c,120);return T(300)}
 const a=ar.getBoundingClientRect(),z=g.getBoundingClientRect(),h=Math.min(a.height*.95,z.height*1.5),d=document.createElement('div');d.className='xf';d.style.cssText=`--c:${c};--i:url(arte/${n}.webp);left:${z.left-a.left+z.width/2}px;bottom:${Math.max(0,a.bottom-z.bottom-(q==='ele'?z.height*.22:6))}px;height:${h}px;width:${h}px`;d.innerHTML='<u></u><s></s><i></i>';const v=document.createElement('div');v.className='xfv';ar.append(v,d);
 const[x,y]=ponto(q),sob=setInterval(()=>{const w=R(-1,1)*h*.3;poe({k:'g',x:x+w,y:y+z.height*.45,c,w:R(5,13),cresce:-.3,n:44,vy:-R(2,5),vx:-w*.02});faisca(x+w,y+z.height*.4,c,3,5)},60);toca('v'+e);circulo(q,c);
 await anda(1150,k=>mexe(q,Math.max(.02,.8*(1-Math.max(0,k-.4)/.4))));clearInterval(sob);
 toca('rugido');pronto();mexe(q,.55);poe({k:'l',x:0,y:0,c,f:.3,n:14});treme(1);d.classList.add('xok');v.classList.add('xok');const[X,Y]=ponto(q);for(const w of[80,140,200])onda(X,Y,c,w);parte(e,X,Y,13,64);faisca(X,Y,c,46,11);
 await anda(560,k=>mexe(q,.55+.45*(1+2.2*(k-1)**3+1.2*(k-1)**2)));mexe(q,1);setTimeout(()=>{d.remove();v.remove()},500);await T(250)}
async function trocaC(){""")
r(".res .sgl{",""".xf{position:absolute;transform:translateX(-50%);pointer-events:none;z-index:3}.xf>*{position:absolute;inset:0}.xf u{left:14%;right:14%;top:-60%;bottom:-6%;background:linear-gradient(90deg,transparent,var(--c) 30%,#fff 50%,var(--c) 70%,transparent);filter:blur(9px);transform-origin:50% 100%;animation:xfu 1.15s ease-in both}.xf s{inset:-12% -8% -10%;background:radial-gradient(closest-side,#fff 8%,var(--c) 52%,transparent);animation:xfs 1.15s ease-in both}.xf i{background:#fff;-webkit-mask:var(--i) center bottom/contain no-repeat;mask:var(--i) center bottom/contain no-repeat;filter:drop-shadow(0 0 10px var(--c));transform-origin:50% 100%;animation:xfi 1.15s ease-out both}.xf.xok>*{animation:xff .5s ease-out both}.xfv{position:absolute;inset:0;pointer-events:none;background:radial-gradient(circle,transparent 25%,#03101acc);animation:xfv .5s both;z-index:2}.xfv.xok{animation:xfv .5s reverse both}@keyframes xfu{0%{opacity:0;transform:scale(.25,.1)}30%{opacity:.9}100%{opacity:.95;transform:none}}@keyframes xfs{0%{opacity:0;transform:scale(.2)}40%{opacity:.8}100%{opacity:1;transform:scale(1.05)}}@keyframes xfi{0%,30%{opacity:0;transform:scale(.35)}65%{opacity:.8}100%{opacity:1;transform:scale(1)}}@keyframes xff{from{opacity:.9}to{opacity:0;transform:scale(1.18)}}@keyframes xfv{from{opacity:0}to{opacity:1}}
.res .sgl{""")
fecha()
