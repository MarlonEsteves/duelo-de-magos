# oitavo cajado (Oculto), música do reino e abertura viva. Roda por último
D='/home/user/duelo/';t=open(D+'index.html').read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:160]);t=t.replace(a,b)
s("'#ff7a3d','b9']};","'#ff7a3d','b9'],oculto:['Oculto',v=>`oculta seu elemento; +${v} de dano`,'#c3d0e6','b6']};")
s("furia:v=>`+1 a cada ${v}%`};","furia:v=>`+1 a cada ${v}%`,oculto:v=>`+${v} de dano`};")
# o que se vê do rival quando ele usa o Oculto: nem elemento, nem manto, nem título, nem cristais
s("const aposta=()=>{const e=forte(E.ele);","const ocultaM=m=>m.arma==='oculto'&&m!==E.eu,aposta=()=>{if(ocultaM(E.ele))return null;const e=forte(E.ele);")
s("const mantoDe=m=>M.manto(m);","const mantoDe=m=>ocultaM(m)?-1:M.manto(m);")
s("e=ap?ap.e:forte(m);","e=m.arma==='oculto'?-1:ap?ap.e:forte(m);")
s("aura:e<0?0:","aura:m.arma==='oculto'?.62:e<0?0:")
s("[Math.max(...m[eu?'nv':'vn'])>1&&titulo","[!ocultaM(m)&&Math.max(...m[eu?'nv':'vn'])>1&&titulo")
s("${v?M.forca(m,e):m.va[e]===null?'?'","${v?M.forca(m,e):m.va[e]===null||ocultaM(m)?'?'")
s("else{const p=aposta();msg(p?","else{const p=aposta();msg(ocultaM(E.ele)?'<b>O cajado dele esconde o elemento</b>Repare no que ele lança e tente adivinhar.':p?")
s("poder(B.arma).replace('dele','seu')","poder(B.arma).replace('dele','seu').replace('seu elemento','o elemento dele')")
s("poder(B.arma,B.nl).replace('dele','seu')","poder(B.arma,B.nl).replace('dele','seu').replace('seu elemento','o elemento dele')")
# música
s("const pintaSom=()=>{app.querySelector('.som').innerHTML=","const pintaSom=()=>{for(const b of app.querySelectorAll('.som'))b.innerHTML=")
s("const NIV={fundo:50,efeito:80};","const NIV={fundo:50,efeito:80,musica:60};")
s("addEventListener('pointerdown',ligaSom);","""// música do reino: nos menus, na história e no mapa. Em aula e luta ela some aos poucos
let tema=null,querTema=false;const vTema=()=>som&&querTema?.75*(NIV.musica/100)**1.5:0;
function musica(q){if(q!=null)querTema=q;if(!mesa)return;const n=ac.currentTime;if(tema?.g){tema.g.gain.cancelScheduledValues(n);tema.g.gain.setTargetAtTime(vTema(),n,q==null?.05:.7);return}
 if(tema||!querTema||!som)return;tema={};fetch('som/reino.mp3').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(b=>new Promise((s,f)=>ac.decodeAudioData(b,s,f))).then(b=>{const s=ac.createBufferSource(),g=ac.createGain();s.buffer=b;s.loop=true;s.loopStart=.1;s.loopEnd=Math.min(b.duration-.02,.1+LACO);g.gain.value=0;s.connect(g);g.connect(ac.destination);s.start(0,.1);tema={g};musica()}).catch(()=>{setTimeout(()=>{tema=null},8000)})}
addEventListener('pointerdown',ligaSom);addEventListener('click',()=>musica());""")
s("${L('fundo','Cenário','vento e noite ao fundo')}","${L('musica','Música','nos menus, na história e no mapa')}${L('fundo','Cenário','vento e noite ao fundo')}")
s("ligaSom();if(fundoSom)fundoSom.gain.value=vFundo();","ligaSom();musica();if(fundoSom)fundoSom.gain.value=vFundo();",2)
# som dos botões da abertura e do mapa
s("if(d.bag||d.fecha||d.a==='som'||d.slot)n='abrir';","if(d.bag||d.fecha||d.a==='som'||d.slot)n='abrir';else if(d.no!==undefined)n='abrir';else if(d.conto||d.fase!==undefined)n='firme';else if(d.r)n='engasta';")
s("LACO","87.2727")
css=""".tela canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .5s}.tela canvas.on{opacity:1}.tela>img{animation:none!important}
.dito p span{display:inline;opacity:0;animation:frase .9s both}@keyframes frase{to{opacity:1}}
.lado2{display:flex;gap:10px}.lado2 .leve{flex:1;margin:0}
.topo .som{position:static;transform:none;margin:0 auto 0 8px}
.pula,.conto .sm{position:absolute;z-index:3;top:calc(10px + env(safe-area-inset-top));min-height:44px;min-width:44px;border:0;border-radius:22px;background:#04121a99;color:#fff;font-size:16px;font-weight:600;text-decoration:none;padding:0 16px}.pula{right:12px}.conto .sm{left:12px;padding:0 10px;transform:none;width:44px;border-radius:50%}.conto .sm svg{width:24px;height:24px}.conto{position:relative}
@media (prefers-reduced-motion:reduce){.dito p span{animation:none;opacity:1}}
"""
i=t.rindex("</style>");t=t[:i]+css+t[i:]
open(D+'index.html','w').write(t)
