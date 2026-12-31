# dragões elementais: pinturas próprias, e nas lutas contra os anciões eles entram no lugar das criaturas comuns
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t
    c=t.count(a);assert c==n,(c,a[:90]);t=t.replace(a,b)
# an = porte do dragão (0 jovem, 1 adulto, 2 antigo) quando ele substitui a criatura daquele nível
r("figM=mo=>mo.boss!=null?'bs'+mo.boss:mo.rei==='drag'?'drg'+mo.el:","PORD=['jovem','adulto','antigo'],ancF=()=>E?.fs!=null&&!E.tut&&FASES[E.fs]?.t==='mestre',ehDrg=mo=>mo.rei==='drag'||mo.an!=null,figE=(el,i)=>ancF()?'drg'+el:kF(el,i,vB(el,i)),monE=(k,el)=>Object.assign(M.monstro(k,el,E.rod),ancF()?{an:k}:{}),\n figM=mo=>mo.boss!=null?'bs'+mo.boss:ehDrg(mo)?'drg'+(mo.el0??mo.el):")
r("arq(kF(e,i,vB(e,i)))","arq(figE(e,i))",2)
r("tresB=el=>M.BICHOS.map((b,i)=>FIG[kF(el,i,vB(el,i))]?`<img class=\"mb\" src=\"arte/${kF(el,i,vB(el,i))}.webp\"","tresB=el=>M.BICHOS.map((b,i)=>FIG[figE(el,i)]?`<img class=\"mb${ancF()?' pd'+i:''}\" src=\"arte/${figE(el,i)}.webp\"")
r("nomeMon=mo=>mo.boss!=null?BOSS.find(b=>b.el===mo.boss).nome:","nomeMon=mo=>mo.boss!=null?BOSS.find(b=>b.el===mo.boss).nome:mo.an!=null?`Dragão ${PORD[mo.an]} de ${M.NOME[mo.el0??mo.el]}`:")
r("const mo=M.monstro(i,el,E.rod);return `<button","const mo=monE(i,el);return `<button")
r("`Enfrentar ${CRIA[k][el]}`","`Enfrentar ${ancF()?'dragão '+PORD[k]:CRIA[k][el]}`")
r("[M.monstro(await escolheNivel(e1),e1,E.rod),null]","[monE(await escolheNivel(e1),e1),null]")
r("par[1]=M.monstro(PV?Math.min(2,de4(o.k)):M.nivel(E.ele,e2,E.rod,riv().n),e2,E.rod)","par[1]=monE(PV?Math.min(2,de4(o.k)):M.nivel(E.ele,e2,E.rod,riv().n),e2)")
# cena: juntas, boca e tamanho de cada dragão
r("if(mo.rei==='drag'){const d=DRA.celestial,n='drg'+mo.el;return{img:n,rig:d.rig,","if(ehDrg(mo)){const n=figM(mo);return{img:n,rig:RIGD[n],")
r("rig:RIGD[n],peso:.6,lento:.85,f:FIG[n],lado:q==='ele'?1:-1,manto:-3,","rig:RIGD[n],peso:.6,lento:.85,f:FIG[n],pt:PTD[mo.el],lado:q==='ele'?1:-1,manto:mo.el===1?-6:-3,")
r("esc:1.2*tamG(E.inv?.gd[E.naF]||{v:9,a:9})","esc:mo.an!=null?[.98,1.1,1.24][mo.an]:1.2*tamG(E.inv?.gd[E.naF]||{v:9,a:9})")
r("if(usaGL()&&(mo.rei==='drag'||","if(usaGL()&&(ehDrg(mo)||")
r("SAIDA={","SAIDA={drg0:[.13,.46],drg1:[.13,.46],drg2:[.13,.46],drg3:[.13,.46],")
r("mo.rei==='drag'?ASA.m22:ASA[k]","ehDrg(mo)?ASA.m22:ASA[k]")
r("(mo.rei==='drag'?['m01','m11','m22','m32'][el]","(ehDrg(mo)?['m01','m11','m22','m32'][el]")
r("function quem(q){","const PTD=(()=>{const J={ombro:[.527,.568],punho:[.672,.897],ombroT:[.335,.70],punhoT:[.08,.913],queixo:[.2315,.514],nuca:[.318,.56],pesc:[.442,.51],rabo:[.836,.314],rabo2:[1.08,.314],peito:[.49,.43]};return[0,1,2,3].map(e=>({img:'drg'+e+'p',J,fecha:.54,fogo:e===1}))})();\nconst RIGD=Object.fromEntries([0,1,2,3].map(e=>['drg'+e,[[.325,.56,.055,.49,.17,.05,1,0,1],[.43,.57,.95,.92,.3,.08,1.2,.25,2,1],[.29,.7,.055,.93,.19,-.09,1.2,0,2],[.65,.29,.87,.46,.14,.07,1.1,1.5]]]));\nfunction quem(q){")
# biblioteca: página dos elementais
r("mons:{t:'Monstros',i:'m11',c:'#6b3a1a',g:0,p:[","mons:{t:'Monstros',i:'m11',c:'#6b3a1a',g:0,p:[['Dragões elementais',`<div class=\"gdr\">${[0,1,2,3].map(e=>`<span><img src=\"arte/drg${e}.webp\" alt=\"\"><b>${M.NOME[e]}</b></span>`).join('')}</div><p>Nas lutas contra os anciões, as criaturas comuns não aparecem. Quem vem são os dragões elementais: jovem, adulto ou antigo.</p><p>Na rodada ${M.RDRAG} chega o Celestial ou o Abissal, por sorteio.</p>`],")
i=t.index("['Dragões elementais',");j=t.index("['No duelo',",i);pg=t[i:j];t=t[:i]+t[j:]
k=t.index("roupas de mago.</p>']",j-len(pg))+len("roupas de mago.</p>']");t=t[:k]+","+pg.rstrip(',')+t[k:]
# voz de cada dragão: ruge quando chega e quando ataca
r("'m30','m31','m32','raio'","'m30','m31','m32','dr0','dr1','dr2','dr3','raio'")
r("const k=/^m\\d\\d$/.test(n)?","const k=/^dr\\d$/.test(n)?'rugido':/^m\\d\\d$/.test(n)?")
r("VOL={","VOL={dr0:.62,dr1:.62,dr2:.55,dr3:.66,")
for m in('m01','m11','m22','m32'):r(f"toca('{m}',Xm(a))",f"toca(a.voz||'{m}',Xm(a))")
r("a.altM*(FIG[k]?.lar||1)*L;","a.altM*(FIG[k]?.lar||1)*L;if(ehDrg(mo))a.voz='dr'+el;")
r("toca('b'+el);parte(el,x,y,10,50);","if(ehDrg(mo)&&usaGL()){toca('dr'+(mo.el0??el),naTela(x));Cena.monstro(1,1);setTimeout(()=>E?.mon===mo&&Cena.monstro(null,-.7),420);setTimeout(()=>E?.mon===mo&&Cena.monstro(0,0),1100);vivoD(mo)}else toca('b'+el);parte(el,x,y,10,50);")
# vida em volta do dragão: água que pinga, brasas que sobem, vento que corre, pó e pedrinhas que caem. Poucas de cada vez
r("// onde fica a boca do dragão na tela","""let vdT=0;const vivoD=mo=>{clearInterval(vdT);if(calmo||!ctx)return;const el=mo.el0??mo.el;let n=0;vdT=setInterval(()=>{const e=$('mon');if(E?.mon!==mo||!e)return clearInterval(vdT);if(document.hidden||P.length>90)return;n++;
 const r=e.getBoundingClientRect(),a=app.getBoundingClientRect(),h=r.height*2,pe=Math.min(r.bottom-a.top+r.height*.5,fimDaArena()-3),w=h*(FIG['drg'+el]?.lar||1),cx=r.left+r.width/2-a.left,s=h/210,L=mo.q==='eu'?1:-1,X=f=>cx+(f-.5)*w*L,Y=f=>pe-f*h;
 if(el===0){const f=um([.12,.2,.52,.8,.9]),x=X(f+R(-.03,.03)),y=Y(f<.3?.3:f<.6?.38:.3),t=Math.sqrt(2*Math.max(4,pe-y)/.22);poe({k:'x',x,y,g:.22,vx:0,vy:0,n:t,fn(p){ctx.globalAlpha=.85;ctx.fillStyle='#9fe6ff';ctx.beginPath();ctx.ellipse(p.x,p.y,1.5*s,2.8*s,0,0,7);ctx.fill()}});poe({k:'x',x:0,y:0,n:t+24,fn(p){const g=(p.t-t)/24;if(g<0)return;ctx.globalAlpha=.6*(1-g);ctx.strokeStyle='#c8f3ff';ctx.lineWidth=1.4*s;ctx.beginPath();ctx.ellipse(x,pe-2,(3+15*g)*s,(1+4*g)*s,0,0,7);ctx.stroke()}})}
 else if(el===1){for(let i=0;i<2;i++){const f=um([.3,.4,.5,.84,.88]);poe({k:'s',x:X(f+R(-.05,.05)),y:Y(f>.7?.4:.66)+R(-8,8),vx:R(-.5,.5),vy:R(-1.7,-.8),g:-.012,c:um(['#ff9a3d','#ffd257','#ff5a24']),w:R(1,2.4)*s,n:R(28,50)})}}
 else if(el===2){if(n%2)return;const y=Y(R(.03,.3)),d=um([-1,1]),x0=cx-d*w*.55,c=w*R(.7,1),am=R(5,13)*s;poe({k:'x',x:0,y:0,n:46,fn(p,k){const g=1-k,b=g*1.35-.35,f=b+.35;ctx.lineCap='round';ctx.strokeStyle='#ffffff';for(let i=0;i<9;i++){const u=b+(f-b)*i/9,v=b+(f-b)*(i+1)/9;if(v<0||u>1)continue;ctx.globalAlpha=.6*(i+1)/9*Math.min(1,k*3);ctx.lineWidth=(.6+i*.22)*s;ctx.beginPath();ctx.moveTo(x0+d*c*u,y-Math.sin(u*5)*am);ctx.lineTo(x0+d*c*v,y-Math.sin(v*5)*am);ctx.stroke()}}})}
 else{const f=um([.36,.46,.55,.72]),x=X(f+R(-.04,.04)),y=Y(.42),t=Math.sqrt(2*Math.max(4,pe-y)/.3),z=R(1.8,3.6)*s;poe({k:'r',x,y,vx:R(-.3,.3),vy:0,g:.3,w:z,a:R(0,6),va:.15,n:t});if(n%3===0)poeira(X(R(.2,.75)),pe-3,1,10)}
 vai()},[420,190,430,620][el])};
// onde fica a boca do dragão na tela""")
r("</style>",".niv .mb.pd0{transform:scale(.74);transform-origin:50% 100%}.niv .mb.pd1{transform:scale(.88);transform-origin:50% 100%}\n</style>")
open(F,'w').write(t)
