S='/tmp/claude-0/s/806285010649/scratchpad/';t=open(S+'v14_nomes.html').read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)
s('<script src="regras.js"></script>','<script src="regras.js"></script>\n<script src="cena.js"></script>')
s("function arena(){const L=LUGAR[E.luta]","""/* com a placa gráfica: a cena pintada fica no canvas e o SVG vira só um esqueleto invisível, que diz onde está cada um. orb = cristal na pintura (fração da largura e da altura a partir do chão), lar = largura/altura */
const FIG=/*FIG*/{}/*FIG*/;
const CORB=['#5cc4ff','#ff7a2a','#c9fff0','#ffc561'];
function quem(q){const mo=E.mon,m=E[q],outro=mo&&mo.q!==q;if(outro){const i=M.BICHOS.findIndex(b=>b.nome===mo.nome),f=FIG['bicho'+i];return{img:'bicho'+i,f,lado:q==='ele'?1:-1,manto:mo.el,esc:[.72,.86,1][i],id:'mon',cor:COR[mo.el],brilho:0}}
 const i=q==='eu'?0:E.luta+1,ap=q==='ele'&&aposta(),e=ap?ap.e:forte(m);const f=FIG['mago'+i],kj='caj'+(m.arma||0),k=FIG[kj];return{img:'mago'+i,f,caj:f&&k?{img:kj,f:k,pega:k.pega??.42,mao:[(f.mao[0]-.5)*f.lar,f.mao[1],f.ang??-.06,k.tam??.98]}:null,lado:q==='eu'?1:-1,manto:mantoDe(m),esc:1,id:q,cor:m.arma?ARMA[m.arma][2]:e<0?'#e8f4ff':CORB[e],brilho:m.arma?.75+m.nl*.25:e<0?.4:.7}}
function esqueleto(){const L={};for(const q of['eu','ele'])L[q]=quem(q);return L}
const usaGL=()=>window.Cena&&Cena.ok&&FIG.mago0;
// tamanho e lugar de cada um conforme o espaço livre abaixo das barras de vida
function arruma(st,w,h){const s=Math.max(w/400,h/400),topo=app.querySelector('.vida')?92:14,livre=(h-topo)/s,vis=w/s;for(const q of['eu','ele']){const x=st[q],lim=vis*.5/x.f.lar;x.h=Math.min(livre-6,lim,215)*x.esc;const l=x.h*x.f.lar;x.y=251;const dx=Math.max(l*.46,vis*.235);x.x=q==='eu'?200-vis/2+dx:200+vis/2-dx;x.orbe=null;if(x.caj){const[hx,hy,ang,tam]=x.caj.mao,k=x.caj.f,dx=(k.orb[0]-.5)*k.lar*tam,dy=(k.orb[1]-x.caj.pega)*tam,c=Math.cos(ang),z=Math.sin(ang);x.orbe=[x.x+(hx+c*dx-z*dy)*x.h*x.lado,x.y-(hy+z*dx+c*dy)*x.h]}
  const c=$(x.id),o=$('orbe-'+x.id);if(c)for(const[k,v]of[['x',x.x-24],['y',x.y-x.h*.72],['width',48],['height',x.h*.5]])c.setAttribute(k,v);if(o){const p=x.orbe||[x.x-(q==='ele'?1:-1)*l*.3,x.y-x.h*.6];o.setAttribute('cx',p[0]);o.setAttribute('cy',p[1])}}}
function cenaGL(){const a=app.querySelector('.arena');if(!a||!usaGL())return;const st=esqueleto();Cena.poe(a,{luta:E.luta,...st,mede:(w,h)=>arruma(st,w,h)});arruma(st,a.clientWidth,a.clientHeight)}
const imagens=l=>[`fundo${l}.webp`,...['mago0','mago'+(l+1),'bicho0','bicho1','bicho2'].flatMap(n=>[n+'.webp',n+'m.webp']),...[0,...M.CAJADOS].map(c=>`caj${c}.webp`)];
function prepara(l,n=99){if(window.Cena&&FIG.mago0)Cena.prepara(imagens(l).slice(0,n)).then(k=>{if(k&&E.luta===l&&app.querySelector('.arena>svg'))pinta()})}
document.addEventListener('cena',()=>{app.querySelector('.gl')?.remove();if(app.querySelector('.arena>svg'))pinta()});
function arena(){if(usaGL())return `<svg class="osso" viewBox="0 -140 400 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">${Object.values(esqueleto()).map(x=>`<rect id="${x.id}" class="lut" fill="none"/><circle id="orbe-${x.id}" r="9" fill="none"/>`).join('')}</svg>`;const L=LUGAR[E.luta]""")
s("const pinta=()=>{app.querySelector('.arena>svg').outerHTML=arena()}","const pinta=()=>{app.querySelector('.arena>svg').outerHTML=arena();cenaGL()}")
s("ob.setAttribute('fill',COR[e]);ob.setAttribute('r',22);setTimeout(()=>{ob.setAttribute('fill',of);ob.setAttribute('r',or)},1000)","if(!usaGL()){ob.setAttribute('fill',COR[e]);ob.setAttribute('r',22);setTimeout(()=>{ob.setAttribute('fill',of);ob.setAttribute('r',or)},1000)}else Cena.conjura(de)")
s("if($(de)&&de!=='mon')circulo(de,COR[e]);","if($(de)&&de!=='mon'&&!usaGL())circulo(de,COR[e]);window.Cena?.magia(x1,y1,COR[e],.5);")
s("cab.vx=cab.vy=0;","cab.vx=cab.vy=0;window.Cena?.magia(cab.x,cab.y,COR[e],1.5+s*.05);")
s("ok()};f()});cab.n=cab.t}","ok()};f()});cab.n=cab.t;window.Cena?.magia(0,0,COR[e],0)}")
s("toca('b'+e);impacto(e,x,y,d);","toca('b'+e);impacto(e,x,y,d);window.Cena?.golpe($('mon')&&!$(quem)?'':quem==='mon'?(E.mon.q==='eu'?'ele':'eu'):quem,x,y,COR[e],d);")
s("function lutar(l){E={luta:l,","function lutar(l){prepara(l);E={luta:l,")
s("window.claude?.hot?.snapshot","prepara(2);\nwindow.claude?.hot?.snapshot")
s("app.innerHTML=`<div class=\"jogo\" style","window.addEventListener('resize',()=>cenaGL());\napp.innerHTML=`<div class=\"jogo\" style")
# fogo menos estourado
s("Math.min(.55,k*.8))},\n d(p,k)","Math.min(.34,k*.55))},\n d(p,k)");s("const i=k>.72?'#ffe9a8':k>.42?'#ff9a2e':'#d8321a'","const i=k>.82?'#ffc861':k>.45?'#ff7a1f':'#c4260f'")
s("</style>",".arena>.gl{position:absolute;inset:0;width:100%;height:100%}.osso{pointer-events:none}.caj .mag span{font-size:21px;white-space:nowrap}.caj .mag{grid-template-columns:22px 1fr!important;padding-inline:9px 5px}.caj .mag svg{width:20px;height:20px}.carta .p{flex:none;line-height:1.25;padding-block:4px 0}\n</style>")
import json,os
f=S+'fig.json';t=t.replace("/*FIG*/{}/*FIG*/","/*FIG*/"+(open(f).read() if os.path.exists(f) else '{}')+"/*FIG*/")
open('/home/user/duelo/index.html','w').write(t)
c=open('/home/user/duelo/cena.js').read()
if 'est.mede' not in c:
    a="if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}";assert c.count(a)==1
    c=c.replace(a,"if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}if(est.w!==w||est.hh!==h){est.w=w;est.hh=h;est.mede?.(w,h)}");open('/home/user/duelo/cena.js','w').write(c)
