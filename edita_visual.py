D='/home/user/duelo/index.html';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]);return t.replace(a,b)
t=open(S+'v11/index.html').read()
i=t.index("/* partículas: r=onda");j=t.index("/* desenho */");t=t[:i]+open(S+'fx.js').read()+"\n"+t[j:]
i=t.index("const CEU=");j=t.index("const PIP=");t=t[:i]+open(S+'cena.js').read()+t[j:]
# mago: chapéu = elemento do ataque (o do rival, pelo que ele tem lançado); manto = elemento da defesa
t=s(t,"function mago(m,tipo,id){const e=forte(m),","""// em que o rival aposta: o elemento que mais lançou nos últimos seis ataques
const aposta=()=>{const h=(E.hd||[]).slice(-6),q=[0,1,2,3].map(e=>h.filter(x=>x===e).length),n=Math.max(...q);return n>1&&q.filter(x=>x===n).length===1?{e:q.indexOf(n),n,de:h.length}:null};
const mantoDe=m=>M.manto(m===E.ele?{def:m.vd}:m);
function mago(m,tipo,id){const ap=m===E.ele&&aposta(),mt=mantoDe(m),mc=mt<0?'#6a6385':COR[mt],md=mt<0?'#443d5e':ESC[mt],e=ap?ap.e:forte(m),""")
t=s(t,'<g id="${id}" class="lut"><path d="M-84 150q-2-68 42-92l42-12 42 12q44 24 42 92z" fill="${c}"/><path d="M0 46l42 12q44 24 42 92H0z" fill="${d}"/>','<ellipse cy="82" rx="104" ry="16" fill="url(#sombra)"/><g id="${id}" class="lut"><path d="M-84 150q-2-68 42-92l42-12 42 12q44 24 42 92z" fill="${mc}"/><path d="M0 46l42 12q44 24 42 92H0z" fill="${md}"/><path d="M-60 150q2-50 22-74M-34 150q0-40 10-62M36 150q2-40-10-62M62 150q0-48-20-72" stroke="#0004" stroke-width="5" fill="none"/><path d="M-82 142q0-62 42-83" stroke="#fff" stroke-opacity=".45" stroke-width="4" fill="none"/>${mt<0?\'\':`<path d="M-42 58l42 16 42-16" stroke="#ffd663" stroke-width="7" fill="none"/><g transform="translate(-19 66) scale(1.6)" color="#06181e"><circle cx="12" cy="12" r="14" fill="#ffd663"/>${IC[mt].replace("<svg",\'<svg width="24" height="24"\')}</g>`}')
t=s(t,'<circle id="orbe-${id}"','<circle cx="72" cy="${alt-14}" r="42" fill="url(#lz)"/><circle id="orbe-${id}"')
# apostas do rival
t=s(t,"lutar(l){E={luta:l,","lutar(l){E={luta:l,hd:[],")
t=s(t,"$('cd').innerHTML=cris(E.ele);","$('cd').innerHTML=cris(E.ele);{const h=(E.hd||[]).slice(-6);$('ap').innerHTML=h.length?`<small>ataques dele</small><div>${h.map((e,i)=>`<i class=\"b${e} ${i===h.length-1?'ult':''}\">${IC[e]}</i>`).join('')}</div>`:''}")
t=s(t,'<div id="est"></div></div><div class="mesa">','<div id="ap" aria-label="Últimos ataques dele"></div><div id="est"></div></div><div class="mesa">')
t=s(t,"E.vez=i;colunas();toca('toque');await T(480);","E.vez=i;if(b<4){const an=aposta()?.e;E.hd.push(b);if(aposta()?.e!==an)pinta()}colunas();vidas();toca('toque');await T(480);")
t=s(t,"else msg('O número é o seu dano, se vencer a magia dele. Se nenhuma vencer, os dois levam metade.')","else{const p=aposta();msg(p?`<b style=\"color:${COR[p.e]}\">Ele está apostando em ${M.NOME[p.e]}</b>${p.n} dos últimos ${p.de} ataques. ${M.NOME[(p.e+3)%4]} vence ${M.NOME[p.e]}.`:'O número é o seu dano, se vencer a magia dele. Se nenhuma vencer, os dois levam metade.')}")
# etiquetas do manto
t=s(t,"m.queima?`<span class=\"e1\">queima","mantoDe(m)>=0?`<span class=\"e${mantoDe(m)}\">manto de ${M.NOME[mantoDe(m)]}</span>`:'',m.queima?`<span class=\"e1\">queima")
t=s(t,"t==='atk'?'no ataque':'na defesa'","t==='atk'?'no ataque':'no manto'")
t=s(t,"<span>Defesa<small>protege</small></span>","<span>Manto<small>absorve</small></span>")
t=s(t,"`<b>Onde encaixar?</b>Ataque aumenta seu dano. Defesa protege você.`","(p=>`<b>Ataque ou manto?</b>${p?`Ele aposta em ${M.NOME[p.e]}. Um manto de ${M.NOME[p.e]} enfraquece esses golpes e vira carga.`:'O manto enfraquece os golpes daquele elemento, e cada um vira uma carga sua.'}`)(aposta())")
t=s(t,"go(s?'Ataque ou defesa?':'Lutar',!s)","go(s?'Encaixe os cristais':'Lutar',!s)")
t=s(t,"`<b>${titulo(m)}</b>${n<2?","M.manto(m)>=0?`<b class=\"e${M.manto(m)}\">Seu manto é de ${M.NOME[M.manto(m)]}</b>Golpe de ${M.NOME[M.manto(m)]} tira ${m.def[M.manto(m)]} a menos e vira uma carga sua.`:`<b>${titulo(m)}</b>${n<2?")
t=s(t,"${eu?'A defesa dele':'Sua defesa'} segurou","${eu?'O manto dele':'Seu manto'} segurou")
t=s(t,"`ignora a defesa dele; +${M.DUELD} de dano`","`ignora o manto dele; +${M.DUELD} de dano`")
t=s(t,".replace('dele','sua')}.`",".replace('dele','seu')}.`")
t=s(t,"Cristais vão no ataque ou na defesa e acumulam.","Cristais vão no ataque ou no manto. O manto enfraquece golpes do elemento dele, e cada um vira carga.")
t=s(t,"põem os cristais no ataque ou na defesa","põem os cristais no ataque ou no manto, que absorve um elemento,")
t=s(t,"/* montagem: cristais no ataque ou na defesa */","/* montagem: cristais no ataque ou no manto */")
# absorver
i=t.index("  {const x=r.ele+r.volta.ele,y=r.eu+r.volta.eu,d=danos(x,y);")
t=t[:i]+"""  for(const[q,e]of[['eu',b],['ele',a]])if(r.abs[q]){const[x,y]=ponto(q),[ox,oy]=ponto('orbe-'+q);msg(`<b style="color:${COR[e]}">${q==='eu'?'Seu manto absorveu':'O manto dele absorveu'} o golpe</b>${q==='eu'?'Você ganhou':'Ele ganhou'} uma carga: dado ${v}.`);toca('bom');if(!calmo){circulo(q,COR[e]);for(let k=0;k<24;k++){const g=R(0,6.283),z=R(60,95);poe({k:'s',x:x+Math.cos(g)*z,y:y+Math.sin(g)*z,vx:-Math.cos(g)*z/16,vy:-Math.sin(g)*z/16,c:um(TOM[e]),w:4,n:20})}raioz(x,y,ox,oy,'#ffe45c')}numero(ox,oy-34,'+1 carga','#ffe45c',1);vidas();await T(760)}
"""+t[i:]
t=s(t,"d.length?d:['sem dano']];","[...(d.length?d:['sem dano']),...(r.abs.eu?['+1 carga']:[])]];")
# carga solta com raios
t=s(t,"for(const k of[70,120,170]){onda(x,y,'#ffe45c',k);faisca(x,y,'#ffe45c',22,12)}","for(const k of[70,120,170]){onda(x,y,'#ffe45c',k);faisca(x,y,'#ffe45c',22,12)}if(!calmo){poe({k:'l',x:0,y:0,c:'#ffe45c',f:.35,n:18});for(let k=0;k<6;k++)setTimeout(()=>{const a=R(0,6.283);raioz(x,y,x+Math.cos(a)*R(60,120),y+Math.sin(a)*R(50,100),'#ffe45c')},k*70)}")
t=s(t,"toca('v2');onda(x,y,'#ffe45c',80);faisca(x,y,'#ffe45c',26,6);","toca('v2');onda(x,y,'#ffe45c',80);faisca(x,y,'#ffe45c',26,6);if(!calmo)for(let k=0;k<3;k++)raioz(x+R(-50,50),y-90,x,y,'#ffe45c');")
css="""
.nuvem{animation:nv 60s linear infinite alternate}@keyframes nv{from{transform:translateX(-50px)}to{transform:translateX(70px)}}.fogo{animation:fg .5s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 100%}.fogo+.fogo{animation-duration:.37s}@keyframes fg{from{transform:scale(1,1)}to{transform:scale(.86,1.16)}}
#ap{position:absolute;right:66px;top:113px;z-index:3;text-align:right}#ap small{display:block;font:700 15px/1 Teko,sans-serif;color:#fff;text-shadow:0 1px 3px #000}#ap div{display:flex;gap:2px;justify-content:flex-end}#ap i{width:17px;height:17px;border-radius:50%;display:grid;place-items:center;color:#06181e;box-shadow:0 0 0 1px #06181e}#ap i svg{width:11px;height:11px}#ap i.ult{box-shadow:0 0 0 2px #fff}
.arena{box-shadow:inset 0 -26px 30px -18px #000a}.mesa{border-top:5px solid #c99442;background:radial-gradient(ellipse at 50% -10%,#2f7f74 0,#14504a 45%,#09292c 100%);box-shadow:0 -2px 0 #5a3514,inset 0 3px 0 #0006,inset 0 18px 26px -14px #000a}.pe{background:linear-gradient(#0b2329,#040f13)}
.go,.go2{background:linear-gradient(#fff6de,#eccf8d);box-shadow:inset 0 2px 0 #fff,inset 0 -5px 0 #b9853a,0 3px 0 #0007}.go:disabled{background:#1b3a41;box-shadow:inset 0 0 0 2px #ffffff14}.go:not(:disabled):active,.mag:not(:disabled):active,.enc:not(:disabled):active{transform:translateY(2px)}
.mag{background-image:linear-gradient(#ffffff59,#ffffff00 46%,#00000030);box-shadow:inset 0 2px 0 #ffffff80,inset 0 -4px 0 #00000038,0 3px 0 #0005}.selo{background-image:linear-gradient(#ffffff59,#ffffff00 60%);box-shadow:inset 0 -2px 0 #0003}
.carta{border-color:#d3a04c;box-shadow:inset 0 0 0 2px #0004,0 6px 0 #0006}.carta button.m{background-image:radial-gradient(circle at 50% 28%,#ffffff8c,#ffffff00 58%),linear-gradient(#ffffff00 55%,#0000002e)}.carta .p{background:linear-gradient(#143038,#051317)}.enc{background-image:linear-gradient(#ffffff1f,#0000)}.enc.cheio{background-image:linear-gradient(#ffffff59,#0000 60%)}.lugares button:not(.vz){background-image:radial-gradient(circle at 50% 25%,#ffffff80,#fff0 65%);box-shadow:inset 0 -4px 0 #00000030}.fuga button,.niv button{box-shadow:inset 0 2px 0 #ffffff55,inset 0 -5px 0 #00000033}.passos li[aria-current]{background-image:linear-gradient(#fff,#e9d9b0);box-shadow:0 2px 0 #0006}.dado.vez{box-shadow:0 0 18px #ffd66366}.bar{border-radius:6px;box-shadow:0 0 0 2px #06181e}.bar i{background:linear-gradient(#ff8291,#d8243c 55%,#94132a)}
@media(prefers-reduced-motion:reduce){.nuvem,.fogo{animation:none}}
"""
t=s(t,"</style>",css+"</style>")
open(D,'w').write(t)
