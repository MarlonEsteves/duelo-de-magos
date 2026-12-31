
float D(vec3 p,out float q){float R=.66*(1.-exp(-6.*t))+.10+.10*t;vec3 u=p;if(vr>1.5){float a=2.2*t+(1.-length(p.xy))*2.8;u.xy=rt(a)*u.xy;}
 vec3 s=u/(.55+R*.75);float up=vr<1.5?t*.9:0.;
 float n=bil(s*1.55+vec3(3.+vr*7.,-up,1.)),m=bil(s*4.1+vec3(9.,-up*2.,vr+t)),g=fbm(s*2.6+vec3(vr,-up*1.4,4.+t));
 float r=length(p*vec3(1.,vr>.5&&vr<1.5?1.15:1.,1.))/R;
 float b;
 if(vr<1.5){b=1.-r+(n-.30)*1.15+(m-.3)*.42;b-=smoothstep(.30,1.,t)*(.35+1.7*g);}
 else{float a=atan(u.y,u.x);float f=n3(vec3(cos(a)*3.4,sin(a)*3.4,length(u)*3.+t*3.))*.6+n3(vec3(cos(a)*9.,sin(a)*9.,length(u)*5.))*.4;b=1.-r*.92+(f-.5)*2.5+(m-.3)*.3;b-=(1.-smoothstep(.1,.95,r))*smoothstep(.12,.55,t)*1.5+t*t*.9;b-=abs(p.z)*1.1;}
 q=clamp(1.-n*1.35-m*.5+ (1.-r)*.55,0.,1.5);return clamp(b*(vr<.5?10.:vr<1.5?6.:7.),0.,1.);}
void main(){vec2 u=(gl_FragCoord.xy*2.-S)/S.y*1.08;vec3 C=vec3(0);float A=0.;const int N=80;vec3 L=normalize(vec3(-.5,.75,.55));
 for(int i=0;i<N;i++){float z=1.08-2.16*(float(i)+.5)/float(N);vec3 p=vec3(u,z);if(dot(p,p)>1.16)continue;float q,q2,d=D(p,q);if(d<.004)continue;
  float s=D(p+L*.10,q2)*.6+D(p+L*.24,q2)*.4,li=clamp(1.08-s*.85,.10,1.);if(vr<1.5){float l5=li*4.;li=mix(li,(floor(l5)+smoothstep(.3,.7,fract(l5)))/4.,.75);}vec3 c;
  if(vr<.5){float T=q*1.05+.42-t*1.28;vec3 fu=mix(vec3(.055,.04,.05),vec3(.46,.34,.30),li);c=mix(fu,fogo(T)*1.3,smoothstep(.16,.42,T));}
  else if(vr<1.5){c=mix(vec3(.15,.085,.05),vec3(.74,.52,.33),li);}
  else{c=mix(vec3(.24,.52,.58),vec3(.98,1.,1.),li);}
  float a=1.-exp(-d*(vr>1.5?.13:.62));C+=(1.-A)*a*c;A+=(1.-A)*a;if(A>.985)break;}
 float e=smoothstep(1.07,.9,length(u))*(1.-smoothstep(.80,1.,t));O=vec4(C,A)*e;}
