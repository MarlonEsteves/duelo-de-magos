// Cena do duelo: pinturas iluminadas ao vivo pela placa gráfica. Coordenadas da cena: 400 de largura, y de -140 a 260 (chão), as mesmas do SVG por cima.
// Sem WebGL2 ou sem as imagens, Cena.ok fica falso e o jogo usa o desenho em SVG.
window.Cena=(()=>{const calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
const VS=`#version 300 es
in vec2 p;out vec2 q;void main(){q=p;gl_Position=vec4(p*2.-1.,0,1);}`;
const FS=`#version 300 es
precision highp float;in vec2 q;out vec4 O;
uniform vec2 R;uniform float T,L,Es;uniform vec4 V;uniform sampler2D F,A,B,Am,Bm,Ka,Kb;uniform vec4 Ha,Hb,Ja,Jb;
uniform vec4 Pc,Jc,Hc,Aw,Ae,Ra,Rb,Rc;uniform vec2 Tc;uniform vec3 Cc;uniform sampler2D C0,C1,C2;uniform vec4 Pa,Pb,Au,Av;uniform vec4 Ac,Ad;uniform vec4 Ga,Gb;uniform vec2 Ta,Tb;uniform vec3 Ca,Cb;uniform vec4 Lu[4];uniform vec3 Lc[4];uniform vec4 Cl;uniform vec3 Bf;uniform vec4 Br;
uniform vec4 Oa[27];uniform vec3 Ob[27];uniform vec4 Rq[3],Bc;uniform vec4 Pq[3];uniform float Pv[3];int Jo=0;vec4 Rz;uniform sampler2D Bo;uniform vec3 Vs;uniform vec4 Sa,Sb;uniform sampler2D Tr;uniform vec3 To;uniform vec4 Fr,Fl;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*no(p);p=p*2.03+17.;a*=.5;}return s;}
vec2 vo(vec2 p){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 g=vec2(x,y),o=vec2(h1(i+g),h1(i+g+7.7))-f+g;float d=dot(o,o);if(d<a){b=a;a=d;}else if(d<b)b=d;}return vec2(sqrt(a),sqrt(b));}
// luzes da cena sobre um ponto s com normal n
// l = pé e ponta do cajado; c = cor e força (o tamanho vem do cajado)
vec3 aura(vec2 s,vec4 l,vec4 c){if(c.w<.01)return vec3(0);vec2 e=l.zw-l.xy,q=s-l.xy;float t=length(e),h=clamp(dot(q,e)/(t*t),0.,1.),r=t*c.w*.17;/* aura forte */vec2 d=q-e*h;float w=sin(h*17.-T*3.1+sin(h*7.+T*1.7)*1.6)*.5+.5,f=length(d)/(r*(.55+.55*w*(1.-h*.35)+.75*smoothstep(.72,1.,h)));
 return c.rgb*(exp(-f*f*1.15)*1.05+exp(-f*.9)*.34)*(.6+.4*h);}
vec3 sobre(vec3 b,vec3 u){float m=min(1.,max(u.r,max(u.g,u.b)));b*=1.-.8*m;return 1.-(1.-min(b,1.))*(1.-min(u,.97));}
// q = pé e altura do mago; c = cor da classe e força
vec3 porte(vec2 s,vec4 q,vec4 c){if(c.w<.01)return vec3(0);float h=(q.y-s.y)/q.z;if(h<-.1||h>1.5)return vec3(0);float x=(s.x-q.x)/q.z,a=x*9.,on=sin(a+h*7.-T*2.3+sin(h*5.-T*1.3)*1.4)*.5+.5,lg=.235*(1.-.42*smoothstep(.35,1.15,h))*(.86+.3*on*c.w),f=x/lg,topo=smoothstep(1.02+.3*c.w*on+.06,.7,h)*smoothstep(-.06,.12,h);
 return c.rgb*c.w*topo*(exp(-f*f*1.5)*.8+exp(-f*f*.45)*.22*(.5+on));}
vec3 luz(vec2 s,vec3 n,float k){vec3 c=vec3(0);for(int i=0;i<4;i++){if(Lu[i].w<.01)continue;vec3 d=vec3(Lu[i].xy-s,Lu[i].z);float r=length(d);c+=Lc[i]*Lu[i].w*max(0.,dot(n,d/r)*.75+.25)/(1.+r*r/k);}return c;}
// o elemento vivo dentro do manto. v = claro e escuro pintado das dobras; devolve cor e, em a, o quanto brilha sozinho
vec4 elem(int e,vec2 u,float v){float d=smoothstep(.02,.85,v);
 if(e==0){vec2 w=u*vec2(5.,6.);w.y-=T*.32;w+=vec2(fb(w+T*.25),fb(w-T*.2))*1.3;float c=1.-vo(w*1.5).x;c=pow(max(c,0.),5.);vec3 k=mix(vec3(.01,.07,.22),vec3(.06,.42,.85),d);k+=vec3(.45,.85,1.)*c*(.35+d*.9);k+=vec3(.8,.95,1.)*smoothstep(.72,1.,v)*.5;return vec4(k,.25+c*.4);}
 if(e==1){vec2 w=u*vec2(6.,4.);w.y+=T*1.15;float f=fb(w+fb(w*1.7+T*.4)*1.5);float g=f*.75+(1.-u.y)*.55+d*.25-.28;vec3 k=mix(vec3(.12,.012,.01),vec3(.85,.13,.02),smoothstep(.12,.5,g));k=mix(k,vec3(1.,.5,.06),smoothstep(.45,.74,g));k=mix(k,vec3(1.,.9,.5),smoothstep(.74,1.,g));return vec4(k*(.45+d*.8),.35+smoothstep(.35,.8,g)*.65);}
 if(e==2){vec2 w=u*vec2(3.2,5.5);float a=T*.5;w+=vec2(sin(w.y*1.4+a*2.),0.)*.55;float s=fb(vec2(w.x*1.2-a*1.6,w.y*3.+sin(w.x*2.+a)));float l=smoothstep(.5,.62,s)*smoothstep(.78,.6,s);vec3 k=mix(vec3(.1,.3,.31),vec3(.5,.8,.78),d);k+=vec3(.75,1.,.95)*l*.5;return vec4(k,.18+l*.55);}
 vec2 c=vo(u*vec2(7.,9.));float r=smoothstep(.03,.12,c.y-c.x),n=fb(u*24.);vec3 k=mix(vec3(.13,.08,.04),vec3(.72,.5,.25),d)*(.65+n*.7);k=mix(k,vec3(.3,.42,.14),smoothstep(.56,.7,fb(u*7.+3.))*.6*d);float p=.6+.4*sin(T*1.6+u.y*9.);vec3 g=vec3(1.,.62,.15)*p;return vec4(mix(g,k*(.55+.45*r),r),(1.-r)*.8);}
// nível de detalhe calculado à mão: evita linhas nas bordas dos recortes
float gPx,Lz;vec4 tl(sampler2D S,vec2 u){return textureLod(S,u,Lz);}
// cajado: pintura à parte, presa na mão. J: mão (x, altura), inclinação, tamanho; I: largura/altura, onde a mão segura, brilho do cristal, 1 se houver
vec4 caj(sampler2D K,vec4 J,vec4 I,vec2 p){if(I.w<.5)return vec4(0);vec2 d=p-J.xy;float c=cos(J.z),e=sin(J.z);d=vec2(c*d.x+e*d.y,-e*d.x+c*d.y)/J.w;vec2 k=vec2(d.x/I.x+.5,1.-(d.y+I.y));if(k.x<.01||k.x>.99||k.y<.005||k.y>.995)return vec4(0);return tl(K,k);}
vec4 fig(sampler2D X,sampler2D M,sampler2D K,vec4 J,vec4 I,vec4 P,vec4 G,vec2 E,vec3 ce,vec2 s,vec2 bz,out float ag){Lz=max(0.,log2(720.*gPx/P.z));
 // P: x, chão, altura, lado (1 olha para a direita). G: empurrão, clarão, respiro, inclinação
 ag=0.;vec2 l=vec2((s.x-P.x-G.x)*P.w,P.y-s.y);l.x-=l.y*G.w*.01;float H=P.z*(E.x<-7.5?1.:1.+.012*sin(T*1.7+P.x));vec2 u=vec2(l.x/(H*E.y)+.5,l.y/H);
 if(u.x<-.15||u.x>1.15||u.y<-.05||u.y>1.2)return vec4(0);
 float bx=1.-u.y,m0=tl(M,vec2(u.x,bx)).r,at=smoothstep(.62,.02,u.y);
 u.x+=(sin(T*1.5+u.y*7.+P.x)*.012+sin(T*2.3+u.y*12.)*.005)*at*(.35+m0)*step(-1.5,E.x);if(E.x>-7.5)u.x+=sin(T*1.1+P.x)*.0035*u.y;
 // monstro vivo: respira, balança, mexe cabeça, cauda, asas ou tentáculos. E.x = -2 comum, -3 com asas, -4 tentáculos; menos 3 se for de fogo
 float fo=E.x<-8.5?1.:0.,asa=0.;bool bon=E.x<-7.5;if(E.x<-1.5&&!bon){float kd=-2.-E.x;if(kd>2.5){fo=1.;kd-=3.;}float pf=smoothstep(.1,.42,u.y),dx=u.x-.5,o=smoothstep(.16,.5,abs(dx))*(kd>1.5?smoothstep(.02,.25,u.y):pf),sd=sign(dx),re=sin(T*2.1);
  // esqueleto: cada junta gira a sua parte em volta de um ponto (pescoço, ombro, raiz da asa, da cauda). Os pés não saem do lugar
  {vec4 q=Pq[Jo];if(q.z>0.){float e=Pv[Jo];vec2 d=(u-q.xy)/q.zw;float f=exp(-dot(d,d)*1.3);u.y-=.0075*e*smoothstep(q.y-q.w*1.4,q.y+q.w*.6,u.y)*smoothstep(q.x+q.z*3.,q.x+q.z*1.6,u.x);u-=(u-q.xy)*f*.075*e;}}
  {float q=smoothstep(.06,.62,u.y);u.x-=Rz.x*q;u.y/=1.+Rz.y*smoothstep(0.,.3,u.y)+.02;u.y*=1.02;u.x=.5+(u.x-.5)*(1.-Rz.z*smoothstep(.3,.55,u.y)*smoothstep(.95,.62,u.y)*smoothstep(.45,.1,abs(u.x-.5)));
   vec2 z=vec2(u.x*E.y,u.y);for(int i=0;i<9;i++){vec4 a=Oa[i+Jo*9];vec3 b=Ob[i+Jo*9];float sg=0.,cau=0.;if(b.x>25.){b.x-=30.;sg=1.;cau=1.;}else if(b.x>15.){b.x-=20.;sg=-1.;}else if(b.x>5.){b.x-=10.;sg=1.;}if(b.x<=0.)continue;vec2 d=a.zw-a.xy;float k=dot(z-a.xy,d)/dot(d,d);float f=length(z-a.xy-d*clamp(k,0.,1.));float w=smoothstep(b.x,b.x*.45,f)*smoothstep(-.05,.75,k);if(cau>.5)w*=1.-smoothstep(.70,.78,z.x/E.y)*(1.-smoothstep(.60,.72,z.y));if(w<=0.)continue;if(sg!=0.){asa=max(asa,w);}float g=-(b.y+b.z*(k-.5))*w,C=cos(g),S=sin(g);vec2 v=z-a.xy;z=a.xy+vec2(C*v.x-S*v.y,S*v.x+C*v.y);}u=vec2(z.x/E.y,z.y);}
  if(kd>1.5){float o2=smoothstep(.14,.4,abs(u.x-.5));u.x+=sin(T*1.5+u.y*8.+dx*7.)*.02*o2;u.y+=sin(T*1.8+dx*13.)*.02*o2*smoothstep(.02,.3,u.y);}
  if(fo>.5)u+=vec2(no(vec2(u.x*22.,u.y*16.-T*4.))-.5,no(vec2(u.x*18.+7.,u.y*14.-T*4.6))-.5)*vec2(.016,.026)*smoothstep(.35,.95,u.y+o*.4);bx=1.-u.y;}
 // o braço do cajado sobe e avança: a pintura estica em volta da mão
 vec2 pc=vec2((u.x-.5)*E.y,u.y);if(I.w>.5){float bw=smoothstep(.36,.05,length((pc-J.xy-bz*.5)*vec2(1.,.9)));u-=bz*bw/vec2(E.y,1.);bx=1.-u.y;J.xy+=bz;}
 vec2 t=vec2(u.x,bx);if(t.x<.002||t.x>.998||t.y<.002)t=vec2(0.);
 int e=int(E.x);vec4 c=tl(X,t);if(E.x<-1.5&&Rz.w>.004){vec2 w=(t-Bc.xy)/Bc.zw;if(w.x>0.&&w.x<1.&&w.y>0.&&w.y<1.)c=mix(c,tl(Bo,w),Rz.w);}vec4 m=tl(M,t);if(t.y>.999)c.a=0.;
 float k=.012;vec4 cj=caj(K,J,I,pc);vec3 n=normalize(vec3((tl(M,t-vec2(k,0)).g-tl(M,t+vec2(k,0)).g)*P.w,tl(M,t-vec2(0,k)).g-tl(M,t+vec2(0,k)).g,.55));n.xy+=vec2((tl(M,t-vec2(.004,0)).b-tl(M,t+vec2(.004,0)).b)*P.w,tl(M,t-vec2(0,.004)).b-tl(M,t+vec2(0,.004)).b)*.8;n=normalize(n);
 vec3 al=c.a>.01?pow(c.rgb/c.a,vec3(.8)):vec3(0);al=max(mix(vec3(dot(al,vec3(.33))),al,1.15),0.);float br=0.;if(fo>.5){float q=smoothstep(.35,.75,al.r-al.b);br=q*(.5+.5*no(vec2(u.x*9.,u.y*9.-T*3.2)));al*=1.+q*.45*(no(vec2(u.x*7.,u.y*7.-T*3.))-.25);}
 if(m.r>.02){float v=m.b;vec4 f=e<0?vec4(mix(vec3(.07,.06,.12),vec3(.47,.43,.62),smoothstep(.02,.9,v)),0.):elem(e,vec2(u.x,u.y),v);al=mix(al,f.rgb,m.r);br=f.a*m.r;
  float nl=e<0?0.:floor(fract(E.x)*5.);if(nl>.5){vec2 q1=vec2(.010/E.y,.010),q2=q1*2.3,q3=q1*(3.6+nl*.5);
   #define viz(q) min(min(tl(M,t+vec2(q.x,0)).r,tl(M,t-vec2(q.x,0)).r),min(tl(M,t+vec2(0,q.y)).r,tl(M,t-vec2(0,q.y)).r))
   float a1=viz(q1),a2=viz(q2),a3=viz(q3),bd=m.r*(1.-smoothstep(.25,.7,a1)),f2=smoothstep(.6,.9,a2)*(1.-smoothstep(.25,.7,a3)),bri=.55+.9*v+.5*pow(max(0.,sin(u.y*9.+u.x*7.-T*1.6)),12.);
   vec3 me=nl<3.5?vec3(1.,.74,.27):vec3(1.,.86,.5);al=mix(al,me*bri,bd*(nl<1.5?.7:.95));br=max(br,bd*(.15+nl*.13));
   if(nl>.5){vec2 g=fract(vec2(u.x*E.y,u.y)*(26.-nl))-.5;float z=smoothstep(.36,.22,abs(g.x)+abs(g.y))*f2;float pu=.75+.25*sin(T*2.4+u.y*10.);al=mix(al,mix(me,ce*1.3+.15,nl>2.5?.75:.2)*(nl>2.5?1.25*pu:bri),z*.9);br=max(br,z*max(.6,nl-1.)*.3);}
   if(nl>.5&&Jo!=1){vec2 g=vec2((u.x-.6)*E.y,u.y-.5);float d=length(g),an=atan(g.y,g.x),R0=.062+.011*nl,li=smoothstep(.006,.002,abs(d-R0))+smoothstep(.005,.0015,abs(d-R0*.8))*.7,es=abs(cos(an*(nl>3.5?4.:2.)+T*.25));li+=smoothstep(.007,.0015,abs(d-R0*(.28+.42*es)))*.9;if(nl>3.5)li+=smoothstep(.02,.0,abs(d-R0*1.22)*step(.6,sin(an*12.-T*.5)))*step(R0*1.1,d)*step(d,R0*1.34)*.8;li=min(1.,li)*m.r;float pu=.8+.3*sin(T*2.1);al=mix(al,mix(me,ce,.35)*1.35*pu+.15,li*.92);al+=ce*exp(-d*d/(R0*R0)*.9)*m.r*.3*pu*max(.6,nl-2.);br=max(br,li*.95);}
   if(nl>3.5){float ra=pow(max(0.,sin(u.x*22.+fb(vec2(u.x*6.,u.y*3.-T*.5))*6.)),7.)*smoothstep(.0,.5,u.y)*(.5+.5*sin(T*1.3+u.y*6.));al+=(ce*.6+.25)*ra*m.r*.55;br=max(br,ra*m.r*.5);}}}
 vec3 am=L<.5?vec3(.6,.75,.92):L<1.5?vec3(1.,.8,.7):vec3(.85,.6,.62);vec3 lt=am*1.32+luz(s,n,2600.)*1.15;/* os dois dragões principais guardam a própria cor em qualquer arena */if(E.x<-7.5&&E.x>-7.9)lt=mix(vec3(dot(lt,vec3(.3,.45,.25))),lt,.24);vec3 o=al*lt;if(asa>.01){vec3 q=vec3(0);for(int i=0;i<4;i++){float d=length(Lu[i].xy-s);q+=Lc[i]*Lu[i].w*exp(-d*d/11000.);}float fi=smoothstep(.16,.5,dot(al,vec3(.3,.5,.2)));o+=al*q*fi*asa*.85;}o=mix(o,al*1.25,br*.75);
 float ri=pow(1.-clamp(n.z,0.,1.),2.)*max(0.,-n.y*.6+.5);o+=(L<.5?vec3(.35,.75,.9):L<1.5?vec3(1.,.6,.3):vec3(1.,.32,.15))*ri*(E.x<-7.5?.16:.55);if(E.x<-7.5){float lu=dot(o,vec3(.3,.59,.11));o=mix(vec3(lu),o,1.08);o=max(o-.045,0.)*1.07;}
 // contorno do elemento fora do corpo: labaredas, névoa, brisa
 float a=c.a;if(e>=0&&m.a<2.){float w=0.;for(int i=1;i<6;i++){float z=float(i)*.022;vec2 d=e==1?vec2((no(vec2(u.x*16.+float(i),u.y*9.-T*2.6))-.5)*.05,z*1.15):e==2?vec2(sin(T*1.5+u.y*9.+z*20.)*z*1.1,z*.25):vec2(sin(float(i)*2.4+T)*z*.55,cos(float(i)*2.4+T)*z*.5);vec2 y=t+d;if(y.y<1.&&y.x>0.&&y.x<1.)w=max(w,tl(M,y).r*(1.-float(i)/6.5));}
  w*=1.-a;float nz=fb(vec2(u.x*11.,u.y*8.-T*(e==1?2.1:.5)));if(e==1)w*=smoothstep(.28,.62,nz+w*.35);else w*=.45*nz;w*=.8+.16*floor(fract(E.x)*5.);ag=w;vec3 kc=e==1?mix(vec3(.9,.14,.02),vec3(1.,.72,.2),w):ce;o=mix(kc*1.1,o,a);a=max(a,min(1.,w*(e==1?1.25:.8)));if(e==1)ag=w*.7;}
 if(cj.a>.01){vec3 kk=cj.rgb/cj.a,kn=normalize(vec3(dot(caj(K,J,I,pc-vec2(.004,0)).rgb-caj(K,J,I,pc+vec2(.004,0)).rgb,vec3(.53))*P.w,0.,.8));vec3 ko=kk*(am*.95+luz(s,kn,2600.)*.9);float mao=smoothstep(.043,.034,length((pc-J.xy)*vec2(1.,1.15)))*c.a;float ka=cj.a*(1.-mao);o=mix(o,ko,ka);a=max(a,ka);}
 o=mix(o,vec3(1.25),G.y*max(c.a,cj.a));return vec4(o,a);}
float vulto(sampler2D M,vec4 P,vec2 E,vec2 s){Lz=2.;float y=(s.y-P.y+5.)/P.z*3.1;if(y<-.03||y>1.)return 0.;vec2 u=vec2((s.x-P.x-y*26.*P.w*-1.)*P.w/(P.z*E.y)+.5,1.-max(y,0.));if(u.x<0.||u.x>1.)return 0.;return tl(M,u).a*(1.-y*.75);}
float toque(sampler2D M,vec4 P,vec2 E,vec2 s,float lift){float y=(s.y-P.y)/P.z;if(abs(y)>.09)return 0.;Lz=3.5;vec2 u=vec2((s.x-P.x)*P.w/(P.z*E.y)+.5,.0);if(u.x<.02||u.x>.98)return 0.;float a=0.;a+=tl(M,vec2(u.x,.985)).a;a+=tl(M,vec2(u.x,.96)).a*.8;a+=tl(M,vec2(u.x,.92)).a*.5;return min(1.,a*.75)*exp(-y*y/(y<0.?.0009:.0004))/(1.+lift*.06);}
uniform vec3 Al2;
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
/* dentro da boca: círculo da bola, só abaixo da linha dos dentes de cima */
float dentro(vec2 p){if(Fr.z<=0.)return 0.;float d=length((p-Fr.xy)*vec2(1.,Fr.w)),l=mix(Fl.y,Fl.w,(p.x-Fl.x)/(Fl.z-Fl.x));return (1.-smoothstep(Fr.z*.96,Fr.z*1.04,d))*smoothstep(-.002,.004,p.y-l);}
void main(){vec2 s=vec2(V.x+q.x*V.z,V.y+(1.-q.y)*V.w);
 gPx=length(dFdx(s));vec2 f=(s-Bf.xy)/Bf.z+.5+Cl.xy*.006;float hz=Bf.y;
 vec3 b=texture(F,clamp(f,.001,.999)).rgb;
 // névoa e nuvens que andam, tremor de calor no vulcão
 float ch=smoothstep(hz+2.,hz+34.,s.y);if(L>1.5)b=texture(F,clamp(f+vec2(0,(no(vec2(f.x*40.,f.y*30.-T*2.))-.5)*.0035*(1.-ch)),.001,.999)).rgb;
 float ne=fb(vec2(s.x*.012+T*.05,s.y*.03-T*.01));b+=(L<.5?vec3(.25,.5,.55):L<1.5?vec3(.65,.38,.2):vec3(.5,.13,.06))*smoothstep(.42,.85,ne)*smoothstep(hz-90.,hz,s.y)*(1.-ch*.7)*.4;
 // chão recebe a luz das magias e a sombra dos magos
 vec3 g=luz(s,normalize(vec3(0,-.75,.66)),1700.);b=pow(b,vec3(L<.5?.84:L<1.5?1.:.78))*((L<.5?1.16:L<1.5?.94:1.2)+g*mix(.35,1.5,ch));b+=g*.05*ch;
 {vec4 qa=Pa,qb=Pb;qa.y+=Al2.x;qb.y+=Al2.y;b*=1.-.5*max(vulto(Am,qa,Ta,s),vulto(Bm,qb,Tb,s));b*=1.-.72*max(toque(Am,qa,Ta,s,Al2.x),toque(Bm,qb,Tb,s,Al2.y));}
 // o círculo do chão acende quando há golpe ou magia
 vec2 c=(s-vec2(200.,mix(hz,Pa.y,.45)))/vec2(150.,34.);float r=length(c),an=atan(c.y,c.x);float w=fwidth(r)*1.4;b+=(L<.5?vec3(.25,.95,.85):L<1.5?vec3(1.,.72,.25):vec3(1.,.3,.1))*(smoothstep(w,0.,abs(r-1.)-.006)+smoothstep(w,0.,abs(r-.82)-.003)*.7+step(.84,r)*step(r,.98)*smoothstep(.55,.7,no(vec2(an*17.+T*.5,3.)))*.45)*Cl.w*.8;
 float ga,gb;Jo=0;Rz=Rq[0];vec4 x=fig(A,Am,Ka,Ja,Ha,Pa,Ga,Ta,Ca,s,Br.xy,ga);Jo=1;Rz=Rq[1];vec4 y=fig(B,Bm,Kb,Jb,Hb,Pb,Gb,Tb,Cb,s,Br.zw,gb);{b=1.-(1.-min(b,1.))*(1.-min(porte(s,Pb,Rb),.9));vec3 u=aura(s,Av,Ad);b=sobre(b,u);b=mix(b,y.rgb+u*.3,y.a);}b+=Cb*gb*.6;{b=1.-(1.-min(b,1.))*(1.-min(porte(s,Pa,Ra),.9));vec3 u=aura(s,Au,Ac);b=sobre(b,u);b=mix(b,x.rgb+u*.3,x.a);}b+=Ca*ga*.6;
 if(Pc.z>0.){float gc;{vec4 qc=Pc;qc.y+=Al2.z;b*=1.-.72*toque(C1,qc,Tc,s,Al2.z);}Jo=2;Rz=Rq[2];vec4 y=fig(C0,C1,C2,Jc,Hc,Pc,vec4(0),Tc,Cc,s,vec2(0),gc);b=1.-(1.-min(b,1.))*(1.-min(porte(s,Pc,Rc),.9));vec3 u=aura(s,Aw,Ae);b=sobre(b,u);b=mix(b,y.rgb+u*.3,y.a)+Cc*gc*.6;}
 if(Sb.z>0.){vec4 k=sopro(s);b=mix(b,k.rgb,k.a);}
 // brilho no ar em volta de cada luz
 for(int i=0;i<4;i++)if(Lu[i].w>.01){float d=length(Lu[i].xy-s);b+=Lc[i]*Lu[i].w*(.17*exp(-d*d/900.)+.06*exp(-d*.028));}
 // partículas soltas no ar: vagalumes, poeira, brasas
 for(int i=0;i<16;i++){float k=float(i),v=.35+h1(vec2(k,1.))*.7;vec2 o=vec2(mod(h1(vec2(k,2.))*400.+sin(T*v+k)*22.+T*3.*v,400.),L>1.5?mod(260.-T*15.*v-k*37.,400.)-140.:150.+sin(T*v*.7+k*2.)*46.+h1(vec2(k,3.))*50.);float d=length(s-o);b+=(L<.5?vec3(.7,1.,.55):L<1.5?vec3(1.,.8,.45):vec3(1.,.42,.12))*exp(-d*d/2.2)*(.4+.6*sin(T*v*3.+k*5.));}
 b=clamp(b,0.,1.);b=mix(b,b*b*(3.-2.*b),.2);vec2 z=q-.5;b*=1.-.22*dot(z,z);b=mix(b,Lc[3],Cl.z);if(To.x>.5&&(q.x-To.y)*To.z>=0.){vec4 k=texture(Tr,vec2(q.x,1.-q.y))*(1.-(To.x<1.5?x.a:y.a)*(1.-dentro(vec2(q.x,1.-q.y))));b=b*(1.-k.a)+k.rgb;}O=vec4(b,1);}`;
let antes=false,extra=null,va,gl,cv,pr,U={},tex={},ok=false,vivo=0,est=null,t0=performance.now(),raf=0,ul=0,res=(navigator.deviceMemory||8)<=4?.8:1,mede=[],pronto={};
const lz=[[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0]],G={eu:[0,0,0,0],ele:[0,0,0,0]},Al={eu:[0,0,0,0],ele:[0,0,0,0]};const Ds={eu:[0,0,1],ele:[0,0,1]},Rg={boca:0,asa:0,b:0,a:0,vb:0,va:0,t:0},Gs={eu:[0,0,0],ele:[0,0,0]};const Bz={eu:null,ele:null};let Tr=null,Tt=null,Tv=0,clar=0,circ=0,treme=[0,0];
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)/255);
const sh=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(x));return x};
function liga(){cv=document.createElement('canvas');gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance'});if(!gl)return false;
 try{pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(pr))}catch(e){console.warn('cena',e.message);return false}
 gl.useProgram(pr);va=gl.createVertexArray();gl.bindVertexArray(va);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),gl.STATIC_DRAW);const a=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
 const meu=cv;cv.addEventListener('webglcontextlost',e=>{e.preventDefault();if(cv!==meu)return;ok=false;meu.remove();cv=null;extra=null;vz=null;pB=null;PZ.eu=PZ.ele=null;tex={};pronto={};U={};est=null;document.dispatchEvent(new Event('cena'))});return true}
const u=n=>U[n]??(U[n]=gl.getUniformLocation(pr,n));
const masc=i=>{const W=i.width>>1,H=i.height>>1,cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0,W,H);const im=x.getImageData(0,0,W,H),p=im.data,N=W*H,A=new Float32Array(N),B=new Float32Array(N);for(let k=0;k<N;k++)A[k]=p[k*4+3];
 const bor=(s,R)=>{const o=new Float32Array(N),m=2*R+1;for(let y=0;y<H;y++){let z=0;for(let q=-R;q<=R;q++)z+=q>=0&&q<W?s[y*W+q]:0;for(let q=0;q<W;q++){o[y*W+q]=z/m;z+=(q+R+1<W?s[y*W+q+R+1]:0)-(q-R>=0?s[y*W+q-R]:0)}}const f=new Float32Array(N);for(let q=0;q<W;q++){let z=0;for(let y=-R;y<=R;y++)z+=y>=0&&y<H?o[y*W+q]:0;for(let y=0;y<H;y++){f[y*W+q]=z/m;z+=(y+R+1<H?o[(y+R+1)*W+q]:0)-(y-R>=0?o[(y-R)*W+q]:0)}}return f};
 for(const[R,w]of[[4,.2],[10,.3],[21,.5]]){const f=bor(bor(A,R),R);for(let k=0;k<N;k++)B[k]+=f[k]*w}
 for(let k=0;k<N;k++){const a=A[k]/255,l=p[k*4]*.3+p[k*4+1]*.59+p[k*4+2]*.11;p[k*4]=0;p[k*4+1]=B[k]*a;p[k*4+2]=l;p[k*4+3]=A[k]}return im};
const carrega=n=>pronto[n]||(pronto[n]=new Promise((r,j)=>{let v=0;const g0=gl,pega=()=>{const i=new Image();i.onload=()=>{if(gl!==g0)return j();const t=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!/m\.webp$/.test(n));gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,/^n\d\dm/.test(n)?masc(i):i);gl.generateMipmap(gl.TEXTURE_2D);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);for(const w of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,w,gl.CLAMP_TO_EDGE);tex[n]={t,p:i.width/i.height};r()};i.onerror=()=>{if(++v<6&&gl===g0)setTimeout(pega,400*v*v);else{delete pronto[n];j()}};i.src='arte/'+n.replace(/^(n\d\d)m/,'$1').replace(/^(mago\d+)xm/,'$1m')+(v?'?v='+v:'')};pega()}));
// Vazio: textura transparente no lugar de quem ainda não chegou, para o resto da cena não travar
let vz=null;const Vazio=()=>{if(!vz){const x=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);vz={t:x,p:1}}return vz},tx=n=>tex[n]||Vazio();
const temBoca=e=>['eu','ele'].map(q=>e[q].boca&&e[q].img+'b.webp').find(Boolean);
const nomes=e=>[`fundo${e.pal??e.luta}.webp`,...(e.al?['eu','ele','al']:['eu','ele']).flatMap(q=>[e[q].img+'.webp',e[q].img+'m.webp',(e[q].caj?.img||e[q].img)+'.webp',...(e[q].boca?[e[q].img+'b.webp']:[])])];
// região da cena que aparece: igual ao preserveAspectRatio do SVG (xMidYMax slice)
const vista=(w,h)=>{const s=Math.max(w/400,h/400);return[200-w/s/2,260-h/s,w/s,h/s]};
// ponta do cajado agora, em coordenadas da cena, já com o gesto
function orbe(q,pe){const x=est?.[q],c=x?.caj;if(!c)return x?.orbe;const k=c.f,g=Gs[q]||[0,0,0],D=Ds[q]||[0,0,1],an=c.mao[2]+g[0],tam=c.mao[3],dx=pe?0:(k.orb[0]-.5)*k.lar*tam,dy=(pe?.04-c.pega:k.orb[1]-c.pega)*tam,co=Math.cos(an),z=Math.sin(an),h=x.h*D[2];return[x.x+D[0]+(c.mao[0]+g[1]+co*dx-z*dy)*h*x.lado,x.y+D[1]-(c.mao[1]+g[2]+z*dx+co*dy)*h]}
// posição de cada junta agora: um vaivém lento e irregular, cada parte no seu tempo, mais o que o golpe pede (boca e asas)
const osA=new Float32Array(108),osB=new Float32Array(81),rzQ=new Float32Array(12),vsQ=new Float32Array(3),QQ=['eu','ele','al'],Rs={};
const peQ=new Float32Array(12),pvQ=new Float32Array(3),ss3=x=>x*x*(3-2*x),folego=T=>{const c=3.7,p=(T/c+.06*Math.sin(T*.31))%1;return p<.38?ss3(p/.38):p<.84?1-ss3((p-.38)/.46):0};
const sv=k=>{k=Math.max(0,Math.min(1,(k-.4)/.22));return k*k*(3-2*k)};let So=null;
// boneco: criatura montada em partes (asa de trás, mandíbula, corpo, asa da frente). cada parte gira na sua junta, inteira, sem entortar as outras
const PZ={eu:null,ele:null},BX=[-.24,1.22,1.5];let pB=null;
const ssB=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
function ligaB(){const V=`#version 300 es
in vec2 a;in vec2 t;out vec2 v;void main(){v=t;gl_Position=vec4(a,0.,1.);}`,Q=`#version 300 es
precision highp float;in vec2 v;uniform sampler2D C,N,O;uniform float T,fo,mo;layout(location=0)out vec4 A;layout(location=1)out vec4 B;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
void main(){vec2 u=v;/* só a labareda dança; o corpo fica firme */if(fo>.5){vec4 k=textureLod(C,v,3.2);float f=smoothstep(.34,.62,k.r-k.b)*smoothstep(.2,.42,k.g);u+=vec2(no(vec2(v.x*44.,v.y*30.+T*3.4))-.5,no(vec2(v.x*36.+7.,v.y*26.+T*4.))-.5)*vec2(.006,.010)*f;}
 vec4 c=texture(C,u);if(mo>.004)c=mix(c,texture(O,u),mo);if(c.a<.004)discard;A=c;B=vec4(texture(N,u).rgb*c.a,c.a);}`;
 const p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,V));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,Q));gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));
 const NX=22,NY=18,ix=[];for(let y=0;y<NY;y++)for(let x=0;x<NX;x++){const i=y*(NX+1)+x;ix.push(i,i+1,i+NX+1,i+1,i+NX+2,i+NX+1)}
 const vo=gl.createVertexArray();gl.bindVertexArray(vo);const b=gl.createBuffer(),e=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,e);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),gl.STATIC_DRAW);
 for(const[n,o]of[['a',0],['t',8]]){const l=gl.getAttribLocation(p,n);gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,16,o)}gl.bindVertexArray(null);
 pB={p,vo,b,NX,NY,n:ix.length,d:new Float32Array((NX+1)*(NY+1)*4),C:gl.getUniformLocation(p,'C'),N:gl.getUniformLocation(p,'N'),T:gl.getUniformLocation(p,'T'),fo:gl.getUniformLocation(p,'fo'),O:gl.getUniformLocation(p,'O'),mo:gl.getUniformLocation(p,'mo'),fb:{}}}
// pose de agora. ângulo positivo = contra o relógio (a criatura olha para a esquerda)
function poseB(z,x,T){const A=Rg,dt=Math.min(.05,Math.max(0,T-(z.t??T)));z.t=T;for(let n=0;n<4;n++){const h=dt/4;
  // a asa é pesada: o braço vai primeiro, a ponta vem atrás
  z.va+=((A.asa-z.a)*46-z.va*8.6)*h;z.a+=z.va*h;z.vm+=((z.a-z.m)*62-z.vm*8.5)*h;z.m+=z.vm*h;
  z.vb+=((A.boca-z.b)*210-z.vb*25)*h;z.b+=z.vb*h;z.vp+=(((A.pe||0)-z.p)*42-z.vp*9.5)*h;z.p+=z.vp*h;z.vc+=((z.p-z.c)*70-z.vc*9)*h;z.c+=z.vc*h;z.vl+=((A.la||0)-z.l)*9*h-z.vl*4.6*h;z.l+=z.vl*h}
 const r=Math.sin(T*2.05),r2=Math.sin(T*2.05-.7),g=(w,f)=>Math.sin(T*w+f)*.65+Math.sin(T*w*.63+f*2.1)*.35,ab=a=>a>0?a*.30:a*.72;
 // tensão de batalha: respira fundo, asa armada quase parada, cabeça baixa seguindo o outro
 Object.assign(z,{ar:r,asaF:ab(z.a)+.022*r2+.012*g(.7,1),maoF:(ab(z.m)-ab(z.a))*1.15+.016*Math.sin(T*2.05-1.3),asaT:-(ab(z.a)*.8+.02*r2),maoT:-((ab(z.m)-ab(z.a))*.9),pesc:z.p+.016*r+.02*g(.55,.4),cab:(z.c-z.p)*1.2+.018*g(.8,2)-.05*Math.max(0,z.b),jaw:-(1-Math.max(0,Math.min(1.08,z.b)))*x.pt.fecha,
  rabo:.05*g(.75,.6)+.10*z.vl+.03*z.va*.3,rabo2:.075*g(.75,-.35),dx:z.l,dy:-.010+.007*r-.010*Math.abs(z.l)*8+Math.max(-.02,Math.min(.03,-z.va*.006))})}
const giraB=(p,cx,cy,a)=>{const c=Math.cos(a),s=Math.sin(a),x=p[0]-cx,y=p[1]-cy;p[0]=cx+c*x-s*y;p[1]=cy+s*x+c*y};
// parte: 0 asa de trás, 1 mandíbula, 2 corpo, 3 asa da frente. entra e sai em alturas do quadro (x para a direita, y para cima)
function dobraB(k,p,z,J){let f=1;if(k===3||k===0){const F=k===3,o=F?J.ombro:J.ombroT,m=F?J.punho:J.punhoT,L=Math.hypot(m[0]-o[0],m[1]-o[1]),d=Math.hypot(p[0]-o[0],p[1]-o[1])/L;giraB(p,m[0],m[1],(F?z.maoF:z.maoT)*ssB(.55,1.15,d));const a=F?z.asaF:z.asaT;giraB(p,o[0],o[1],a*ssB(.02,.3,d));const e=1+Math.max(0,F?-a:a)*.13;p[0]=o[0]+(p[0]-o[0])*e;p[1]=o[1]+(p[1]-o[1])*e}
 if(k===1)giraB(p,J.queixo[0],J.queixo[1],z.jaw);
 if(k===1||k===2){const X=p[0],Y=p[1],w=k===1?1:ssB(J.pesc[0]+.12,J.pesc[0]-.12,X+Math.max(0,(J.pp?J.pp[0]:.46)-Y)*2*ssB(J.pp?J.pp[1]:.24,J.pp?J.pp[2]:.31,X)),c=k===1?1:ssB(J.nuca[0]+.07,J.nuca[0]-.07,X+Math.max(0,(J.pp?J.pp[0]:.46)-Y)*2*ssB(J.pp?J.pp[1]:.24,J.pp?J.pp[2]:.31,X));if(c)giraB(p,J.nuca[0],J.nuca[1],z.cab*c);if(w)giraB(p,J.pesc[0],J.pesc[1],z.pesc*w);
  if(k===2&&X>J.rabo[0]){const t=ssB(J.rabo[0],J.rabo[0]+.2,X),t2=ssB(J.rabo[0]+.12,J.rabo[0]+.34,X);giraB(p,J.rabo2[0],J.rabo2[1],z.rabo2*t2);giraB(p,J.rabo[0],J.rabo[1],z.rabo*t)}
  if(k===2){const q=ssB(.2,.04,Math.hypot((X-J.peito[0])*1.1,(Y-J.peito[1])*1.25)*.62);p[0]+=(X-J.peito[0])*.035*z.ar*q;p[1]+=(Y-J.peito[1])*.03*z.ar*q;f=ssB(.06,.42,Y)}}
 p[0]+=z.dx*f;p[1]+=z.dy*f;return p}
// ---- Hidra: cada pescoço tem raiz, meio e nuca; a onda passa de um para o outro
const HD={"w":909,"h":715,"lw":1000,"lh":1288,"o":["e1","e2","e3","c","d3","h3","d2","h2","d1","h1","corpo","cab","bE","bD","oE","oD","hf","t3","t2","t1"],"r":{"e1":[11,310,391,468,4,1000],"e2":[65,197,376,387,144,801],"e3":[156,25,413,309,526,4],"c":[331,3,454,252,147,537],"d3":[495,98,629,291,4,801],"h3":[517,23,674,154,683,1000],"d2":[564,167,779,373,571,537],"h2":[697,125,844,245,846,1000],"d1":[544,263,833,470,276,537],"h1":[769,254,898,372,4,1164],"corpo":[204,188,720,715,4,4],"cab":[395,59,535,232,599,801],"bE":[241,323,383,584,789,4],"bD":[552,325,689,583,4,537],"oE":[325,264,408,352,308,1164],"oD":[537,265,613,355,226,1164],"hf":[331,3,412,101,139,1164],"t3":[495,112,627,291,461,801],"t2":[564,174,764,373,792,537],"t1":[544,320,831,470,390,1000]}};
const pH=([x,y])=>[x/HD.h,1-y/HD.h],PSC={e1:[[300,432],[205,420],[125,385],0,[95,425]],e2:[[335,350],[245,320],[165,285],1,[195,283]],e3:[[385,260],[300,210],[250,140],2.1,[195,129]],c:[[415,220],[385,150],[372,85],3.1,[368,64]],d3:[[540,240],[585,180],[600,125],4.2,[650,112]],d2:[[615,335],[690,280],[745,210],5.2,[815,200]],d1:[[655,432],[760,420],[815,350],6.1,[870,340]]};
for(const k in PSC){const q=PSC[k];for(const i of[0,1,2,4])q[i]=pH(q[i]);const u=(a,b)=>{const x=b[0]-a[0],y=b[1]-a[1],l=Math.hypot(x,y);return[x/l,y/l]};q.d=[u(q[0],q[1]),u(q[0],q[2]),u(q[1],q[2])];q.e=k[0]==='e'?1:k==='c'?.55:0}
const BRC={bE:{o:pH([350,350]),c:pH([316,390]),p:pH([284,484]),l:1},bD:{o:pH([588,352]),c:pH([624,392]),p:pH([652,488]),l:-1}},pertoH=(x,y)=>{let m=9,k='e1';for(const n in PSC){const q=PSC[n][4],d=Math.hypot(x-q[0],y-q[1]);if(d<m){m=d;k=n}}return k};
const CBG={h3:{n:'d3',o:pH([606,124]),s:[.004,-.010],r:.10,a:[.05,.20]},h2:{n:'d2',o:pH([766,202]),s:[-.006,.004],r:.16,a:[.16,.52]},h1:{n:'d1',o:pH([816,331]),s:[.0,-.004],r:.12,a:[.30,.62]}},CFR=pH([372,70]);
function poseH(z,x,T){const A=Rg,dt=Math.min(.05,Math.max(0,T-(z.t??T)));z.t=T;z.e??=0;z.ve??=0;z.g??=0;z.vg??=0;z.v??=[0,0,0];z.vr??=[0,0,0];for(let n=0;n<4;n++){const h=dt/4;
  // o braço manda primeiro, as cabeças obedecem logo atrás
  z.ve+=(((A.cmd||0)-z.e)*190-z.ve*19)*h;z.e+=z.ve*h;z.vg+=((z.e-z.g)*150-z.vg*17)*h;z.g+=z.vg*h;
  for(let i=0;i<3;i++){z.vr[i]+=(((A.cmd?1:0)-z.v[i])*(150-i*28)-z.vr[i]*(23-i*2))*h;z.v[i]+=z.vr[i]*h}z.vb+=((A.boca-z.b)*210-z.vb*25)*h;z.b+=z.vb*h;z.vl+=((A.la||0)-z.l)*9*h-z.vl*4.6*h;z.l+=z.vl*h}
 const on=(w,f)=>Math.sin(T*w+f)*.72+Math.sin(T*w*.618+f*2.3)*.28,cal=1-.72*Math.max(0,Math.min(1,z.b));z.ar=folego(T);z.P={};
 for(const k in PSC){const q=PSC[k],f=q[3],c=k==='c'?.75:1,aR=.125*c*on(1.45,-f)*cal,aM=.25*c*on(1.45,-f-.95)*cal,g=z.g;
  z.P[k]=[aR+(q.e?0:.05*g),aM+(q.e===1?0:k==='c'?.10*g:.17*g),-(aR+aM)*.62+.11*on(1.05,f*1.7)*cal+(q.e===1?.05*g:k==='c'?.06*g:0)];if(!q.e){const i=3-k[1],C=CBG['h'+k[1]],v=sv(z.v[i]),p=z.P[k];p[0]+=C.a[0]*v-.05*g;p[1]+=C.a[1]*v-.17*g;p[2]+=(C.r-C.a[0]-C.a[1])*v}}
 const e=z.e,re=Math.max(0,-e),va=Math.max(0,e);
 z.bE=[.07*on(1,.4)+.30*re-.98*va,.05*on(.95,-.5)-.35*re-.42*va,.05*on(.9,1.3)-.25*re-.05*va];z.bD=[-.07*on(1,1.2),-.05*on(.95,.3),-.05*on(.9,2.1)];
 z.cb=[.085*on(1,1)*cal+.05*z.g,.015*on(1,.2)*cal-.018*z.g,.006*on(1.1,2)-.012*Math.max(0,z.g)+.010*re];z.in=.022*on(.72,.5)+.020*re-.030*Math.max(0,z.g)+z.l}
function dobraH(k,p,z){const G=CBG[k];if(G){const v=Math.max(0,Math.min(1,z.v[3-k[1]])),f=Math.cos(v*Math.PI),l=z.fr?1:Math.max(.42,Math.abs(f))*(f<0?-1:1);if(z.fr){p[0]+=G.o[0]-CFR[0];p[1]+=G.o[1]-CFR[1]}p[0]=G.o[0]+(p[0]-G.o[0])*l+G.s[0]*sv(v);p[1]+=G.s[1]*sv(v);const a=z.P[G.n],N=PSC[G.n];giraB(p,...N[2],a[2]);giraB(p,...N[1],a[1]);giraB(p,...N[0],a[0]);p[0]-=.062*z.g;p[1]-=.0048*z.g}
 const N=PSC[k];if(N){const a=z.P[k],[R,M,V]=N,D=N.d,s=(o,d)=>(p[0]-o[0])*d[0]+(p[1]-o[1])*d[1],wN=ssB(-.035,.045,s(V,D[2])),wM=ssB(-.09,.09,s(M,D[1])),wR=ssB(-.015,.10,s(R,D[0])),u=Math.max(0,Math.min(1,s(R,D[1])/Math.hypot(V[0]-R[0],V[1]-R[1])));
  giraB(p,V[0],V[1],a[2]*wN);giraB(p,M[0],M[1],a[1]*wM);giraB(p,R[0],R[1],a[0]*wR);const w=u*u*(3-2*u);p[0]-=.062*z.g*w;p[1]-=.016*z.g*w*(N.e?1:.3)}
 const B=BRC[k];if(B){const a=z[k],s=(o,c)=>{const x=c[0]-o[0],y=c[1]-o[1],l=Math.hypot(x,y);return((p[0]-o[0])*x+(p[1]-o[1])*y)/l},wP=ssB(-.02,.035,s(B.p,[B.p[0]*2-B.c[0],B.p[1]*2-B.c[1]])),wC=ssB(-.045,.045,s(B.c,B.p));giraB(p,B.p[0],B.p[1],a[2]*wP);giraB(p,B.c[0],B.c[1],a[1]*wC);giraB(p,B.o[0],B.o[1],a[0])}
 if(k==='oE'||k==='oD'){const c=pH(k==='oE'?[385,300]:[555,300]);giraB(p,c[0],c[1],z[k==='oE'?'bE':'bD'][0]*.10)}
 if(k==='cab'){const c=pH([474,228]);giraB(p,c[0],c[1],z.cb[0]);p[0]+=z.cb[1];p[1]+=z.cb[2]}
 // o corpo todo: respira no peito e pende de leve, com os pés no lugar
 const c=.663,cy=.57,dx=p[0]-c,dy=p[1]-cy,q=ssB(.30,.05,Math.hypot(dx*.9,dy*1.15)),f=ssB(.07,.62,p[1]);p[0]+=dx*.040*z.ar*q+z.in*f;p[1]+=dy*.03*z.ar*q+.007*z.ar*ssB(.40,.60,p[1])-Math.abs(z.in)*.12*f;return p}
const HF={"w":800,"h":731,"lw":1004,"lh":1048,"o":["corpo","bE","oE","barba","bD","oD"],"r":{"corpo":[96,3,790,731,4,4],"bE":[11,249,269,553,4,738],"oE":[181,167,236,294,590,738],"barba":[226,147,365,371,268,738],"bD":[443,206,648,584,704,4],"oD":[377,124,548,260,413,738]}},fH=x=>x.pt.H===2?HF:HD,qH=x=>x.pt.H===2?dobraI:dobraH,pI=([x,y])=>[x/HF.h,1-y/HF.h];
// poses: ombro e cotovelo da esquerda, ombro e cotovelo da direita, avanço do ombro direito, corpo, asas
const IJ={E:[pI([222,272]),pI([205,352])],D:[pI([500,238]),pI([568,318])]},IP={0:[0,0,0,0,0,0,0],[-1]:[-.057,2.205,.765,-1.795,0,.055,.10],1:[.246,-.726,-2.049,.867,1,-.085,-.24]};
function poseI(z,x,T){const A=Rg,dt=Math.min(.05,Math.max(0,T-(z.t??T)));z.t=T;z.q??=IP[0].map(()=>0);z.w??=IP[0].map(()=>0);const c=Math.sign(A.cmd||0),al=IP[c],k=c>0?430:c<0?150:90,am=c>0?34:c<0?22:17;
 for(let n=0;n<4;n++){const h=dt/4;for(let i=0;i<7;i++){z.w[i]+=((al[i]-z.q[i])*k-z.w[i]*am)*h;z.q[i]+=z.w[i]*h}z.vl+=((A.la||0)-z.l)*9*h-z.vl*4.6*h;z.l+=z.vl*h}
 const on=(w,f)=>Math.sin(T*w+f)*.72+Math.sin(T*w*.618+f*2.3)*.28,q=z.q,ca=c?.25:1;z.ar=folego(T);
 z.E=[q[0]+.05*on(.9,.4)*ca,q[1]+.07*on(.9,-.5)*ca];z.D=[q[2]-.045*on(.9,1.1)*ca,q[3]-.06*on(.9,.2)*ca];z.az=q[6]+.045*on(1.05,.8);z.cb=.035*on(.7,2)+.35*q[5];z.in=.014*on(.6,.5)+q[5]+z.l}
function dobraI(k,p,z){const l=k[1];if(k==='bE'){const[S,E]=IJ.E,a=z.E,s=(p[0]-E[0])*-.63+(p[1]-E[1])*-.777,w=ssB(-.060,.060,s);giraB(p,E[0],E[1],a[1]*w);giraB(p,S[0],S[1],a[0])}
 if(k==='bD'){const[S,E]=IJ.D,a=z.D,q=Math.max(0,Math.min(1.1,z.q[4])),dx=.22,dy=-.975,s=(p[0]-E[0])*dx+(p[1]-E[1])*dy,w=ssB(-.062,.062,s),e=1+q*.1*w;p[0]=E[0]+(p[0]-E[0])*e;p[1]=E[1]+(p[1]-E[1])*e;giraB(p,E[0],E[1],a[1]*w);giraB(p,S[0],S[1],a[0]);p[0]-=q*50/HF.h;p[1]-=q*6/HF.h}
 if(k[0]==='u'||k[0]==='f'){const[S,E]=IJ[l],a=z[l];const q=Math.max(0,Math.min(1.1,z.q[4]));if(k[0]==='f'){const e=1+q*(l==="E"?0:.1);p[0]=E[0]+(p[0]-E[0])*e;p[1]=E[1]+(p[1]-E[1])*e;giraB(p,E[0],E[1],a[1])}giraB(p,S[0],S[1],a[0]);if(l==='D'){p[0]-=q*50/HF.h;p[1]-=q*6/HF.h}}
 if(k==='corpo'||k==='barba'){const y=ssB(.20,.34,p[1]),D=pI([498,175]),E=pI([232,190]);giraB(p,D[0],D[1],z.az*y*ssB(0,.17,p[0]-D[0]));giraB(p,E[0],E[1],-z.az*.8*ssB(.48,.56,p[1])*ssB(0,.12,E[0]-p[0]));const c=pI([300,215]);giraB(p,c[0],c[1],z.cb*ssB(.17,.05,Math.hypot((p[0]-c[0]+.03)*1,(p[1]-c[1]-.04)*.8)))}
 const c=pI([360,300]),dx=p[0]-c[0],dy=p[1]-c[1],q=ssB(.30,.05,Math.hypot(dx*.9,dy*1.1)),f=ssB(.10,.66,p[1]);p[0]+=dx*.030*z.ar*q+z.in*f;p[1]+=dy*.022*z.ar*q+.007*z.ar*ssB(.40,.60,p[1])-Math.abs(z.in)*.16*f;return p}
function pintaH(x,z){const HD=fH(x),dobraH=qH(x);const b=tex[x.pt.img+'b.webp'],{NX,NY,d}=pB,P=HD.w/HD.h,mo=b?sv(z.b):0;if(b){gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,b.t);gl.uniform1i(pB.O,2)}
 for(const k0 of HD.o){if(k0==='hf'||k0[0]==='t')continue;const tv=x.pt.H===1&&k0[0]==='d'&&HD.r['t'+k0[1]]&&z.v[3-k0[1]]>.5?'t'+k0[1]:0;const vr=x.pt.H===1&&CBG[k0]?Math.cos(Math.max(0,Math.min(1,z.v[3-k0[1]]))*Math.PI):1;z.fr=Math.abs(vr)<.42;const k=k0,[x0,y0,x1,y1,ax,ay]=HD.r[z.fr?'hf':tv||k],w=x1-x0,h=y1-y0;let i=0;for(let m=0;m<=NY;m++)for(let n=0;n<=NX;n++){const u=n/NX*w,v=m/NY*h,p=dobraH(k,[(x0+u)/HD.h,1-(y0+v)/HD.h],z);d[i++]=((p[0]/P-BX[0])/(BX[1]-BX[0]))*2-1;d[i++]=1-p[1]/BX[2]*2;d[i++]=(ax+u)/HD.lw;d[i++]=(ay+v)/HD.lh}
  gl.uniform1f(pB.mo,x.pt.H===1&&!tv&&(PSC[k]||CBG[k])?mo:0);gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW);gl.drawElements(gl.TRIANGLES,pB.n,gl.UNSIGNED_SHORT,0)}z.fr=0;gl.uniform1f(pB.mo,0)}
function pintaB(q,x,T,H){const im=tex[x.pt.img+'.webp'],mm=tex[x.pt.img+'m.webp'];if(!im||!mm)return null;if(!pB)ligaB();const z=PZ[q]||(PZ[q]={a:Rg.asa,va:0,m:Rg.asa,vm:0,b:0,vb:0,p:0,vp:0,c:0,vc:0,l:0,vl:0});x.pt.H?(x.pt.H===2?poseI:poseH)(z,x,T):poseB(z,x,T);
 const P=x.pt.H?fH(x).w/fH(x).h:im.p,hh=Math.min(1100,Math.max(64,Math.round(H*BX[2]*1.25/8)*8)),ww=Math.round(hh*P*(BX[1]-BX[0])/BX[2]);let F=pB.fb[q];
 if(!F||F.w!==ww||F.h!==hh){if(F){F.t.forEach(t=>gl.deleteTexture(t));gl.deleteFramebuffer(F.f)}F=pB.fb[q]={w:ww,h:hh,f:gl.createFramebuffer(),t:[0,1].map(()=>{const t=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,ww,hh,0,gl.RGBA,gl.UNSIGNED_BYTE,null);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);return t})};
  gl.bindFramebuffer(gl.FRAMEBUFFER,F.f);F.t.forEach((t,i)=>gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0+i,gl.TEXTURE_2D,t,0));gl.drawBuffers([gl.COLOR_ATTACHMENT0,gl.COLOR_ATTACHMENT1])}
 gl.bindFramebuffer(gl.FRAMEBUFFER,F.f);gl.viewport(0,0,ww,hh);for(const s of[gl.DEPTH_TEST,gl.CULL_FACE,gl.SCISSOR_TEST,gl.STENCIL_TEST])gl.disable(s);gl.colorMask(true,true,true,true);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.enable(gl.BLEND);gl.blendEquation(gl.FUNC_ADD);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
 gl.useProgram(pB.p);gl.bindVertexArray(pB.vo);gl.bindBuffer(gl.ARRAY_BUFFER,pB.b);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,im.t);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,mm.t);gl.uniform1i(pB.C,0);gl.uniform1i(pB.N,1);gl.uniform1f(pB.T,T%600);gl.uniform1f(pB.fo,x.pt.fogo?1:0);gl.uniform1i(pB.O,0);gl.uniform1f(pB.mo,0);if(x.pt.H){pintaH(x,z);gl.disable(gl.BLEND);gl.bindVertexArray(null);gl.bindFramebuffer(gl.FRAMEBUFFER,null);return F}
 const{NX,NY,d}=pB,J=x.pt.J,e=.0012;for(const k of[0,1,2,3]){let i=0;const ox=k%2*.5,oy=(k>>1)*.5;for(let b=0;b<=NY;b++)for(let a=0;a<=NX;a++){const u=a/NX,v=b/NY,p=dobraB(k,[u*P,1-v],z,J);d[i++]=((p[0]/P-BX[0])/(BX[1]-BX[0]))*2-1;/* de cabeça para baixo de propósito: a cena lê de cima para baixo */d[i++]=1-p[1]/BX[2]*2;d[i++]=ox+e+u*(.5-2*e);d[i++]=oy+e+v*(.5-2*e)}
  gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW);gl.drawElements(gl.TRIANGLES,pB.n,gl.UNSIGNED_SHORT,0)}
 gl.disable(gl.BLEND);gl.bindVertexArray(null);gl.bindFramebuffer(gl.FRAMEBUFFER,null);return F}
function juntas(T){osB.fill(0);rzQ.fill(0);peQ.fill(0);vsQ.fill(0);QQ.forEach((q,n)=>{const x=est[q];if(!x||!x.rig||!(x.manto<-1.5))return;const p=tx(x.img+'.webp').p,mon=x.id==='mon',A=mon?Rg:Rs[q]||(Rs[q]={boca:0,asa:0,b:0,a:0,vb:0,va:0,t:T}),dt=Math.min(.05,Math.max(0,T-A.t));A.t=T;
 // mola: vai um pouco além e volta, como um corpo de verdade
 for(let n=0;n<3;n++){const h=dt/3;A.va+=((A.asa-A.a)*160-A.va*15)*h;A.a+=A.va*h;A.vb+=((A.boca-A.b)*320-A.vb*30)*h;A.b+=A.vb*h;if(mon){A.vp=(A.vp||0)+(((A.pe||0)-(A.p||0))*90-(A.vp||0)*13)*h;A.p=(A.p||0)+A.vp*h;A.l=(A.l||0)+((A.la||0)-(A.l||0))*2.6*h}}
 const L=x.lento||1,on=(w,f)=>Math.sin(T*w*L+f)*.72+Math.sin(T*w*L*.618+f*2.3)*.28;
 x.rig.forEach((j,i)=>{const[px,py,tx,ty,r,am,w,f,tipo]=j;osA.set([px*p,py,tx*p,ty],(n*9+i)*4);let a=tipo===3?am*(Math.sin(T*w+f)-.6):1.5*am*on(w,f);const s=Math.sign(am);if(tipo===1)a+=(mon?.03:.13)*A.b+(A.p||0);if(tipo===2)a+=s*.34*A.a;osB.set([r+(tipo===2?(j[9]?30:s<0?20:10):0),a,am*.8*Math.cos(T*w*L+f)*.7],(n*9+i)*3)});
 const bo=Math.max(0,Math.min(1,A.b)),tb=x.boca&&tex[x.img+'b.webp'];vsQ[n]=.34*A.va*.022;rzQ.set([.03*on(1.05,0)*(x.peso||1)+(mon?A.l||0:0),(mon?.011:.011)*Math.sin(T*2.1*L)-.016*Math.abs(on(1.05,0)),(mon?.03:.03)*Math.sin(T*2.1*L-.5),tb?sv(bo):0],n*4);if(x.peito){peQ.set(x.peito,n*4);pvQ[n]=folego(T);rzQ[n*4+1]*=.15;rzQ[n*4+2]=0}
 if(tb){gl.uniform4fv(u('Bc'),x.boca.length?x.boca:[0,0,1,1]);gl.activeTexture(gl.TEXTURE7);gl.bindTexture(gl.TEXTURE_2D,tb.t)}});
 gl.uniform4fv(u('Rq'),rzQ);gl.uniform4fv(u('Pq'),peQ);gl.uniform1fv(u('Pv'),pvQ);gl.uniform3fv(u('Vs'),vsQ);gl.uniform4fv(u('Oa'),osA);gl.uniform3fv(u('Ob'),osB)}
// quem voa fica acima do piso, sobe quando a asa bate e a sombra fica no chão
const alto=(x,T)=>x?.voa?x.h*(x.voa+.022*Math.sin(T*(x.bate||5)+2.2)+.014*Math.sin(T*.9)):0;
const pts=e=>['eu','ele'].flatMap(q=>e[q]?.pt?[e[q].pt.img+'.webp',e[q].pt.img+'m.webp',...(e[q].pt.H===1?[e[q].pt.img+'b.webp']:[])]:[]);
function bocaS(q,bx,by){const x=est?.[q],n=QQ.indexOf(q),D=Ds[q];if(!x?.rig||n<0||!D)return null;const p=tx(x.img+'.webp').p;if(x.pt&&PZ[q]&&x.pt.H!==2){const o=x.pt.H?dobraH(pertoH(bx*p,by),[bx*p,by],PZ[q]):dobraB(2,[bx*p,by],PZ[q],x.pt.J),h=x.h*D[2];return[x.x+D[0]+(o[0]-.5*p)*h*x.lado,x.y+D[1]-o[1]*h]}const j=x.rig[0],an=osB[n*27+1],vx=(bx-j[0])*p,vy=by-j[1],c=Math.cos(an),z=Math.sin(an),h=x.h*D[2];return[x.x+D[0]+((j[0]-.5)*p+c*vx-z*vy)*h*x.lado,x.y+D[1]-alto(x,Tv)-(j[1]+z*vx+c*vy)*h]}
function pintaCena(){if(!ok||!est||!cv||!cv.isConnected)return;const w=cv.clientWidth,h=cv.clientHeight;if(!w||!h)return;const d=Math.min(devicePixelRatio||1,2)*res,W=Math.round(w*d),H=Math.round(h*d);if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}if(est.w!==w||est.hh!==h){est.w=w;est.hh=h;est.mede?.(w,h)}
 const N=nomes(est);if(!tex[N[0]])return;const T=calmo?1.5:Tv=Math.max(Tv,(performance.now()-t0)/1000);const FB={};for(const q of['eu','ele']){const x=est[q];if(x?.pt)FB[q]=pintaB(q,x,T,x.h*Ds[q][2]*H/vista(w,h)[3])}gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.bindVertexArray(va);gl.useProgram(pr);for(const z of[gl.BLEND,gl.DEPTH_TEST,gl.CULL_FACE])gl.disable(z);gl.viewport(0,0,W,H);N.forEach((n,i)=>{gl.activeTexture(gl.TEXTURE0+(i>6?i+1:i));gl.bindTexture(gl.TEXTURE_2D,tx(tex[n.replace(/m?\.webp$/,'.webp')]&&tex[n.replace(/m?\.webp$/,'m.webp')]||/^(caj|fundo)/.test(n)?n:'').t)});for(const[q,i]of[['eu',1],['ele',4]])if(FB[q]){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,FB[q].t[0]);gl.activeTexture(gl.TEXTURE1+i);gl.bindTexture(gl.TEXTURE_2D,FB[q].t[1])}gl.uniform1i(u('F'),0);gl.uniform1i(u('A'),1);gl.uniform1i(u('Am'),2);gl.uniform1i(u('Ka'),3);gl.uniform1i(u('B'),4);gl.uniform1i(u('Bm'),5);gl.uniform1i(u('Kb'),6);gl.uniform1i(u('Bo'),7);gl.uniform1i(u('C0'),8);gl.uniform1i(u('C1'),9);gl.uniform1i(u('C2'),10);juntas(T);
 {const p=So&&bocaS(So.q,So.bx,So.by),h=So?(T-So.t)/.23:0,f=So&&So.f?(T-So.f)/.3:0;if(So&&(f>1.25||!p))So=null;if(So){gl.uniform4f(u('Sa'),p[0],p[1],So.p[0],So.p[1]);gl.uniform4f(u('Sb'),Math.min(1.35,h),f,1,So.el)}else gl.uniform4f(u('Sb'),0,0,0,0)}gl.uniform2f(u('R'),W,H);gl.uniform1f(u('T'),T%600);gl.uniform1f(u('L'),est.luta);gl.uniform4fv(u('V'),vista(w,h));gl.uniform3fv(u('Bf'),est.fundo||[200,60,400]);
 for(const[q,P,GG,Ta,Ca,n]of[['eu','Pa','Ga','Ta','Ca',1],['ele','Pb','Gb','Tb','Cb',4]]){const x=est[q],fb=FB[q],hq=x.h*Ds[q][2],p0=tx(x.img+'.webp').p;gl.uniform4f(u(P),x.x+Ds[q][0]+(fb?((BX[0]+BX[1])/2-.5)*p0*hq*x.lado:0),x.y+Ds[q][1]-alto(x,T),fb?hq*BX[2]:hq,x.lado);gl.uniform4fv(u(GG),G[q]);{const c=x.caj;gl.uniform4fv(u(q==='eu'?'Ja':'Jb'),c?[c.mao[0],c.mao[1],c.mao[2]+Gs[q][0],c.mao[3]]:[0,0,0,1]);gl.uniform4fv(u(q==='eu'?'Ha':'Hb'),c?[tx(c.img+'.webp').p,c.pega,c.brilho||0,1]:[1,0,0,0])}{const o=x.caj&&x.aura?orbe(q):0,z=o&&orbe(q,1);gl.uniform4fv(u(q==='eu'?'Au':'Av'),o?[...z,...o]:[0,0,0,1]);gl.uniform4fv(u(q==='eu'?'Ac':'Ad'),o?[...hex(x.cor),x.aura]:[0,0,0,0])}gl.uniform2f(u(Ta),x.pt?(x.pt.proprio?-7.8:x.pt.fogo?-9:-8):x.manto<0?x.manto:x.manto+.05+.2*(x.mnv||0),fb?p0*(BX[1]-BX[0])/BX[2]:tx(N[n]).p);gl.uniform3fv(u(Ca),x.manto<0?[0,0,0]:hex(['#2f9dff','#ff6a1f','#bff5e6','#e0a03c'][x.manto]))}
 for(const[q,k]of[['eu','Ra'],['ele','Rb'],['al','Rc']]){const x=est[q];gl.uniform4fv(u(k),x?.classe?[...hex(x.classe),x.porte]:[0,0,0,0])}
 {const x=est.al;if(!x)gl.uniform4f(u('Pc'),0,0,0,1);else{const c=x.caj,o=c&&x.aura?orbe('al'):0,z=o&&orbe('al',1);gl.uniform4f(u('Pc'),x.x,x.y-alto(x,T),x.h,x.lado);gl.uniform4fv(u('Jc'),c?c.mao:[0,0,0,1]);gl.uniform4fv(u('Hc'),c?[tx(c.img+'.webp').p,c.pega,c.brilho||0,1]:[1,0,0,0]);gl.uniform2f(u('Tc'),x.manto<0?x.manto:x.manto+.05+.2*(x.mnv||0),tx(N[7]).p);gl.uniform3fv(u('Cc'),x.manto<0?[0,0,0]:hex(['#2f9dff','#ff6a1f','#bff5e6','#e0a03c'][x.manto]));gl.uniform4fv(u('Aw'),o?[...z,...o]:[0,0,0,1]);gl.uniform4fv(u('Ae'),o?[...hex(x.cor),x.aura]:[0,0,0,0])}}
 // duas luzes fixas nos cajados, uma na magia que voa, uma no clarão do golpe
 const l=lz.map(z=>[...z]);for(const[i,q]of[[0,'eu'],[1,'ele']]){const x=est[q];const ob=x.orbe&&orbe(q);l[i]=ob?[ob[0],ob[1],26,(x.brilho||.5)*(1+.12*Math.sin(T*5+i*2)),...hex(x.cor)]:Bz[q]||[0,0,1,0,0,0,0]}
 gl.uniform4fv(u('Lu'),new Float32Array(l.flatMap(z=>z.slice(0,4))));gl.uniform3fv(u('Lc'),new Float32Array(l.flatMap(z=>z.slice(4))));gl.uniform4f(u('Cl'),treme[0]+Math.sin(T*.25)*.6,treme[1],clar*.05,circ);gl.uniform3f(u('Al2'),Math.max(0,alto(est.eu,T)-Ds.eu[1]),Math.max(0,alto(est.ele,T)-Ds.ele[1]),alto(est.al,T));gl.uniform4f(u('Br'),Gs.eu[1],Gs.eu[2],Gs.ele[1],Gs.ele[2]);pintaTr();gl.drawArrays(gl.TRIANGLE_STRIP,0,4);if(extra?.vivos){gl.clearDepth(1);gl.depthMask(true);gl.clear(gl.DEPTH_BUFFER_BIT);extra.desenha(w,h)}}
// se o dono da camada parar de atualizar, ela some sozinha
function pintaTr(){if(Tr&&performance.now()-Tr.t>400)Tr=null;gl.uniform1i(u('Tr'),11);if(!Tr){gl.uniform3f(u('To'),0,0,0);return}gl.activeTexture(gl.TEXTURE11);if(!Tt||Tt.g!==gl){Tt={g:gl,t:gl.createTexture(),w:0,h:0};gl.bindTexture(gl.TEXTURE_2D,Tt.t);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b)}gl.bindTexture(gl.TEXTURE_2D,Tt.t);
 if(Tr.novo){Tr.novo=0;const f=gl.getParameter(gl.UNPACK_FLIP_Y_WEBGL),p=gl.getParameter(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL),c=Tr.c;gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);if(Tt.w!==c.width||Tt.h!==c.height){Tt.w=c.width;Tt.h=c.height;gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c)}else gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,c);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,f);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,p)}
 gl.uniform3f(u('To'),Tr.q==='eu'?1:2,Tr.x,Tr.s);const f=Tr.f;gl.uniform4f(u('Fr'),f?f[0]:0,f?f[1]:0,f?f[2]:0,f?f[3]:1);if(f)gl.uniform4f(u('Fl'),f[4],f[5],f[6],f[7])}
function passo(){raf=0;if(!ok||!cv||!cv.isConnected||calmo||document.hidden)return;const n=performance.now(),mov=Tr||extra?.vivos||lz[2][3]>.01||lz[3][3]>.01||G.eu.some(x=>Math.abs(x)>.01)||G.ele.some(x=>Math.abs(x)>.01);
 if(mov||n-ul>30){const dt=Math.min(3,(n-ul)/16.7);const mg=!!extra?.vivos;if(mg!==antes){antes=mg;mede=[]}if(ul&&n-ul<400){mede.push(n-ul);if(mede.length>40){mede.sort((a,b)=>a-b);const m=mede[20];if(m>(mg?28:42)&&res>.45)res*=.8;mede=[]}}ul=n;for(const q of['eu','ele'])for(const i of[0,1,3])G[q][i]+=(Al[q][i]-G[q][i])*Math.min(1,.25*dt);for(const q of['eu','ele'])for(const i of[0,1,3])Al[q][i]*=Math.pow(.8,dt);clar*=Math.pow(.84,dt);circ*=Math.pow(.95,dt);lz[3][3]*=Math.pow(.88,dt);treme=treme.map(x=>-x*.78);if(Tr&&n-Tr.t>400)Tr=null;Tr||pintaCena()}raf=requestAnimationFrame(passo)}
const roda=()=>{if(calmo)requestAnimationFrame(pintaCena);else if(!raf)raf=requestAnimationFrame(passo)};document.addEventListener('visibilitychange',roda);
return{get ok(){return ok},get gl(){return gl},junta(e){extra=e},roda,get tela0(){return cv},get res(){return res},
 async prepara(lista){if(!cv&&!liga())return false;try{await Promise.all(lista.map(carrega));ok=true}catch(e){ok=false}return ok},carrega,
 // põe a cena dentro da arena e atualiza quem está nela
 poe(onde,e){if(!ok)return;if(!est||est.ele.img!==e.ele.img||est.eu.img!==e.eu.img)for(const q of['eu','ele']){Ds[q]=[0,0,1];Gs[q]=[0,0,0];Bz[q]=null;PZ[q]=null;Rg.boca=Rg.asa=Rg.pe=Rg.la=Rg.cmd=0;So=null}est=e;if(cv.parentNode!==onde){cv.className='gl';onde.prepend(cv)}pts(e).forEach(n=>carrega(n).then(roda,()=>{}));{const b=temBoca(e);b&&carrega(b).then(roda,()=>{})}const pede=()=>est===e&&ok&&Promise.all(nomes(e).map(carrega)).then(roda,()=>setTimeout(pede,1500));pede();roda()},
 larga(l){if(gl)for(const n of l)if(tex[n]&&!(est&&[...nomes(est),...pts(est)].includes(n))){gl.deleteTexture(tex[n].t);delete tex[n];delete pronto[n]}},
 desloca(q,dx,dy,s){Ds[q]=[dx,dy,s];roda()},escala(){return vista(cv.clientWidth,cv.clientHeight)[2]>0?cv.clientWidth/vista(cv.clientWidth,cv.clientHeight)[2]:1},
 tela(x,y){const v=vista(cv.clientWidth,cv.clientHeight);return[v[0]+x/cv.clientWidth*v[2],v[1]+y/cv.clientHeight*v[3]]},
 magia(x,y,c,f){if(!ok)return;if(!f){lz[2][3]=0;return}const p=this.tela(x,y);lz[2]=[p[0],p[1],30,f,...hex(c)];roda()},
 golpe(q,x,y,c,d){if(!ok)return;const p=this.tela(x,y);lz[3]=[p[0],p[1],34,Math.min(.9,.5+d*.02),...hex(c)];clar=Math.min(1,.3+d*.05);circ=.6;if(Al[q]){Al[q][0]=(q==='eu'?-1:1)*Math.min(34,9+d*2);Al[q][1]=.14;Al[q][3]=(q==='eu'?-1:-1)*Math.min(16,4+d)}treme=[Math.min(3,d*.25),Math.min(2,d*.15)];roda()},
 // o que o monstro faz com o corpo: boca 0 a 1; asa 1 = erguida, -1 = batida
 get hidra(){return!!(est&&ok&&['eu','ele'].some(q=>est[q]?.pt?.H&&tex[est[q].pt.img+'.webp']))},comanda(v){Rg.cmd=v;roda()},peca(q,k,x,y){const s=est?.[q],D=Ds[q];if(!s?.pt?.H||!PZ[q]||!D||!tex[s.img+'.webp'])return null;const F=fH(s),o=qH(s)(k,[x/F.h,1-y/F.h],PZ[q]),h=s.h*D[2],v=vista(cv.clientWidth,cv.clientHeight);return[(s.x+D[0]+(o[0]-.5*F.w/F.h)*h*s.lado-v[0])/v[2]*cv.clientWidth,(s.y+D[1]-o[1]*h-v[1])/v[3]*cv.clientHeight]},
 bocaPronta(ms){const b=est&&ok&&(temBoca(est)||['eu','ele'].map(q=>est[q].pt?.H&&est[q].pt.img+(est[q].pt.H===1?'b.webp':'.webp')).find(Boolean));return b&&!tex[b]?Promise.race([carrega(b).catch(()=>{}),new Promise(r=>setTimeout(r,ms))]):Promise.resolve()},
 monstro(boca,asa,pe){if(boca!=null)Rg.boca=boca;if(asa!=null)Rg.asa=asa;if(pe!=null)Rg.pe=pe;roda()},peso(l){Rg.la=l;roda()},
 // sopro feito dentro da cena: sai da boca, corre até o alvo e se desfaz. soproFim = a boca parou de soltar
 sopro(q,bx,by,x,y,el){So={q,bx,by,p:this.tela(x,y),el,t:Tv,f:0};roda()},soproFim(){if(So)So.f=Tv},
 tras(c,x,s,q,f){const u=Tr;Tr=c?{c,x,s,q,f,t:performance.now(),novo:1}:null;if(Tr)pintaCena();if(Tr||u)roda()},
 trava(ms){if(!calmo)t0+=ms},
 // luz que sai da boca: ilumina o próprio corpo, o chão e a asa
 brasa(q,x,y,c,f){if(!f)Bz[q]=null;else{const p=this.tela(x,y);Bz[q]=[p[0],p[1],22,f,...hex(c)]}roda()},
 // onde a boca está agora, seguindo o pescoço; bx,by = lugar dela na pintura
 boca(q,bx,by){const b=bocaS(q,bx,by);if(!b||!cv)return null;const v=vista(cv.clientWidth,cv.clientHeight);return[(b[0]-v[0])/v[2]*cv.clientWidth,(b[1]-v[1])/v[3]*cv.clientHeight]},
 tem:n=>!!tex[n],
 gesto(q,a,dx,dy){Gs[q]=[a,dx,dy];roda()},
 ponta(q){const p=orbe(q);if(!p||!cv)return null;const v=vista(cv.clientWidth,cv.clientHeight);return[(p[0]-v[0])/v[2]*cv.clientWidth,(p[1]-v[1])/v[3]*cv.clientHeight]},
 conjura(q){if(Al[q]){Al[q][3]=9;circ=.5}roda()}}})();
