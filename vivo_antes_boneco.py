# vida nas criaturas: luz na boca, asa que acende por trás, rastro no movimento rápido, trava no impacto e golpe em três tempos (prepara, solta, some)
C='/home/user/duelo/cena.js';F='/home/user/duelo/index.html'
def troca(arq,L):
    t=open(arq).read()
    for a,b in L:
        c=t.count(a);assert c==1,(c,a[:110]);t=t.replace(a,b)
    open(arq,'w').write(t)
troca(C,[
  ("uniform sampler2D Bo;","uniform sampler2D Bo;uniform vec3 Vs;"),
 # junta de asa vem marcada (raio +10 ou +20): sabe onde é asa e para que lado ela gira
 ("float fo=0.;if(E.x<-1.5){","float fo=0.,asa=0.;vec2 ras=vec2(0);if(E.x<-1.5){"),
 ("if(b.x<=0.)continue;vec2 d=a.zw-a.xy;","float sg=0.,cau=0.;if(b.x>25.){b.x-=30.;sg=1.;cau=1.;}else if(b.x>15.){b.x-=20.;sg=-1.;}else if(b.x>5.){b.x-=10.;sg=1.;}if(b.x<=0.)continue;vec2 d=a.zw-a.xy;"),
 ("if(w<=0.)continue;float g=","if(cau>.5)w*=1.-smoothstep(.70,.78,z.x/E.y)*(1.-smoothstep(.60,.72,z.y));if(w<=0.)continue;if(sg!=0.){asa=max(asa,w);vec2 q=z-a.xy;ras+=vec2(-q.y,q.x)*w*sg*Vs[Jo];}float g="),
 # rastro: a pintura borra só na direção em que a asa anda, e só enquanto anda depressa
 ("vec4 m=tl(M,t);if(t.y>.999)c.a=0.;","if(dot(ras,ras)>4e-6){vec2 r=vec2(ras.x/E.y,-ras.y);c=(c*2.+tl(X,t+r*.5)+tl(X,t-r*.5)+tl(X,t+r)+tl(X,t-r))/6.;}vec4 m=tl(M,t);if(t.y>.999)c.a=0.;"),
 # a luz atravessa a parte clara e fina da asa
 ("vec3 o=al*(am*1.32+luz(s,n,2600.)*1.15);","vec3 o=al*(am*1.32+luz(s,n,2600.)*1.15);if(asa>.01){vec3 q=vec3(0);for(int i=0;i<4;i++){float d=length(Lu[i].xy-s);q+=Lc[i]*Lu[i].w*exp(-d*d/11000.);}float fi=smoothstep(.16,.5,dot(al,vec3(.3,.5,.2)));o+=al*q*fi*asa*.85;}"),
 ("osB.set([r,a,","osB.set([r+(tipo===2?(j[9]?30:s<0?20:10):0),a,"),
 ("rzQ.set([.03*on(","vsQ[n]=.34*A.va*.022;rzQ.set([.03*on("),
 ("rzQ=new Float32Array(12),","rzQ=new Float32Array(12),vsQ=new Float32Array(3),"),
 ("osB.fill(0);rzQ.fill(0);","osB.fill(0);rzQ.fill(0);vsQ.fill(0);"),
 ("gl.uniform4fv(u('Rq'),rzQ);","gl.uniform4fv(u('Rq'),rzQ);gl.uniform3fv(u('Vs'),vsQ);"),
 ("let clar=0,circ=0,","const Bz={eu:null,ele:null};let Tv=0,clar=0,circ=0,"),
 # o tempo da cena segura no impacto e continua de onde parou, sem pulo
 ("const T=calmo?1.5:(performance.now()-t0)/1000;","const T=calmo?1.5:Tv=Math.max(Tv,(performance.now()-t0)/1000);"),
 ("...hex(x.cor)]:[0,0,1,0,0,0,0]}","...hex(x.cor)]:Bz[q]||[0,0,1,0,0,0,0]}"),
 ("Ds[q]=[0,0,1];Gs[q]=[0,0,0];Rg.boca=Rg.asa=0}","Ds[q]=[0,0,1];Gs[q]=[0,0,0];Bz[q]=null;Rg.boca=Rg.asa=0}"),
 ("if(tipo===1)a+=.13*A.b;","if(tipo===1)a+=(mon?.03:.13)*A.b+(A.p||0);"),
 ("A.b+=A.vb*h}","A.b+=A.vb*h;if(mon){A.vp=(A.vp||0)+(((A.pe||0)-(A.p||0))*90-(A.vp||0)*13)*h;A.p=(A.p||0)+A.vp*h;A.l=(A.l||0)+((A.la||0)-(A.l||0))*2.6*h}}"),
 ("rzQ.set([.03*on(1.05,0)*(x.peso||1),.011*Math.sin(T*2.1*L)-.016*Math.abs(on(1.05,0)),.03*Math.sin(T*2.1*L-.5),tb?bo:0],n*4);","rzQ.set([.03*on(1.05,0)*(x.peso||1)+(mon?A.l||0:0),(mon?.017:.011)*Math.sin(T*2.1*L)-.016*Math.abs(on(1.05,0)),(mon?.05:.03)*Math.sin(T*2.1*L-.5),tb?sv(bo):0],n*4);"),
 ("function juntas(T){","const sv=k=>{k=Math.max(0,Math.min(1,(k-.4)/.22));return k*k*(3-2*k)};let So=null;\nfunction juntas(T){"),
 ("Cl.xy*.006","Cl.xy*.006"),
 ("clar*.32,circ)","clar*.05,circ)"),
 ("34,1.4+d*.09,","34,Math.min(.9,.5+d*.02),"),
 ("Al[q][1]=.42;","Al[q][1]=.14;"),
 (" monstro(boca,asa){if(boca!=null)Rg.boca=boca;if(asa!=null)Rg.asa=asa;roda()},"," monstro(boca,asa,pe){if(boca!=null)Rg.boca=boca;if(asa!=null)Rg.asa=asa;if(pe!=null)Rg.pe=pe;roda()},peso(l){Rg.la=l;roda()},\n // sopro feito dentro da cena: sai da boca, corre até o alvo e se desfaz. soproFim = a boca parou de soltar\n sopro(q,bx,by,x,y,el){So={q,bx,by,p:this.tela(x,y),el,t:Tv,f:0};roda()},soproFim(){if(So)So.f=Tv},"),
 ("Rg.boca=Rg.asa=0}est=e","Rg.boca=Rg.asa=Rg.pe=Rg.la=0;So=null}est=e"),
 ("gl.uniform2f(u('R'),W,H);","{const p=So&&bocaS(So.q,So.bx,So.by),h=So?(T-So.t)/.23:0,f=So&&So.f?(T-So.f)/.3:0;if(So&&(f>1.25||!p))So=null;if(So){gl.uniform4f(u('Sa'),p[0],p[1],So.p[0],So.p[1]);gl.uniform4f(u('Sb'),Math.min(1.35,h),f,1,So.el)}else gl.uniform4f(u('Sb'),0,0,0,0)}gl.uniform2f(u('R'),W,H);"),
 ("uniform sampler2D Bo;uniform vec3 Vs;","uniform sampler2D Bo;uniform vec3 Vs;uniform vec4 Sa,Sb;"),
 ("const juntaZ=0;","") if 0 else ("function pintaCena(){","function bocaS(q,bx,by){const x=est?.[q],n=QQ.indexOf(q),D=Ds[q];if(!x?.rig||n<0||!D)return null;const p=tx(x.img+'.webp').p,j=x.rig[0],an=osB[n*27+1],vx=(bx-j[0])*p,vy=by-j[1],c=Math.cos(an),z=Math.sin(an),h=x.h*D[2];return[x.x+D[0]+((j[0]-.5)*p+c*vx-z*vy)*h*x.lado,x.y+D[1]-alto(x,Tv)-(j[1]+z*vx+c*vy)*h]}\nfunction pintaCena(){"),
 ("uniform vec3 Al2;\n","""uniform vec3 Al2;
// sopro: massa que corre da boca ao alvo, rasgada por ruído que anda junto com ela. cobre o que está atrás em vez de somar luz, por isso não apaga o cenário
vec4 sopro(vec2 s){vec2 e=Sa.zw-Sa.xy,d=s-Sa.xy;float L2=dot(e,e),Lg=sqrt(L2),u=dot(d,e)/L2,v=(d.x*e.y-d.y*e.x)/L2;if(u<-.06||u>1.3)return vec4(0);int k=int(Sb.w+.5);
 float vel=k==0?8.:k==2?9.:k==3?6.:6.5,ab=k==0?.11:k==2?.17:k==3?.18:.2,w=mix(k==1?.03:.024,ab,pow(clamp(u,0.,1.3),.72));if(abs(v)>w*2.4)return vec4(0);
 float q=v/w;vec2 p=k==2?vec2(u*2.6-T*vel*.55,q*2.6):k==0?vec2(u*4.2-T*vel*.8,q*2.1):vec2(u*3.4-T*vel*.62,q*1.7);
 // a massa se dobra enquanto anda; perto da boca é lisa, no fim é toda rasgada
 vec2 z=vec2(fb(p*.9+vec2(T*.7,3.)),fb(p*.9+vec2(9.,-T*.9)))-.47;p+=z*(k==2?1.:1.9);q+=(z.y*1.5+sin(u*9.-T*13.)*.16)*smoothstep(.05,.7,u);
 float n=fb(p*1.5),n2=fb(p*3.6+7.),r=smoothstep(.0,.8,u);
 float m=1.-q*q*.92+(n-.47)*(k==1?.8+1.7*r:1.1+2.6*r)+(n2-.47)*(.5+1.1*r)+(k==1?.18:0.);
 float ev=(1.-smoothstep(Sb.x-.22,Sb.x,u+(n-.5)*.3))*smoothstep(Sb.y-.1,Sb.y+.22,u+(n-.5)*.35+(Sb.y>0.?0.:.4))*(1.-smoothstep(1.02,1.28,u+(n-.5)*.3));m*=ev;m-=Sb.y*.35*(1.-n);
 float a=smoothstep(.04,.62,m),h=clamp(m*(1.12-.5*u)+(n2-.5)*.5,0.,1.);vec3 c;
 if(k==1){float n3=fb(vec2(p.x*2.2+3.,p.y*3.4+n*2.));h=clamp(.36+.34*m-.30*u-.16*q*q+(n-.47)*1.5+(n3-.47)*1.7,0.,1.);c=mix(vec3(.38,.05,.02),vec3(.86,.2,.03),smoothstep(.02,.3,h));c=mix(c,vec3(1.,.47,.06),smoothstep(.26,.56,h));c=mix(c,vec3(1.,.76,.26),smoothstep(.54,.84,h));c=mix(c,vec3(1.,.93,.66),smoothstep(.84,1.02,h)*(1.-u*.7));a=max(a*(.62+.38*smoothstep(.05,.4,h)),.0);
  // calor em volta da chama, fraco, só na borda
  float g=exp(-q*q*.9)*.22*ev*smoothstep(-.05,.1,u)*smoothstep(2.3,1.4,abs(v/w))*(1.-Sb.y*.6);c=mix(vec3(.95,.3,.05),c,a/(a+g*(1.-a)+.001));a=a+g*(1.-a);}
 else if(k==0){float f=smoothstep(.5,.86,n2+.1*r)*.75;c=mix(vec3(.03,.2,.48),vec3(.12,.5,.82),smoothstep(.2,.75,h));c=mix(c,vec3(.45,.8,.95),smoothstep(.7,1.,h)*.7);c=mix(c,vec3(.88,.97,1.),max(f*.85,smoothstep(.5,.1,m)*.35));a*=.93;}
 else if(k==2){float f=smoothstep(.42,.66,n);c=mix(vec3(.45,.72,.7),vec3(.93,1.,.98),f);a*=.3+.55*f;}
 else{c=mix(vec3(.2,.13,.08),vec3(.56,.4,.24),smoothstep(.15,.8,h));c=mix(c,vec3(.8,.62,.38),smoothstep(.75,1.,h)*.6);a*=.88;}
 return vec4(c,a);}
"""),
 (" // brilho no ar em volta de cada luz"," if(Sb.z>0.){vec4 k=sopro(s);b=mix(b,k.rgb,k.a);}\n // brilho no ar em volta de cada luz"),
 (" tem:n=>!!tex[n],",""" trava(ms){if(!calmo)t0+=ms},
 // luz que sai da boca: ilumina o próprio corpo, o chão e a asa
 brasa(q,x,y,c,f){if(!f)Bz[q]=null;else{const p=this.tela(x,y);Bz[q]=[p[0],p[1],22,f,...hex(c)]}roda()},
 // onde a boca está agora, seguindo o pescoço; bx,by = lugar dela na pintura
 boca(q,bx,by){const b=bocaS(q,bx,by);if(!b||!cv)return null;const v=vista(cv.clientWidth,cv.clientHeight);return[(b[0]-v[0])/v[2]*cv.clientWidth,(b[1]-v[1])/v[3]*cv.clientHeight]},
 tem:n=>!!tex[n],"""),
])
troca(F,[
 ("if(ehDrg(mo))a.voz='dr'+el;","if(ehDrg(mo)){a.voz='dr'+el;a.el=el;a.b=[bx,by]}"),
 ("q=ehDrg(mo)?ASA.m22:ASA[k];Cena.monstro(1);","q=ehDrg(mo)?null:ASA[k];if(!ehDrg(mo))Cena.monstro(1);"),
 ("await(k=>Ef.ok||k==='n05'?","await(k=>k==='dr'?golpeDrg:Ef.ok||k==='n05'?"),
 ("(ehDrg(mo)?['m01','m11','m22','m32'][el]","(ehDrg(mo)?usaGL()?'dr':['m01','m11','m22','m32'][el]"),
 ("async function bote(mo,q,forca){","""// golpe do dragão: puxa o ar com o pescoço recuando, solta com a boca aberta e a asa batendo, acerta quando o sopro chega, e só então fecha a boca
let golpeando=0;
async function golpeDrg(a){golpeando++;const el=a.el,c=COR[el],id=vezCorpo,B=()=>{const p=Cena.boca(a.m,a.b[0],a.b[1]),r=app.querySelector('.arena').getBoundingClientRect(),z=app.getBoundingClientRect();return p?[p[0]+r.left-z.left,p[1]+r.top-z.top]:[a.x1,a.y1]};
 toca('v0');Cena.monstro(.0,.9,-.17);
 await anda(560,k=>{const z=sua(k),[x,y]=B();corpo(a.m,-a.dx*.06*z,3*z,1+.02*z);Cena.brasa(a.m,x,y,c,[.16,.34,.08,.22][el]*k*k);if(k>.55)Cena.monstro(.3);if(P.length<120&&k<.85&&Math.random()<.55){const t=R(0,6.3),d=R(22,44),n=R(10,16);poe({k:'x',x:0,y:0,n,fn(p,q){const g=1-q,h=d*(1-g*g),[X0,Y0]=B(),X=X0+Math.cos(t)*h,Y=Y0+Math.sin(t)*h*.8;ctx.globalAlpha=Math.min(1,g*3)*.65;ctx.strokeStyle=c;ctx.lineWidth=1.3;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(X,Y);ctx.lineTo(X+Math.cos(t)*7*q,Y+Math.sin(t)*6*q);ctx.stroke()}})}});
 toca(a.voz,Xm(a));Cena.monstro(1,-1,.1);await anda(90,k=>corpo(a.m,a.dx*(-.06+.1*k),3-3*k,1.02+.04*k));
 toca(['v1','v1','v2','v1'][el]);const r=app.querySelector('.arena').getBoundingClientRect(),z=app.getBoundingClientRect();Cena.sopro(a.m,a.b[0],a.b[1],a.x2-r.left+z.left,a.y2-r.top+z.top,el);
 const solta=k=>{const[x,y]=B(),f=Math.min(1,k),N=14;Cena.brasa(a.m,x,y,c,[.16,.34,.08,.2][el]);Cena.magia(x+(a.x2-x)*f*.8,y+(a.y2-y)*f*.8,c,[.35,.5,.2,.3][el]);if(P.length<130&&Math.random()<.6){const v=R(.6,1);if(el===1)poe({k:'s',x,y,vx:(a.x2-x)/N*v+R(-.6,.6),vy:(a.y2-y)/N*v+R(-1.2,.4),g:.03,c:um(['#ffd257','#ff9a3d','#ff6a24']),w:R(1,2.2),n:R(18,34)});if(el===0)poe({k:'d',x,y,vx:(a.x2-x)/N*v+R(-.5,.5),vy:(a.y2-y)/N*v+R(-1.4,.2),g:.12,c:um(TOM[0]),w:R(1.4,3.4),n:R(18,28)});if(el===3)poe({k:'r',x,y,vx:(a.x2-x)/N*v+R(-.5,.5),vy:(a.y2-y)/N*v+R(-1.2,.2),g:.1,w:R(2,5),a:R(0,6),va:R(-.3,.3),n:R(16,24)})}};
 await anda(230,k=>{corpo(a.m,a.dx*.04,0,1.06+.01*Math.sin(k*9));solta(k)});
 // chegou no alvo: tudo segura um instante; o sopro continua mais um pouco enquanto o golpe já aparece
 Cena.trava(65);await T(65);
 (async()=>{await anda(330,k=>{if(id!==vezCorpo)return;corpo(a.m,a.dx*.04+R(-.6,.6),0,1.06+.012*Math.sin(k*20));solta(1)});Cena.soproFim();Cena.magia(0,0,c,0);await anda(150,k=>Cena.brasa(a.m,...B(),c,.2*(1-k)));Cena.brasa(a.m,0,0,c,0);Cena.monstro(0,.25,-.05);await anda(420,k=>{if(id!==vezCorpo)return;const z=1-sua(k);corpo(a.m,a.dx*.04*z,0,1+.06*z)});Cena.monstro(0,0,0);golpeando--})()}
// o sopro bate no corpo: estoura ali mesmo, espalha e cai, sem cobrir a cena
function bateDrg(el,q,x,y,d){const f=Math.min(1.5,.8+d*.04);Cena.golpe(q,x,y,COR[el],d*.6);treme(d>=8);if(el===1)Ef.solta('exp1',x,y+6,5.5*f,{v:1.25,max:26});if(el===0)gota(x,y,22*f,16);
 // vento: arcos finos que giram e abrem em volta do ponto que levou o golpe
 if(el===2)for(let i=0;i<9;i++){const r0=R(10,20),r1=R(34,62)*f,a0=R(0,6.3),g=R(2,3.4),L=R(.7,1.5),ac=R(.45,.75),n=R(20,34);poe({k:'x',x:0,y:0,n,fn(p,q){const e=1-q,s=1-q*q,rr=r0+(r1-r0)*s;ctx.save();ctx.translate(x,y);ctx.scale(1,ac);ctx.globalAlpha=Math.min(1,e*5)*q*.6;ctx.strokeStyle=i%3?'#dffaf4':'#9fe6d8';ctx.lineWidth=.8+1.8*q;ctx.lineCap='round';ctx.beginPath();ctx.arc(0,0,rr,a0+g*s,a0+g*s+L);ctx.stroke();ctx.restore()}})}
 for(let i=0;i<16*f;i++){const an=R(-2.9,-.25),v=R(2,6)*f;poe({k:['d','s','x','r'][el],x:x+R(-8,8),y:y+R(-8,8),vx:Math.cos(an)*v,vy:Math.sin(an)*v,g:[.32,.12,0,.36][el],c:el===1?um(['#ff9a3d','#ffd257','#ff5a24']):um(TOM[0]),w:el===3?R(3,7)*f:R(1.4,3.6),a:R(0,6),va:R(-.2,.2),n:R(20,36),fn:el===2?p=>{ctx.globalAlpha=.5*(1-p.t/p.n);ctx.strokeStyle='#e9fffa';ctx.lineWidth=1.4;ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(p.x-p.vx*4,p.y-p.vy*4);ctx.stroke()}:undefined})}
 if(el===3)for(let i=0;i<9;i++)poe({k:'h',x:x+R(-18,18),y:y+R(-12,14),vx:R(-1.4,1.4),vy:R(-1.2,-.2),w:R(18,34)*f,n:R(34,54)});if(el===1)brasa(x,y,22*f,12)}
// em descanso a criatura não fica parada: olha em volta, estica a asa, bufa, muda o peso do corpo
let prox=0;setInterval(()=>{const mo=E?.mon,n=performance.now();if(!mo||calmo||document.hidden||golpeando||!usaGL()||!Cena.monstro)return prox=Math.max(prox,n+1500);if(n<prox)return;prox=n+R(2600,5200);const v=vezCorpo,ok=f=>()=>{if(E?.mon===mo&&!golpeando&&v===vezCorpo)f()},seq=L=>L.forEach(([t,f])=>setTimeout(ok(f),t)),M3=(...z)=>()=>Cena.monstro(...z);
 um([()=>seq([[0,M3(0,0,-.11)],[900,M3(0,0,.07)],[1700,M3(0,0,0)]]),()=>seq([[0,M3(0,.6,-.03)],[620,M3(0,-.35,0)],[1000,M3(0,.12,0)],[1350,M3(0,0,0)]]),()=>seq([[0,M3(0,.15,-.07)],[380,M3(.85,0,.05)],[760,M3(0,0,0)]]),()=>seq([[0,()=>Cena.peso(.05)],[1100,()=>Cena.peso(-.03)],[2200,()=>Cena.peso(0)]])])()},250);
async function bote(mo,q,forca){"""),
 
 ("if(usaGL())setTimeout(()=>id===vezCorpo&&Cena.monstro(0,0),260);impactaMago(el,q,x2,y2,forca)","if(usaGL()&&ehDrg(mo)&&Ef.ok)return bateDrg(el,q,x2,y2,forca);if(usaGL())setTimeout(()=>id===vezCorpo&&Cena.monstro(0,0),260);impactaMago(el,q,x2,y2,forca)"),
 ("poe({k:'g',x,y,c:COR[e],w:120*f,cresce:1,n:16});\n if(e===2)","poe({k:'g',x,y,c:COR[e],w:58*f,cresce:1,n:12});\n if(e===2)"),
 ("const a={m,x1,y1,","const a={q,m,x1,y1,"),
])
print('vivo certo')
