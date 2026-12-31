float F(vec3 p,float s){vec3 v=vr>.5?vec3(s*2.1,0,0):vec3(0,-s*1.5,0);return 1.-(bil(p*vec3(vr>.5?1.5:2.3,2.5,2.5)+v)*.8+fbm(p*vec3(vr>.5?4.:6.,7.,7.)+v*2.2)*.42);}
void main(){vec2 u=(gl_FragCoord.xy*2.-S)/S.y;float bx=vr>.5?1.42:0.;u.x-=bx;vec3 C=vec3(0);float A=0.;const int N=64;float w=abs(2.*t-1.);
 for(int i=0;i<N;i++){float z=.95-1.9*(float(i)+.5)/float(N);vec3 p=vec3(u,z);float s=max(0.,-p.x);if(length(p.yz)>1.)continue;
  float n=mix(F(p,t),F(p+vec3(5.3,2.1,7.7),fract(t+.5)),w);
  float r=length(vec3(p.x>0.||vr<.5?p.x:0.,p.yz)),R=vr>.5?.50*(1.-.30*pow(s/2.7,.8)):.56;
  float b=1.-r/R+(n-.52)*(1.0+(vr>.5?1.5*s/2.7:.0));if(vr>.5)b-=pow(s/2.75,1.5)*1.25;float d=clamp(b*11.,0.,1.);if(d<.004)continue;
  float T=.50+(1.-r/R)*.95+(n-.50)*2.1-(vr>.5?s*.24:0.)+smoothstep(.5,-.2,length(u-vec2(vr>.5?.08:0.,.0))*1.1)*.30;T-=(1.-clamp(b*2.6,0.,1.))*.30;vec3 c=fogo(max(T,.16))*1.2;float a=1.-exp(-d*(.35+max(T,0.))*1.15);C+=(1.-A)*a*c;A+=(1.-A)*a;if(A>.985)break;}
 float g=0.;vec2 e=smoothstep(vec2(0.),vec2(.05),gl_FragCoord.xy/S)*smoothstep(vec2(1.),vec2(.95),gl_FragCoord.xy/S);
 vec3 G=vec3(1.,.36,.06)*g;O=vec4(C+G*(1.-A),A+(1.-A)*g*.55)*e.x*e.y;}
