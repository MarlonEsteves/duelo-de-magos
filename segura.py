# loja: segurar o dedo até encher para comprar. Toque rápido não compra. Roda por último
p='/home/user/duelo/index.html';t=open(p).read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
s("app.addEventListener('click',ev=>{const b=ev.target.closest('button');if(!b||b.disabled)return;","""// comprar na loja é segurar: o botão enche e só então a compra vale. Soltar antes ou sair do botão cancela
let segura=null,feito=false;const SEG=700,larga=()=>{if(!segura)return;clearTimeout(segura.t);segura.b.classList.remove('enche');segura=null};
app.addEventListener('pointerdown',ev=>{const b=ev.target.closest('.prat [data-p^=l]');larga();feito=false;if(!b||b.disabled||!toque||!ev.isPrimary||ev.button)return;b.style.setProperty('--seg',SEG+'ms');void b.offsetWidth;b.classList.add('enche');segura={b,id:ev.pointerId,t:setTimeout(()=>{larga();if(b.isConnected&&!b.disabled&&toque){const f=toque;toque=null;feito=true;f(b.dataset.p)}},SEG)}});
addEventListener('pointermove',ev=>{if(!segura||ev.pointerId!==segura.id)return;const r=segura.b.getBoundingClientRect(),m=14;if(ev.clientX<r.left-m||ev.clientX>r.right+m||ev.clientY<r.top-m||ev.clientY>r.bottom+m)larga()});
for(const n of['pointerup','pointercancel','blur'])addEventListener(n,larga);
app.addEventListener('contextmenu',ev=>{if(ev.target.closest('.prat'))ev.preventDefault()});
app.addEventListener('click',ev=>{const b=ev.target.closest('button');if(!b||b.disabled)return;if(feito&&ev.detail){feito=false;return}if(ev.detail&&b.matches('.prat [data-p^=l]')){msg('<b>Segure para comprar</b>Soltar antes cancela.');return}""")
s("A loja embaixo sempre tem","Para comprar na loja embaixo, segure o dedo no item até encher. Ela sempre tem")
s("</style>",""".prat [data-p^=l]{position:relative;overflow:hidden;touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}.prat [data-p^=l]::after{content:'';position:absolute;inset:0;background:#ffd66399;box-shadow:inset 0 0 0 3px #ffe9a8;border-radius:inherit;transform:scaleY(0);transform-origin:bottom;opacity:0;pointer-events:none}.prat .enche::after{opacity:1;transform:scaleY(1);transition:transform var(--seg) linear}</style>""")
open(p,'w').write(t)
