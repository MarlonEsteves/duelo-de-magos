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
 ("if(w<=0.)continue;float g=","if(cau>.5)w*=1.-smoothstep(.70,.78,z.x/E.y)*(1.-smoothstep(.60,.72,z.y));if(w<=0.)continue;if(sg!=0.){asa=max(asa,w);}float g="),
 # a luz atravessa a parte clara e fina da asa
 ("vec3 o=al*(am*1.32+luz(s,n,2600.)*1.15);","vec3 lt=am*1.32+luz(s,n,2600.)*1.15;/* os dois dragões principais guardam a própria cor em qualquer arena */if(E.x<-7.5&&E.x>-7.9)lt=mix(vec3(dot(lt,vec3(.3,.45,.25))),lt,.24);vec3 o=al*lt;if(asa>.01){vec3 q=vec3(0);for(int i=0;i<4;i++){float d=length(Lu[i].xy-s);q+=Lc[i]*Lu[i].w*exp(-d*d/11000.);}float fi=smoothstep(.16,.5,dot(al,vec3(.3,.5,.2)));o+=al*q*fi*asa*.85;}"),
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
 ("rzQ.set([.03*on(1.05,0)*(x.peso||1),.011*Math.sin(T*2.1*L)-.016*Math.abs(on(1.05,0)),.03*Math.sin(T*2.1*L-.5),tb?bo:0],n*4);","rzQ.set([.03*on(1.05,0)*(x.peso||1)+(mon?A.l||0:0),(mon?.011:.011)*Math.sin(T*2.1*L)-.016*Math.abs(on(1.05,0)),(mon?.03:.03)*Math.sin(T*2.1*L-.5),tb?sv(bo):0],n*4);"),
 ("function juntas(T){","const sv=k=>{k=Math.max(0,Math.min(1,(k-.4)/.22));return k*k*(3-2*k)};let So=null;\nfunction juntas(T){"),
 ("float fo=0.,asa=0.;vec2 ras=vec2(0);if(E.x<-1.5){","float fo=E.x<-8.5?1.:0.,asa=0.;bool bon=E.x<-7.5;if(E.x<-1.5&&!bon){"),
 ("vec3(1.,.32,.15))*ri*.55;","vec3(1.,.32,.15))*ri*(E.x<-7.5?.16:.55);if(E.x<-7.5){float lu=dot(o,vec3(.3,.59,.11));o=mix(vec3(lu),o,1.08);o=max(o-.045,0.)*1.07;}"),
 ("u.x+=sin(T*1.1+P.x)*.0035*u.y;","if(E.x>-7.5)u.x+=sin(T*1.1+P.x)*.0035*u.y;"),
 ("float H=P.z*(1.+.012*sin(T*1.7+P.x))","float H=P.z*(E.x<-7.5?1.:1.+.012*sin(T*1.7+P.x))"),
 ("vz=null;tex={}","vz=null;pB=null;PZ.eu=PZ.ele=null;tex={}"),
 ("let So=null;\nfunction juntas(T){","let So=null;\n"+open('boneco.js.txt').read()+"function juntas(T){"),
 ("function pintaCena(){","const pts=e=>['eu','ele'].flatMap(q=>e[q]?.pt?[e[q].pt.img+'.webp',e[q].pt.img+'m.webp']:[]);\nfunction pintaCena(){"),
 ("(performance.now()-t0)/1000);gl.bindFramebuffer(gl.FRAMEBUFFER,null);","(performance.now()-t0)/1000);const FB={};for(const q of['eu','ele']){const x=est[q];if(x?.pt)FB[q]=pintaB(q,x,T,x.h*Ds[q][2]*H/vista(w,h)[3])}gl.bindFramebuffer(gl.FRAMEBUFFER,null);"),
 ("gl.uniform1i(u('F'),0);","for(const[q,i]of[['eu',1],['ele',4]])if(FB[q]){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,FB[q].t[0]);gl.activeTexture(gl.TEXTURE1+i);gl.bindTexture(gl.TEXTURE_2D,FB[q].t[1])}gl.uniform1i(u('F'),0);"),
 ("{const x=est[q];gl.uniform4f(u(P),x.x+Ds[q][0],x.y+Ds[q][1]-alto(x,T),x.h*Ds[q][2],x.lado);","{const x=est[q],fb=FB[q],hq=x.h*Ds[q][2],p0=tx(x.img+'.webp').p;gl.uniform4f(u(P),x.x+Ds[q][0]+(fb?((BX[0]+BX[1])/2-.5)*p0*hq*x.lado:0),x.y+Ds[q][1]-alto(x,T),fb?hq*BX[2]:hq,x.lado);"),
 ("gl.uniform2f(u(Ta),x.manto<0?x.manto:x.manto+.05+.2*(x.mnv||0),tx(N[n]).p);","gl.uniform2f(u(Ta),x.pt?(x.pt.fogo?-9:-8):x.manto<0?x.manto:x.manto+.05+.2*(x.mnv||0),fb?p0*(BX[1]-BX[0])/BX[2]:tx(N[n]).p);"),
 ("{const b=temBoca(e);b&&carrega(b)","pts(e).forEach(n=>carrega(n).then(roda,()=>{}));{const b=temBoca(e);b&&carrega(b)"),
 ("!(est&&nomes(est).includes(n))","!(est&&[...nomes(est),...pts(est)].includes(n))"),
 ("Bz[q]=null;Rg.boca","Bz[q]=null;PZ[q]=null;Rg.boca"),
 ("clar*.32,circ)","clar*.05,circ)"),
 ("34,1.4+d*.09,","34,Math.min(.9,.5+d*.02),"),
 ("Al[q][1]=.42;","Al[q][1]=.14;"),
 (" monstro(boca,asa){if(boca!=null)Rg.boca=boca;if(asa!=null)Rg.asa=asa;roda()},"," monstro(boca,asa,pe){if(boca!=null)Rg.boca=boca;if(asa!=null)Rg.asa=asa;if(pe!=null)Rg.pe=pe;roda()},peso(l){Rg.la=l;roda()},\n // sopro feito dentro da cena: sai da boca, corre até o alvo e se desfaz. soproFim = a boca parou de soltar\n sopro(q,bx,by,x,y,el){So={q,bx,by,p:this.tela(x,y),el,t:Tv,f:0};roda()},soproFim(){if(So)So.f=Tv},"),
 ("Rg.boca=Rg.asa=0}est=e","Rg.boca=Rg.asa=Rg.pe=Rg.la=0;So=null}est=e"),
 ("gl.uniform2f(u('R'),W,H);","{const p=So&&bocaS(So.q,So.bx,So.by),h=So?(T-So.t)/.23:0,f=So&&So.f?(T-So.f)/.3:0;if(So&&(f>1.25||!p))So=null;if(So){gl.uniform4f(u('Sa'),p[0],p[1],So.p[0],So.p[1]);gl.uniform4f(u('Sb'),Math.min(1.35,h),f,1,So.el)}else gl.uniform4f(u('Sb'),0,0,0,0)}gl.uniform2f(u('R'),W,H);"),
 ("uniform sampler2D Bo;uniform vec3 Vs;","uniform sampler2D Bo;uniform vec3 Vs;uniform vec4 Sa,Sb;"),
 ("const juntaZ=0;","") if 0 else ("function pintaCena(){","function bocaS(q,bx,by){const x=est?.[q],n=QQ.indexOf(q),D=Ds[q];if(!x?.rig||n<0||!D)return null;const p=tx(x.img+'.webp').p;if(x.pt&&PZ[q]){const o=dobraB(2,[bx*p,by],PZ[q],x.pt.J),h=x.h*D[2];return[x.x+D[0]+(o[0]-.5*p)*h*x.lado,x.y+D[1]-o[1]*h]}const j=x.rig[0],an=osB[n*27+1],vx=(bx-j[0])*p,vy=by-j[1],c=Math.cos(an),z=Math.sin(an),h=x.h*D[2];return[x.x+D[0]+((j[0]-.5)*p+c*vx-z*vy)*h*x.lado,x.y+D[1]-alto(x,Tv)-(j[1]+z*vx+c*vy)*h]}\nfunction pintaCena(){"),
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
//GOLPES
async function golpeDrg(a){if(fvOk(a.el))return FORTE[a.el](a);if(a.el===3)return golpeTerra(a);golpeando++;const el=a.el,c=COR[el],id=vezCorpo,B=()=>{const p=Cena.boca(a.m,a.b[0],a.b[1]),r=app.querySelector('.arena').getBoundingClientRect(),z=app.getBoundingClientRect();return p?[p[0]+r.left-z.left,p[1]+r.top-z.top]:[a.x1,a.y1]};
 toca('v0');Cena.monstro(.0,.55,-.17);
 await anda(560,k=>{const z=sua(k),[x,y]=B();corpo(a.m,-a.dx*.06*z,3*z,1+.02*z);Cena.brasa(a.m,x,y,c,[.16,.34,.08,.22][el]*k*k);if(P.length<120&&k<.85&&Math.random()<.55){const t=R(0,6.3),d=R(22,44),n=R(10,16);poe({k:'x',x:0,y:0,n,fn(p,q){const g=1-q,h=d*(1-g*g),[X0,Y0]=B(),X=X0+Math.cos(t)*h,Y=Y0+Math.sin(t)*h*.8;ctx.globalAlpha=Math.min(1,g*3)*.65;ctx.strokeStyle=c;ctx.lineWidth=1.3;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(X,Y);ctx.lineTo(X+Math.cos(t)*7*q,Y+Math.sin(t)*6*q);ctx.stroke()}})}});
 toca(a.voz,Xm(a));Cena.monstro(1,-.42,.1);await anda(90,k=>corpo(a.m,a.dx*(-.06+.1*k),3-3*k,1.02+.04*k));
 toca(['v1','v1','v2','v1'][el]);const r=app.querySelector('.arena').getBoundingClientRect(),z=app.getBoundingClientRect();Cena.sopro(a.m,a.b[0],a.b[1],a.x2-r.left+z.left,a.y2-r.top+z.top,el);
 const solta=k=>{const[x,y]=B(),f=Math.min(1,k),N=14;Cena.brasa(a.m,x,y,c,[.16,.34,.08,.2][el]);Cena.magia(x+(a.x2-x)*f*.8,y+(a.y2-y)*f*.8,c,[.35,.5,.2,.3][el]);if(P.length<130&&Math.random()<.6){const v=R(.6,1);if(el===1)poe({k:'s',x,y,vx:(a.x2-x)/N*v+R(-.6,.6),vy:(a.y2-y)/N*v+R(-1.2,.4),g:.03,c:um(['#ffd257','#ff9a3d','#ff6a24']),w:R(1,2.2),n:R(18,34)});if(el===0)poe({k:'d',x,y,vx:(a.x2-x)/N*v+R(-.5,.5),vy:(a.y2-y)/N*v+R(-1.4,.2),g:.12,c:um(TOM[0]),w:R(1.4,3.4),n:R(18,28)});if(el===3)poe({k:'r',x,y,vx:(a.x2-x)/N*v+R(-.5,.5),vy:(a.y2-y)/N*v+R(-1.2,.2),g:.1,w:R(2,5),a:R(0,6),va:R(-.3,.3),n:R(16,24)})}};
 await anda(230,k=>{corpo(a.m,a.dx*.04,0,1.06+.01*Math.sin(k*9));solta(k)});
 // chegou no alvo: tudo segura um instante; o sopro continua mais um pouco enquanto o golpe já aparece
 Cena.trava(65);await T(65);
 (async()=>{await anda(330,k=>{if(id!==vezCorpo)return;corpo(a.m,a.dx*.04+R(-.6,.6),0,1.06+.012*Math.sin(k*20));solta(1)});Cena.soproFim();Cena.magia(0,0,c,0);await anda(150,k=>Cena.brasa(a.m,...B(),c,.2*(1-k)));Cena.brasa(a.m,0,0,c,0);Cena.monstro(0,.15,.05);await anda(420,k=>{if(id!==vezCorpo)return;const z=1-sua(k);corpo(a.m,a.dx*.04*z,0,1+.06*z)});Cena.monstro(0,0,.05);golpeando--})()}
// golpe do dragão de Terra: joga o peso no chão e ruge; o piso treme, blocos de granito se soltam em volta do alvo, giram num turbilhão e desabam sobre ele. nada sai da boca
async function golpeTerra(a){golpeando++;const id=vezCorpo,CX=a.xp,CY=Math.min(a.pe-6,app.querySelector('.arena').getBoundingClientRect().bottom-app.getBoundingClientRect().top-16),H=a.alt,RX=Math.min(96,H*.36),RY=RX*.30,S=FX.fs_gran;
 const bloco=(i,x,y,w,an,al)=>{if(!S||al<=0)return;const l=S.width/3,h=S.height/2;ctx.save();soArena();ctx.translate(x,y);ctx.rotate(an);ctx.imageSmoothingQuality='high';ctx.globalAlpha=Math.min(1,al);ctx.drawImage(S,i%3*l,(i/3|0)%2*h,l,h,-w/2,-w*h/l/2,w,w*h/l);ctx.restore()};
 Cena.monstro(0,.75,-.15);toca('v3');await anda(430,k=>corpo(a.m,-a.dx*.03*sua(k),-9*sua(k),1+.03*sua(k)));
 Cena.monstro(1,-.35,.17);await anda(120,k=>corpo(a.m,a.dx*(-.03+.05*k),-9+11*k*k,1.03));
 toca(a.voz,Xm(a));toca('tremor',Xa(a));treme(0);Cena.golpe(null,CX,CY,'#caa06a',3);
 const pm=a.peM-4;for(let i=0;i<8;i++)poe({k:'h',x:a.xm+R(-60,60),y:pm,vx:R(-1.8,1.8),vy:R(-.7,-.1),w:R(18,32),n:R(30,46)});
 // blocos: nascem do chão em volta do alvo, sobem girando e fecham o cerco
 const N=11,B=Array.from({length:N},(_,i)=>({f:i/N*6.283+R(-.2,.2),r:R(.82,1.15),t:R(0,.28),h:R(.12,.78),w:R(17,38)*(H/210),g:R(0,6),v:R(-3,3),i:i%6})),DUR=900;let fim=0,cai=0;const t0=performance.now()/1000;
 const onde=(b,k,t)=>{const z=Math.max(0,Math.min(1,(k-b.t)/.42)),s=sua(z),an=b.f+t*(1.6+3.6*k)*1.25,R0=RX*b.r*(1.12-.22*k);return{x:CX+Math.cos(an)*R0,y:CY+Math.sin(an)*R0*.30-s*b.h*H*.86,fundo:Math.sin(an)<0,s:z,an:b.g+b.v*t}};
 poe({k:'x',x:0,y:0,n:400,fn(p){if(fim)return p.t=p.n;const t=performance.now()/1000-t0,k=Math.min(1,t*1000/DUR);if(cai)return;
  // faixas de poeira que mostram o giro
  ctx.save();soArena();ctx.lineCap='round';for(let j=0;j<9;j++){const y=CY-j/9*H*.72*sua(Math.min(1,k*1.8)),an=t*(4+3*k)+j*1.9,rr=RX*(.78+.36*Math.sin(j*2.3)**2)*(.75+.35*j/9);ctx.globalAlpha=.34*Math.min(1,k*3);ctx.strokeStyle=j%2?'#d9c19a':'#a98d66';ctx.lineWidth=3.2-j*.18;ctx.beginPath();ctx.ellipse(CX,y,rr,rr*.27,0,an,an+1.5);ctx.stroke()}ctx.restore();
  B.map(b=>[b,onde(b,k,t)]).sort((u,v)=>u[1].y-v[1].y).forEach(([b,o])=>{const tapa=o.fundo&&Math.abs(o.x-CX)<RX*.62&&o.y>CY-H*.93;bloco(b.i,o.x,o.y,b.w*(o.fundo?.8:1.06)*Math.min(1,o.s*3),o.an,tapa?0:o.s>0?1:0)})}});
 const poS=setInterval(()=>{if(P.length<130)poe({k:'h',x:CX+R(-RX,RX),y:CY-R(0,14),vx:R(-1.6,1.6),vy:R(-1.4,-.3),w:R(16,34),n:R(28,46)})},45);
 let ult=0;await anda(DUR,k=>{if(k-ult>.16){ult=k;treme(0)}corpo(a.m,a.dx*.02,2+R(-.5,.5),1.03)});clearInterval(poS);Cena.monstro(0,.05,.08);
 // desabam: param no alto um instante e caem juntos
 cai=1;const t=performance.now()/1000-t0,Q=B.map(b=>{const o=onde(b,1,t);return{...b,x0:o.x,y0:o.y,x1:CX+R(-RX*.62,RX*.62),y1:a.y2+R(-H*.05,H*.26),a0:o.an}});let ch=0;
 poe({k:'x',x:0,y:0,n:400,fn(p){if(fim)return p.t=p.n;const k=ch;Q.forEach(b=>{const z=k*k*k,s=Math.sin(Math.min(1,k*1.6)*3.14)*H*.10;bloco(b.i,b.x0+(b.x1-b.x0)*z,b.y0+(b.y1-b.y0)*z-s*(1-z),b.w,b.a0+b.v*k*.5,1)})}});
 await anda(300,k=>{ch=k});fim=1;toca('b3',Xa(a));
 // depois do choque os blocos quicam, espalham no chão e somem
 Q.forEach(b=>{let vx=R(-3.4,3.4)+(b.x1-CX)*.05,vy=R(-5.5,-1.5),x=b.x1,y=b.y1,g=b.a0,q=0;const c=CY+R(-4,12);poe({k:'x',x:0,y:0,n:R(56,78),fn(p,k){vy+=.55;x+=vx;y+=vy;if(y>c){y=c;vy*=-.32;vx*=.55;if(++q>3)vy=0}else g+=vx*.035;bloco(b.i,x,y,b.w,g,k*3.2)}})});
 Cena.trava(65);await T(65);
 (async()=>{await anda(420,k=>{if(id!==vezCorpo)return;const z=1-sua(k);corpo(a.m,a.dx*.02*z,2*z,1+.03*z)});Cena.monstro(0,0,.05);golpeando--})()}

// o sopro bate no corpo: estoura ali mesmo, espalha e cai, sem cobrir a cena
function bateDrg(el,q,x,y,d){if(fvOk(el))return estouraDrg(el,q,x,y,d);const f=Math.min(1.5,.8+d*.04);Cena.golpe(q,x,y,COR[el],d*.6);treme(0);if(el===1)Ef.solta('exp1',x,y+6,5.5*f,{v:1.25,max:26});if(el===0)gota(x,y,22*f,16);
 // vento: arcos finos que giram e abrem em volta do ponto que levou o golpe
 if(el===2)for(let i=0;i<9;i++){const r0=R(10,20),r1=R(34,62)*f,a0=R(0,6.3),g=R(2,3.4),L=R(.7,1.5),ac=R(.45,.75),n=R(20,34);poe({k:'x',x:0,y:0,n,fn(p,q){const e=1-q,s=1-q*q,rr=r0+(r1-r0)*s;ctx.save();ctx.translate(x,y);ctx.scale(1,ac);ctx.globalAlpha=Math.min(1,e*5)*q*.6;ctx.strokeStyle=i%3?'#dffaf4':'#9fe6d8';ctx.lineWidth=.8+1.8*q;ctx.lineCap='round';ctx.beginPath();ctx.arc(0,0,rr,a0+g*s,a0+g*s+L);ctx.stroke();ctx.restore()}})}
 for(let i=0;i<16*f;i++){const an=R(-2.9,-.25),v=R(2,6)*f;poe({k:['d','s','x','h'][el],x:x+R(-8,8),y:y+R(-8,8),vx:Math.cos(an)*v,vy:Math.sin(an)*v,g:[.32,.12,0,.36][el],c:el===1?um(['#ff9a3d','#ffd257','#ff5a24']):um(TOM[0]),w:el===3?R(14,26)*f:R(1.4,3.6),a:R(0,6),va:R(-.2,.2),n:R(20,36),fn:el===2?p=>{ctx.globalAlpha=.5*(1-p.t/p.n);ctx.strokeStyle='#e9fffa';ctx.lineWidth=1.4;ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(p.x-p.vx*4,p.y-p.vy*4);ctx.stroke()}:undefined})}
 if(el===3)for(let i=0;i<9;i++)poe({k:'h',x:x+R(-18,18),y:y+R(-12,14),vx:R(-1.4,1.4),vy:R(-1.2,-.2),w:R(18,34)*f,n:R(34,54)});if(el===1)brasa(x,y,22*f,12)}
// na luta o dragão fica tenso: cabeça baixa seguindo o outro, peso trocando de pata, asa armada. batida grande só na entrada
let prox=0;setInterval(()=>{const mo=E?.mon,n=performance.now();if(!mo||!ehDrg(mo)||calmo||document.hidden||golpeando||!usaGL()||!Cena.monstro)return prox=Math.max(prox,n+900);if(n<prox)return;prox=n+R(2400,4200);const v=vezCorpo,ok=f=>()=>{if(E?.mon===mo&&!golpeando&&v===vezCorpo)f()},seq=L=>L.forEach(([t,f])=>setTimeout(ok(f),t));
 um([()=>seq([[0,()=>{Cena.monstro(null,.10,.13);Cena.peso(-.02)}],[1700,()=>{Cena.monstro(null,0,.05);Cena.peso(0)}]]),()=>seq([[0,()=>Cena.peso(.022)],[1300,()=>Cena.peso(-.014)],[2500,()=>Cena.peso(0)]]),()=>seq([[0,()=>Cena.monstro(null,.22,-.03)],[900,()=>Cena.monstro(null,.04,.10)],[2100,()=>Cena.monstro(null,0,.05)]])])()},250);
// entrada: desce com as asas erguidas, uma batida só, larga e pesada, pousa e ruge
async function chegaDrg(mo,q){carregaFV(mo.el);if(mo.el0!=null)carregaFV(mo.el0);const id=++vezCorpo,vale=()=>E?.mon===mo&&id===vezCorpo;golpeando++;try{Cena.monstro(0,1.1,-.06);corpo(q,0,-54,1);await anda(330,k=>vale()&&corpo(q,0,-54+4*k,1));if(!vale())return;Cena.monstro(0,-1,0);toca('asa',naTela(ponto('mon')[0]));await anda(430,k=>vale()&&corpo(q,0,-50*(1-k*k),1));if(!vale())return;corpo(q,0,0,1);treme(0);toca('passo');const[x]=ponto('mon'),r=$('mon').getBoundingClientRect(),y=r.bottom-app.getBoundingClientRect().top+r.height*.5;for(let i=0;i<12;i++)poe({k:'h',x:x+R(-70,70),y:y-R(0,8),vx:R(-2.2,2.2),vy:R(-.9,-.1),w:R(18,36),n:R(32,54)});
  Cena.monstro(0,.25,-.13);await T(240);if(!vale())return;toca('dr'+(mo.el0??mo.el),naTela(x));Cena.monstro(1,.35,.12);await T(820);if(!vale())return;Cena.monstro(0,0,.05)}finally{golpeando--;if(id===vezCorpo)corpo(q,0,0,1)}}
async function bote(mo,q,forca){"""),
 
 ("if(usaGL())setTimeout(()=>id===vezCorpo&&Cena.monstro(0,0),260);impactaMago(el,q,x2,y2,forca)","if(usaGL()&&ehDrg(mo)&&Ef.ok)return bateDrg(el,q,x2,y2,forca);if(usaGL())setTimeout(()=>id===vezCorpo&&Cena.monstro(0,0),260);impactaMago(el,q,x2,y2,forca)"),
 ("poe({k:'g',x,y,c:COR[e],w:120*f,cresce:1,n:16});\n if(e===2)","poe({k:'g',x,y,c:COR[e],w:58*f,cresce:1,n:12});\n if(e===2)"),
 ("if(ehDrg(mo)&&usaGL()){toca('dr'+(mo.el0??el),naTela(x));Cena.monstro(1,1);setTimeout(()=>E?.mon===mo&&Cena.monstro(null,-.7),420);setTimeout(()=>E?.mon===mo&&Cena.monstro(0,0),1100);vivoD(mo)}","if(ehDrg(mo)&&usaGL()){vivoD(mo);chegaDrg(mo,q==='eu'?'ele':'eu');return}"),
 ("const a={m,x1,y1,","const a={q,m,x1,y1,"),
])
_f='/home/user/duelo/index.html';_t=open(_f).read();assert _t.count('//GOLPES')==1;
_s='toca=function(n,x=.5,v=1,r=1){';assert _t.count(_s)==1;
import json as _j
_P={k:_j.load(open(f'arte/junta_{n}.json')) for k,n in(('celestial','c'),('abissal','a'))}
for _k,_fe,_pp in(('celestial',.60,[.36,.16,.22]),('abissal',.60,[.36,.16,.22])):
    _q=_P[_k];_q['fecha']=_fe;_q['proprio']=1;_q['fogo']=False;_q['J']['pp']=_pp;_q.pop('lar')
def _r(a,b):
    global _t;assert _t.count(a)==1,(_t.count(a),a[:90]);_t=_t.replace(a,b)
_r('async function sopro(mo,fo){const d=DRA','const PTM='+_j.dumps(_P,separators=(',',':'))+';\nasync function soproV(mo,fo){const d=DRA')
_r('async function puxaAr(mo){const d=DRA','async function puxaArV(mo){const d=DRA')
_r('let arT=0;const arD=mo=>{','let arT=0;const arDV=mo=>{');_r('1.07-.07*k));arD(mo)}','1.07-.07*k));arDV(mo)}')
_r('return{img:d.img,rig:d.rig,peso:.6,lento:.85,f:FIG[d.img],lado:1,manto:-3,esc:1,','return{img:d.img,rig:d.rig,pt:PTM[mo.dr],peso:.6,lento:.85,f:FIG[d.img],lado:1,manto:-3,esc:ESCP,')
_r("toca('rugido');treme(1);msg(`<b style=\"color:${d.cor}\">${nm}</b>Ele não tem","carregaFV(ELP[mo.dr]);if(usaGL()&&!calmo){vivoP(mo);chegaDrg(mo,'ele')}else{toca('rugido');treme(1)}msg(`<b style=\"color:${d.cor}\">${nm}</b>Ele não tem")
_r('async function chegaDrg(mo,q){carregaFV(mo.el);if(mo.el0!=null)','async function chegaDrg(mo,q){carregaFV(mo.dr?ELP[mo.dr]:mo.el);if(mo.el0!=null)')
_r("toca('dr'+(mo.el0??mo.el),naTela(x));Cena.monstro(1,.35,.12)","toca(mo.dr?'rugido':'dr'+(mo.el0??mo.el),naTela(x));Cena.monstro(1,.35,.12)")
_r('if(!mo||!ehDrg(mo)||calmo||document.hidden||golpeando','if(!mo||!(ehDrg(mo)||mo.dr&&!mo.ar)||calmo||document.hidden||golpeando')
_t=_t.replace('const PTM=','const ESCP=1.12;const PTM=',1)
_t=_t.replace(_s,_s+'/* som nunca derruba a luta */if(!Number.isFinite(x))x=.5;if(!Number.isFinite(v))v=1;if(!Number.isFinite(r))r=1;');open(_f,'w').write(_t.replace('//GOLPES',open('golpes.js.txt').read()))
# camada de trás na cena: o que é desenhado nela fica atrás da criatura, com a cor final igual à da camada da frente
_c='/home/user/duelo/cena.js';_t=open(_c).read()
for _a,_b in[("uniform vec4 Sa,Sb;","uniform vec4 Sa,Sb;uniform sampler2D Tr;uniform vec3 To;uniform vec4 Fr,Fl;"),
 ("b=mix(b,Lc[3],Cl.z);O=vec4(b,1);}`","b=mix(b,Lc[3],Cl.z);if(To.x>.5&&(q.x-To.y)*To.z>=0.){vec4 k=texture(Tr,vec2(q.x,1.-q.y))*(1.-(To.x<1.5?x.a:y.a)*(1.-dentro(vec2(q.x,1.-q.y))));b=b*(1.-k.a)+k.rgb;}O=vec4(b,1);}`"),
 ("void main(){vec2 s=vec2(V.x","""/* dentro da boca: círculo da bola, só abaixo da linha dos dentes de cima */
float dentro(vec2 p){if(Fr.z<=0.)return 0.;float d=length((p-Fr.xy)*vec2(1.,Fr.w)),l=mix(Fl.y,Fl.w,(p.x-Fl.x)/(Fl.z-Fl.x));return (1.-smoothstep(Fr.z*.96,Fr.z*1.04,d))*smoothstep(-.002,.004,p.y-l);}
void main(){vec2 s=vec2(V.x"""),
 ("let Tv=0,","let Tr=null,Tt=null,Tv=0,"),
 ("gl.drawArrays(gl.TRIANGLE_STRIP,0,4);if(extra","pintaTr();gl.drawArrays(gl.TRIANGLE_STRIP,0,4);if(extra"),
 ("function passo(){","""// se o dono da camada parar de atualizar, ela some sozinha
function pintaTr(){if(Tr&&performance.now()-Tr.t>400)Tr=null;gl.uniform1i(u('Tr'),11);if(!Tr){gl.uniform3f(u('To'),0,0,0);return}gl.activeTexture(gl.TEXTURE11);if(!Tt||Tt.g!==gl){Tt={g:gl,t:gl.createTexture(),w:0,h:0};gl.bindTexture(gl.TEXTURE_2D,Tt.t);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b)}gl.bindTexture(gl.TEXTURE_2D,Tt.t);
 if(Tr.novo){Tr.novo=0;const f=gl.getParameter(gl.UNPACK_FLIP_Y_WEBGL),p=gl.getParameter(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL),c=Tr.c;gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);if(Tt.w!==c.width||Tt.h!==c.height){Tt.w=c.width;Tt.h=c.height;gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c)}else gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,c);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,f);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,p)}
 gl.uniform3f(u('To'),Tr.q==='eu'?1:2,Tr.x,Tr.s);const f=Tr.f;gl.uniform4f(u('Fr'),f?f[0]:0,f?f[1]:0,f?f[2]:0,f?f[3]:1);if(f)gl.uniform4f(u('Fl'),f[4],f[5],f[6],f[7])}
function passo(){"""),
  # enquanto a camada está em uso é ela que manda pintar, para a frente e o fundo saírem no mesmo quadro, sem emenda
 ("mov=extra?.vivos||","mov=Tr||extra?.vivos||"),("treme=treme.map(x=>-x*.78);pintaCena()}","treme=treme.map(x=>-x*.78);if(Tr&&n-Tr.t>400)Tr=null;Tr||pintaCena()}"),
 (" trava(ms){"," tras(c,x,s,q,f){const u=Tr;Tr=c?{c,x,s,q,f,t:performance.now(),novo:1}:null;if(Tr)pintaCena();if(Tr||u)roda()},\n trava(ms){")]:
    assert _t.count(_a)==1,(_t.count(_a),_a[:60]);_t=_t.replace(_a,_b)
open(_c,'w').write(_t)
print('vivo certo')

_c='/home/user/duelo/cena.js';_t=open(_c).read();_s="x.pt?(x.pt.fogo?-9:-8)";assert _t.count(_s)==1;open(_c,'w').write(_t.replace(_s,"x.pt?(x.pt.proprio?-7.8:x.pt.fogo?-9:-8)"))
