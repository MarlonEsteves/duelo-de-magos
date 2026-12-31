# mercado: sete cartas do mesmo tamanho, todas compradas segurando; botão de dano limpo
import re
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t
    assert t.count(a)>=1 if n==0 else t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("VERP=15","VERP=16")
# --- segurar compra, em qualquer lugar que tenha data-seg
r("ev.target.closest('.prat [data-p^=l]');larga()","ev.target.closest('[data-seg]');larga()")
r("if(ev.target.closest('.prat'))ev.preventDefault()","if(ev.target.closest('.ct,.lin2,.prat'))ev.preventDefault()")
r("ev.detail&&b.matches('.prat [data-p^=l]')","ev.detail&&b.matches('[data-seg]')")
r("b.closest('.carta,.loja'))","b.closest('.ct,.lin2'))")
# --- telas do mercado
a=t.index("const cabe=i=>vez&&(sel[i]!==null||");b=t.index("${recA()?`<div class=\"recg\">",a)
NOVO=r'''const cabe=i=>vez&&sel[i]===null&&cs[i].v<=A.ouro&&!(cs[i].escudo&&M.inteira(A)),
 bt=(p,k,n,s,ok)=>`<button class="cb${/^e\d$/.test(k)?' crs':''}" style="--a:url(arte/i_${k}.webp);--c:${/^e\d$/.test(k)?COR[k[1]]:'#ffd663'}" data-p="${p}" data-seg ${vez?ok?'':'aria-disabled="true"':'disabled'}><b${n.length>9?' class="lg"':''}>${n}</b><small>${s}</small></button>`,
 ct=(x,v,cl,tg)=>`<div class="ct ${cl}">${x}<div class="pc">${v}</div>${tg?`<em class="tg">${tg}</em>`:''}</div>`,
 CT={peca:()=>['peca','Cajado',`peça ${Math.min(M.PECAS,A.arma?M.jun(A,A.arma):M.junta(A))} de ${M.PECAS}`],p1:()=>['p1','Fôlego',`cura ${M.cu(M.CURA1,A)}`],p2:()=>['p2','Vigor',`cura ${M.cu(M.CURA2,A)}`],mina:c=>['mina','Veio',`+${c.mina} por rodada`],primo:()=>['primo','Primordial','bloqueia 1'],refl:()=>['refl','Revide','devolve '+pcR()],escudo:()=>['escudo','Couraça',M.inteira(A)?'inteira':A.cour?'conserta':`aguenta ${M.courM(A)}`],selo:()=>['selo','Selo',`peça ${A.pesc%M.PESC} de ${M.PESC}`],trans:()=>['trans','Transmutar','muda cristal']},
 cab=(k,c)=>(CT[k==='pesc'?'selo':k]||(()=>[k,item(c)[2],'']))(c);
 $('cols').className='';$('cols').innerHTML=`<div class="merc">${cs.map((c,i)=>{const meu=sel[i]!==null,del=!vez&&dele.some(m=>m.i===i);return ct(c.ops?c.ops.map(([e,p],o)=>bt(''+i+o,'e'+e,'+'+M.cri(A,e,p),M.NOME[e],cabe(i))).join(''):bt(i+'0',...cab(nomeArte(c),c),cabe(i)),c.v,(c.ops?.length>1?'dois ':'')+(meu?'ja':vez&&!cabe(i)?'nao':''),meu&&del?'os dois':meu?vez?'comprado':'você':del?'ele':'')}).join('')}<div class="ct prx"><span>Próximas</span>${prox.map(v=>`<i>${v}</i>`).join('')}</div>${vez?M.PRAT.filter(q=>(q!=='esc'||!E.solo)&&(q!=='peca'||!A.jo)).map(q=>{const ja=A.hoje?.[q],ok=!ja&&M.custa(q)<=A.ouro&&!(q==='esc'&&M.VIT==='escudo'&&M.inteira(A));return ct(bt('l'+q,...cab(q==='esc'?M.VIT:q),ok),M.custa(q),ja?'ja':ok?'':'nao',ja?'comprado':'')}).join(''):''}</div>${vez?`<div class="lin2">${A.arma&&!recA()?'<button class="trc" data-p="x">Trocar cajado</button>':''}'''
t=t[:a]+NOVO+t[b:]
r('''<button data-p="ro" ${''','''<button data-seg data-p="ro" ${''');r('''<button data-p="rc" ${''','''<button data-seg data-p="rc" ${''')
r('''<div class="prat elv"><button data-p="l${k}"''','''<div class="prat elv"><button data-seg data-p="l${k}"''')
r("total=()=>cs.reduce((a,c,i)=>a+(sel[i]===null?0:c.v),0)","total=()=>0")
r("go(g?`Comprar por ${g}`:'Passar',true)","go(sel.some(x=>x!==null)||Object.values(A.hoje||{}).some(Boolean)?'Continuar':'Passar',true)")
r("${Math.min(...cs.map(c=>c.v))>A.ouro?'Não dá para comprar agora. ':''}Próxima rodada: ${A.ouro-g+A.renda+cs.reduce((a,c,i)=>a+(sel[i]!==null&&c.mina||0),0)}.","Segure uma carta para comprar. Próxima rodada: ${A.ouro+A.renda}.")
r("app.querySelectorAll('.carta').forEach((x,k)=>x.animate","app.querySelectorAll('.merc .ct').forEach((x,k)=>k<3&&x.animate")
r("Cada golpe gasta ${M.CJG}.`);toca('toque');continue}","Cada golpe gasta ${M.CJG}. Segure para recarregar.`);toca('toque');continue}")
r("else conta(nomeArte(cs[+q[0]]),cs[+q[0]].escudo&&M.inteira(A)?'A sua está inteira.':'Falta ouro.');","else{const c=cs[+q[0]],sg=sel[+q[0]]!==null?'Já comprada.':c.escudo&&M.inteira(A)?'A sua está inteira.':c.v>A.ouro?'Falta ouro.':'Segure para comprar.';if(c.ops){const[e,p]=c.ops[+q[1]];msg(`<b>${M.cri(A,e,p)} cristais de ${M.NOME[e]}</b>No ataque, cada um soma dano em ${M.NOME[e]}. No manto, cada um dá ${M.DV} de vida e fortalece o poder. <em class=\"sg\">${sg}</em>`)}else conta(nomeArte(c),sg)}")
r("sel[i]=sel[i]===o?null:o;toca('toque');tela(true);if(sel[i]!==null&&!cs[i].ops)conta(nomeArte(cs[i]))}","if(sel[i]!==null||cs[i].v>A.ouro)continue;{const nv0=[...A.nv];sel[i]=o;M.compra(A,cs[i],o,'solto');toca('bom');pinta();vidas();const c=cs[i],[x,y]=ponto('eu'),e=c.ops?c.ops[o][0]:-1,sb=e>=0&&A.nv[e]>nv0[e];if(e>=0){parte(e,x,y,12,46);onda(x,y,COR[e],90)}if(sb)toca('ganhou');numero(Math.max(110,x),y-10,sb?grau(A.nv[e],e):e>=0?`+${M.cri(A,...c.ops[o])} ${M.NOME[e]}`:cab1(c),e>=0?COR[e]:'#ffd663',1)}tela(true)}")
r("const recA=()=>","const cab1=c=>c.mina?`+${c.mina} por rodada`:c.peca?'+1 peça':c.pesc?'+1 peça de selo':({primo:'Primordial',refl:'Revide',escudo:'Couraça',trans:'Transmutar',p1:'Fôlego',p2:'Vigor'})[nomeArte(c)]||'comprado',recA=()=>")
r("cs.forEach((c,i)=>{if(sel[i]!==null)M.compra(A,c,sel[i],'solto')});dele.forEach","dele.forEach")
a=t.index("const nvs=[...new Set(cs.flatMap(");b=t.index("\n",a);t=t[:a].rstrip()+t[b:]
# --- botão de dano
r('class="magias">${[0,1,2,3].map(e=>`<button class="mag e${e}" data-e="${e}" ${es&&E.sel>=0&&!mudoE(e)?\'\':\'disabled\'}>${icoA(\'i_e\'+e)}<span>${M.NOME[e]}${dicaMag(e)}</span><b>${es&&E.sel>=0?danoMag(e):\'\'}</b></button>`',
  'class="golpes">${[0,1,2,3].map(e=>`<button class="mag gol e${e}" data-e="${e}" ${es&&E.sel>=0&&!mudoE(e)?\'\':\'disabled\'}><span>${M.NOME[e]}${dicaMag(e)}</span><b>${es&&E.sel>=0?danoMag(e):\'\'}</b></button>`')
r("k=f?` <u>+${f}</u>`:''","k=''")
# --- aula 2
r("ate(()=>app.querySelector('.prat'))","ate(()=>app.querySelector('.merc'))")
r("""Cartas de elemento dão cristais, e cristal é dano. Toque em <b class="e1">Fogo</b>.','.carta [data-p="00"]',()=>app.querySelector('.carta [data-p="00"]')?.getAttribute('aria-pressed')==='true')""","""Cartas de elemento dão cristais, e cristal é dano. Segure o dedo em <b class="e1">Fogo</b> até encher: assim se compra.','.merc [data-p="00"]',()=>A.solto[1]>0)""")
r("Embaixo fica a loja. Dê um toque rápido na poção para ver o que ela faz.','.prat [data-p=lp1]'","Embaixo fica a loja, que não muda. Dê um toque rápido na poção para ver o que ela faz.','.merc [data-p=lp1]'")
r("segure o dedo nela até encher.','.prat [data-p=lp1]'","segure o dedo nela até encher.','.merc [data-p=lp1]'")
r("await faz('Pague a carta de Fogo.','.pe .go',()=>A.atk[1]||A.solto[1]);await p;","{let ok=0;p.then(()=>ok=1);await faz('Pronto. Siga em frente.','.pe .go',()=>ok)}await p;")
r("em que mais"," em que mais") if 0 else None
r(".jogo:has(.mercado,",".jogo:has(.merc,")
CSS='''
/* mercado */
.merc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:9px 7px;--h:clamp(96px,calc((100dvh - 440px)/2),150px)}
.ct{container-type:size;position:relative;height:var(--h);border-radius:12px;overflow:hidden;display:flex;flex-direction:column;background:#070d14;border:2px solid #c9973f;box-shadow:inset 0 0 0 1px #000,0 0 0 1px #4a3010,0 5px 12px #0009}
.cb{position:relative;flex:1;min-height:0;width:100%;border:0;padding:0 2px 3px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;cursor:pointer;color:#fff;background:linear-gradient(#0000 42%,#050b12d9 74%,#050b12),var(--a) 50% 0/100% auto no-repeat,#04080d;text-shadow:0 1px 2px #000,0 0 5px #000;overflow:hidden;touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}
.cb b{font:700 20px/.95 Teko,sans-serif;color:#ffe9b0;letter-spacing:-.2px;white-space:nowrap}.cb b.lg{font-size:17px}.cb small{font:600 11.5px/1.1 Barlow,sans-serif;color:#dfe9e6;white-space:nowrap}
.cb.crs b{font-size:32px;line-height:.8;color:#fff}.cb.crs small{font:700 16px/1 Teko,sans-serif;color:var(--c)}
.ct.dois .cb{flex-direction:row;align-items:center;justify-content:flex-end;gap:0;padding:3px 6px 0 0;background:linear-gradient(90deg,#0000 30%,#050b12c0 72%,#050b12),var(--a) 0 42%/74% auto no-repeat,#04080d;display:grid;grid-template-rows:auto auto;align-content:center;justify-items:end}
.ct.dois .cb b{font-size:27px}.ct.dois .cb small{font-size:15px}.ct.dois .cb+.cb{border-top:1px solid #c9973f}
.pc{flex:none;height:22px;display:flex;align-items:center;justify-content:center;gap:5px;font:700 19px/1 Teko,sans-serif;color:#2a1900;background:linear-gradient(#f7d777,#b9832a);padding-top:2px}.pc::before{content:"";width:12px;height:12px;border-radius:50%;margin-top:-3px;background:radial-gradient(circle at 35% 30%,#fffbe0,#e9a92c 60%,#8a5711);box-shadow:0 0 0 1.5px #5e3d14}
[data-seg]{position:relative;overflow:hidden;touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}
[data-seg]::after{content:'';position:absolute;inset:0;background:linear-gradient(#fff3a8,#ffd66380);box-shadow:inset 0 0 0 3px #ffe9a8;transform:scaleY(0);transform-origin:bottom;opacity:0;pointer-events:none;mix-blend-mode:screen}
[data-seg].enche::after{opacity:.75;transform:scaleY(1);transition:transform var(--seg) linear}.ct:has(.enche){border-color:#fff2bf;box-shadow:0 0 18px #ffd663b0}
.ct.nao{border-color:#5d5a4c}.ct.nao .cb{filter:brightness(.5) saturate(.6)}.ct.nao .pc{filter:grayscale(.6) brightness(.6)}
.ct.ja{border-color:#7dffa8;box-shadow:0 0 12px #7dffa880}.ct.ja .cb{filter:brightness(.6)}
.tg{position:absolute;inset:auto 0 0;height:22px;display:grid;place-items:center;font:700 17px/1 Teko,sans-serif;font-style:normal;color:#05230f;background:#7dffa8;padding-top:2px}
.ct.prx{background:#0b2a30;border-color:#0000;box-shadow:none;display:grid;grid-template-rows:auto repeat(3,1fr);gap:4px;padding:2px 5px 3px;text-align:center;font:700 16px/1 Teko,sans-serif;color:#d9e8e4}.prx i{font-style:normal;border-radius:6px;border:2px solid #b88a3a;background:repeating-linear-gradient(45deg,#3b1f4a 0 6px,#4b2a5e 6px 12px);color:#ffd663;font-size:20px;display:grid;place-items:center;padding-top:2px;min-height:0}
.trc{min-height:34px;border:0;border-radius:10px;background:linear-gradient(#24505a,#12323a);box-shadow:inset 0 0 0 2px #ffd66355;color:#fff6de;font:700 17px/1 Teko,sans-serif;cursor:pointer}
.lin2:has(.trc):has(.elv){grid-template-columns:72px 1fr;gap:7px}.lin2:has(.trc):has(.elv) .trc{line-height:.95}.lin2:has(.trc) .elv i{display:none}.lin2:has(.trc) .elv small{font-size:12px!important;letter-spacing:-.1px}.lin2:has(.trc) .elv button{gap:7px;padding-right:8px}
@container (max-height:98px){.ct.dois .cb b{font-size:22px}.ct.dois .cb small{font-size:13px}.cb b{font-size:18px}}
.merc:has(+.lin2>:nth-child(1)){--h:clamp(92px,calc((100dvh - 460px)/2),145px)}.merc:has(+.lin2>:nth-child(2)){--h:clamp(92px,calc((100dvh - 470px)/2),140px)}
@media(orientation:landscape) and (max-height:540px){.merc{gap:6px 5px;--h:calc((100dvh - 128px)/2)!important}.merc:has(+.lin2>:nth-child(1)){--h:calc((100dvh - 172px)/2)!important}.merc:has(+.lin2>:nth-child(2)){--h:calc((100dvh - 176px)/2)!important}.cb b{font-size:17px}.cb b.lg{font-size:15px}.cb small{font-size:10.5px}.pc,.tg{height:19px;font-size:17px}}
/* golpes */
.golpes{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}
.mag.gol{position:relative;grid-template-columns:1fr auto!important;min-height:58px;padding:5px 14px 2px 13px;border-radius:14px;overflow:hidden;color:#fff;border:0;background:radial-gradient(120% 140% at 100% 0,#ffffff52,#0000 55%),linear-gradient(160deg,var(--g1),var(--g2));box-shadow:inset 0 0 0 2px #ffffff40,inset 0 -5px 0 #0000002e,0 4px 10px #0007}
.gol.e0{--g1:#2b9cf5;--g2:#0b4a9e}.gol.e1{--g1:#ff7a2e;--g2:#b02a08}.gol.e2{--g1:#38c7ab;--g2:#0c6c63}.gol.e3{--g1:#d99a35;--g2:#7a4a10}
.gol>*{color:#fff}.gol span{font:700 26px/.9 Teko,sans-serif;text-shadow:0 2px 2px #0005}.gol small{font:600 13px/1.1 Barlow,sans-serif;color:#ffffffd9}.gol b{font:700 44px/.8 Teko,sans-serif;padding-top:5px;text-shadow:0 2px 3px #0007}
.gol small.bem,.gol small.mal{padding:1px 7px;font-weight:700}
.golpes+.extra{margin-top:8px}
@media(max-height:660px) and (orientation:portrait){.golpes{gap:6px;margin-top:6px}.mag.gol{min-height:50px}}
@media(orientation:landscape) and (max-height:540px){.golpes{gap:5px;margin-top:5px}.mag.gol{min-height:44px;padding:4px 9px 1px}.gol span{font-size:21px}.gol small{font-size:11.5px}.gol b{font-size:34px}}
@media(max-width:370px){.cb b.lg{font-size:15.5px}}
.ct:not(.dois) .cb.crs{background:linear-gradient(#0000 46%,#050b12d0 74%,#050b12),var(--a) 50% 6%/118% auto no-repeat,#04080d}.ct:not(.dois) .cb.crs b{font-size:30px;line-height:.74}
</style>'''
i=t.index("</style>");t=t[:i]+CSS+t[i+8:]
open(F,'w').write(t)
