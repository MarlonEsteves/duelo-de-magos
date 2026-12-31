# passeio do mapa + doze criaturas novas (n = nova, m = antiga). s:1 na criatura = linhagem nova
import re
D='/home/user/duelo/';t=open(D+'index.html').read();g=open(D+'regras.js').read();c=open(D+'cena.js').read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
def q(a,b,n=1):
    global g;assert g.count(a)==n,(g.count(a),a[:150]);g=g.replace(a,b)
def k(a,b,n=1):
    global c;assert c.count(a)==n,(c.count(a),a[:150]);c=c.replace(a,b)
r("VERP=40","VERP=42")
# passeio
r("function mapa(sel){",r"""function passeioM(r,alvo){const f=app.querySelector('.mapa .ficha'),h=f.innerHTML,alt=f.offsetHeight,fim=()=>{if(!r.isConnected||r.pas)return;r.pas=1;f.style.height='';f.innerHTML=h;r.scrollTop=alvo()};
 f.style.height=alt+'px';f.innerHTML='<div><b>A maldição está se espalhando</b><p>Você vai libertar um lugar de cada vez: primeiro as vilas, depois as cidades, até os grandes reinos.</p></div><button class="go" data-pas style="width:100%">Pular</button>';f.querySelector('[data-pas]').onclick=e=>{e.stopPropagation();toca('toque');fim()};
 for(const n of['pointerdown','wheel'])r.addEventListener(n,fim,{once:true,passive:true});let t0=0;const D=17000,anda=t=>{if(!r.isConnected||r.pas)return;t0=t0||t+900;const z=Math.max(0,Math.min(1,(t-t0)/D)),e=z*.6+z*z*(3-2*z)*.4;r.scrollTop=alvo()*e;if(z<1)requestAnimationFrame(anda);else setTimeout(fim,700)};r.scrollTop=0;requestAnimationFrame(anda)}
function mapa(sel){""")
r("v();app.querySelector('.terra img').addEventListener('load',v,{once:true});","v();app.querySelector('.terra img').addEventListener('load',()=>{if(r.pas!==0)v()},{once:true});let pv0=1;try{pv0=localStorage.getItem('duelo-viagem')}catch{}if(!pv0&&sel==null&&an==null&&H.f>=GV&&!calmo){try{localStorage.setItem('duelo-viagem',1)}catch{}r.pas=0;passeioM(r,()=>b.offsetTop-r.clientHeight*.45)}")
# nomes e figuras
r("const CRIA=[['Sereia','Salamandra','Harpia','Basilisco'],['Hidra','Quimera','Grifo','Minotauro'],['Kraken','Fênix','Tifão','Behemoth']];","const CRIA=[['Sereia','Salamandra','Harpia','Basilisco'],['Hidra','Quimera','Grifo','Minotauro'],['Kraken','Fênix','Tifão','Behemoth']],CRIN=[['Tarasca','Escaravelho','Pégaso','Troll'],['Yeti','Cérbero','Mantícora','Ciclope'],['Leviatã','Ifrit','Roca','Golem']],nomeC=(i,el,s)=>(s?CRIN:CRIA)[i][el],kF=(el,i,s)=>s&&!el&&i?i>1?'n04':'n05':(s?'n':'m')+el+i,vB=(el,i)=>M.vb?.[el*3+i]||0;")
r("CRIA[mo.nivel-1][mo.el0??mo.el]","nomeC(mo.nivel-1,mo.el0??mo.el,mo.s)")
r("CRIA[M.formaG(g)][g.el],figG=g=>g.c==='drag'?'drg'+g.el:'m'+g.el+M.formaG(g)","nomeC(M.formaG(g),g.el,g.s),figG=g=>g.c==='drag'?'drg'+g.el:kF(g.el,M.formaG(g),g.s)")
r("nomeG({c:mo.rei,el:mo.el,f:mo.f})","nomeG({c:mo.rei,el:mo.el,f:mo.f,s:mo.s})")
r("${CRIA[g.f+1][g.el]}","${nomeC(g.f+1,g.el,g.s)}",2)
r("'drg'+mo.el:'m'+mo.el+(mo.nivel-1),traz","'drg'+mo.el:kF(mo.el,mo.nivel-1,mo.s),traz")
r("FIG['m'+e+i]?arq('m'+e+i):[]","arq(kF(e,i,vB(e,i)))")
r("arq=nb=>[nb+'.webp',nb+'m.webp']","arq=nb=>nb[0]==='n'?[nb+'.webp']:[nb+'.webp',nb+'m.webp']")
r("nb='m'+(mo.el0??mo.el)+i,f=FIG[nb]","nb=kF(mo.el0??mo.el,i,mo.s),f=FIG[nb]")
r("const tresB=el=>M.BICHOS.map((b,i)=>FIG['m'+el+i]?`<img class=\"mb\" src=\"arte/m${el}${i}.webp\"","const tresB=el=>M.BICHOS.map((b,i)=>FIG[kF(el,i,vB(el,i))]?`<img class=\"mb\" src=\"arte/${kF(el,i,vB(el,i))}.webp\"")
i=t.index("async function escolheNivel");
a=re.findall(r"arq\('m'\+e\+i\)",t);print('sobras arq',len(a))
r("arq('m'+e+i)","arq(kF(e,i,vB(e,i)))",len(a))
r("luta:0,hd:[],rod:0,final:false","luta:0,hd:[],rod:0,final:false",1)
r("async function abreArena(o){","async function abreArena(o){M.vb=o.tut||o.solo||o.boss||o.inv?null:Array.from({length:12},(_,i)=>o.pv?misto(o.pv.s+'bicho'+i)%97%2:Math.random()<.5?1:0);")
# caçadas
for n,s in(('Floresta','1,1,0'),('Planície','1,0,1'),('Colinas','0,0,1'),('Penhasco','0,1,0'),('Templo','1,1,1'),('Geleira','1,1,1'),('Mina','0,0,1'),('Salão de Cristal','0,1,1')):
    m=re.search(r"nome:'"+n+r"',el:\[[\d,]+\]",t);assert m;t=t[:m.end()]+f",s:[{s}]"+t[m.end():]
r("M.feraJ(pJ(f),0,f.el[0]),{q:'eu',c:0}","M.feraJ(pJ(f),0,f.el[0]),{q:'eu',c:0,s:f.s?.[0]||0}")
r("M.feraJ(pJ(f),c,f.el[c]),{q:'eu',c}","M.feraJ(pJ(f),c,f.el[c]),{q:'eu',c,s:f.s?.[c]||0}")
r("`m${f.el[2]}2.webp`","`${kF(f.el[2],2,f.s?.[2])}.webp`")
r("Área de caça. Três criaturas, uma mais forte que a outra${f.el.every(e=>e===f.el[0])?`, todas de ${M.NOME[f.el[0]]}`:', cada uma de um elemento'}.","Área de caça. ${[0,1,2].map(c=>nomeC(c,f.el[c],f.s?.[c])).join(', ').replace(/, ([^,]*)$/,' e $1')}, da criatura mais fraca à mais forte${f.el.every(e=>e===f.el[0])?`, todas de ${M.NOME[f.el[0]]}`:', cada uma de um elemento'}.")
m=re.findall(r"arte/m\$\{e\}\$\{c\}\.webp",t);assert len(m)==1;r("arte/m${e}${c}.webp","arte/${kF(e,c,f.s?.[c])}.webp")
# boca e asas de cada uma
r("m32:[.35,.6]};","m32:[.35,.6],"+open('n_saida.txt').read().strip()+"};")
r("m32:[[0,1.1],[430,-1]]};","m32:[[0,1.1],[430,-1]],n20:[[0,1],[300,-.9],[620,.4]],n21:[[0,1],[270,-.7],[520,.5]],n22:[[0,1],[480,-.8],[900,.4]],n12:[[0,1],[400,-.8]],n30:[[330,1.1],[600,-1.3]],n31:[[330,1.1],[600,-1.3]],n32:[[0,1.1],[430,-1]],n05:[[0,1.1],[430,-1]]};")
r("await(k=>Ef.ok?MAGO[k]:ataque(k))","await(k=>Ef.ok||k==='n05'?MAGO[k]:ataque(k))")
# Yeti: o sopro de gelo só sai na hora do ataque
r(" // Kraken: quatro poças se abrem",""" // Yeti: enche o peito e sopra gelo: névoa fria, estilhaços e geada em quem leva
 async n05(a){toca('m31',Xm(a));await prep(a,360,1.4);toca('sopro',Xm(a),.8,1.35);toca('v2',Xm(a),.7);bate(a,140,1.2);const an=Math.atan2(a.y2-a.y1,a.x2-a.x1),d=Math.hypot(a.x2-a.x1,a.y2-a.y1),
  caco=(t0,w,f)=>poe({k:'x',x:0,y:0,n:t0,fn(p,k){const u=1-k,l=f*(.15+.85*u)*d*.2,x=a.x1+Math.cos(an)*d*1.04*u-Math.sin(an)*l,y=a.y1+Math.sin(an)*d*1.04*u+Math.cos(an)*l;ctx.save();soArena();ctx.translate(x,y);ctx.rotate(an+f*.25);ctx.globalAlpha=Math.min(1,u*6);const g=ctx.createLinearGradient(-w,0,w*.7,0);g.addColorStop(0,'#5fb9ec');g.addColorStop(.6,'#cdf3ff');g.addColorStop(1,'#ffffff');ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(w*.7,0);ctx.lineTo(0,-w*.24);ctx.lineTo(-w,0);ctx.lineTo(0,w*.24);ctx.closePath();ctx.fill();ctx.strokeStyle='#2a7fc2';ctx.lineWidth=1.4;ctx.stroke();ctx.fillStyle='#ffffffb0';ctx.beginPath();ctx.moveTo(w*.7,0);ctx.lineTo(0,-w*.24);ctx.lineTo(-w,0);ctx.fill();ctx.restore()}});
  let c=0;await anda(820,k=>{const z=Math.min(1,k*2.4);for(let i=0;i<4;i++){const s=R(.8,1.15)*d/20,q=an+R(-.13,.13);P.push({k:'x',x:a.x1,y:a.y1,vx:Math.cos(q)*s,vy:Math.sin(q)*s,g:0,t:0,n:21,fn(p,m){const u=1-m;modo(1);luz('#bfeaff',p.x,p.y,11+u*42,.36*Math.min(1,u*5)*Math.min(1,m*3));modo(0)}})}if(k>c){c+=.045;for(const _ of[0,1])caco(R(15,22),R(15,27),R(-1,1))}vai();corpo(a.m,a.dx*.1+R(-1.5,1.5),0,1.1);Cena.magia(a.x1+(a.x2-a.x1)*z,a.y1+(a.y2-a.y1)*z,'#bfeaff',2.6)});
  Cena.magia(0,0,COR[0],0);toca('refl',Xa(a),.8,1.3);faisca(a.x2,a.y2,'#dff7ff',30,8);onda(a.x2,a.y2,'#bfeaff',110);volta(a)},
 // Kraken: quatro poças se abrem""")
r("LENTO={m32:.8,","LENTO={n32:.75,n31:.85,n04:.85,n22:.9,m32:.8,");r("PESO={m02:.6,","PESO={n32:.5,n10:.4,n04:.6,m02:.6,")
r("{m20:1,m21:1,m12:1,m22:1,m02:2}","{m20:1,m21:1,m12:1,m22:1,m02:2,n20:1,n21:1,n22:1}")
r("const RIG={\n","const RIG={\n"+open('n_rig.txt').read())
r("const k=figM(mo),[bx,by]=SAIDA[k]","const k=figM(mo),[bx,by]=SAIDA[k]")
r("['m01','m11','m22','m32'][el]:'m'+el+(mo.nivel-1))(a)","['m01','m11','m22','m32'][el]:{n04:'m01',n05:usaGL()?'n05':'m01',n12:'m10',n30:'m31'}[figM(mo)]||'m'+el+(mo.nivel-1))(a)")
# regras
q("(o?.c==='fera'&&[0,1,2,3,4,5].includes(o.q)?{q:o.q}:{})","(o?.c==='fera'&&[0,1,2,3,4,5].includes(o.q)?{q:o.q}:{}),...(o?.c==='fera'&&o.s===1?{s:1}:{})")
q("j.dom.push({c:'fera',el:m.el,f:Math.max(0,Math.min(2,m.c|0)),v:0,a:0,d:0})","j.dom.push({c:'fera',el:m.el,f:Math.max(0,Math.min(2,m.c|0)),v:0,a:0,d:0,...(m.s?{s:1}:{})})")
q("h:0,f:g.f,def:this.defG(g),rei:g.c}","h:0,f:g.f,def:this.defG(g),rei:g.c,s:g.s||0}")
q("el,el0:el,dono:true,","el,el0:el,s:this.vb?.[el*3+k]||0,dono:true,")
# a figura nova não precisa de arquivo de máscara: o contorno e o relevo saem da própria pintura
k("const carrega=n=>","""const masc=i=>{const W=i.width>>1,H=i.height>>1,cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0,W,H);const im=x.getImageData(0,0,W,H),p=im.data,N=W*H,A=new Float32Array(N),B=new Float32Array(N);for(let k=0;k<N;k++)A[k]=p[k*4+3];
 const bor=(s,R)=>{const o=new Float32Array(N),m=2*R+1;for(let y=0;y<H;y++){let z=0;for(let q=-R;q<=R;q++)z+=q>=0&&q<W?s[y*W+q]:0;for(let q=0;q<W;q++){o[y*W+q]=z/m;z+=(q+R+1<W?s[y*W+q+R+1]:0)-(q-R>=0?s[y*W+q-R]:0)}}const f=new Float32Array(N);for(let q=0;q<W;q++){let z=0;for(let y=-R;y<=R;y++)z+=y>=0&&y<H?o[y*W+q]:0;for(let y=0;y<H;y++){f[y*W+q]=z/m;z+=(y+R+1<H?o[(y+R+1)*W+q]:0)-(y-R>=0?o[(y-R)*W+q]:0)}}return f};
 for(const[R,w]of[[4,.2],[10,.3],[21,.5]]){const f=bor(bor(A,R),R);for(let k=0;k<N;k++)B[k]+=f[k]*w}
 for(let k=0;k<N;k++){const a=A[k]/255,l=p[k*4]*.3+p[k*4+1]*.59+p[k*4+2]*.11;p[k*4]=0;p[k*4+1]=B[k]*a;p[k*4+2]=l;p[k*4+3]=A[k]}return im};
const carrega=n=>""")
k("gl.UNSIGNED_BYTE,i);gl.generateMipmap","gl.UNSIGNED_BYTE,/^n\\d\\dm/.test(n)?masc(i):i);gl.generateMipmap")
k("i.src='arte/'+n+(v?'?v='+v:'')}","i.src='arte/'+n.replace(/^(n\\d\\d)m/,'$1')+(v?'?v='+v:'')}")
for a,b in((D+'index.html',t),(D+'regras.js',g),(D+'cena.js',c)):open(a,'w').write(b)
