float sm(float a,float b,float k){float h=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,h)-k*h*(1.-h);}
vec3 dd(int i){float f=float(i);float y=1.-2.*(f+.5)/90.,a=f*2.399963;return vec3(sqrt(1.-y*y)*cos(a),y,sqrt(1.-y*y)*sin(a));}
float M(vec3 p){if(vr<.5){float w=t*6.2832;float d=length(p)-.74;d+=(n3(p*2.3+vec3(cos(w),sin(w),0.)*.8)-.5)*.17+(n3(p*4.6+vec3(sin(w),2.,cos(w))*.9)-.5)*.05;return d*.85;}
 float T=t,e=1.-exp(-4.2*T),d=1e3;float R=.46*(1.-smoothstep(.05,.62,T))+.015;d=length(p-vec3(0,-.25*T*T,0))-R*(1.+.6*(n3(p*5.+T*5.)-.5));
 for(int i=0;i<90;i++){vec3 v=dd(i);float h=h3(vec3(float(i),3.,7.)),h2=h3(vec3(float(i),8.,1.));v.y=v.y*.8+.28;vec3 c=v*(.35+.95*h)*e*.92;c.y-=T*T*.75;float r=(.026+.075*h2*h2*h2)*(1.-.75*T)*smoothstep(1.,.65,T);
  vec3 q=p-c;vec3 dv=normalize(v+vec3(0,-1.7*T,0));float al=dot(q,dv);q-=dv*clamp(al,-.22*(1.-T),.10);d=sm(d,length(q)-r,.17*(1.-T)*(1.-T)+.008);}
 return d*.8+(n3(p*9.+T*4.)-.5)*.02;}
vec3 ceu(vec3 r){vec3 c=mix(vec3(.02,.13,.40),vec3(.35,.78,1.),smoothstep(-.7,.9,r.y));c+=vec3(1.)*smoothstep(.86,.93,dot(r,normalize(vec3(-.5,.72,.5))))*1.3;c+=vec3(.6,.95,1.)*smoothstep(.75,.95,dot(r,normalize(vec3(.75,-.3,.4))))*.55;return c;}
void main(){vec2 u=(gl_FragCoord.xy*2.-S)/S.y*1.03;vec3 p=vec3(u,1.3);float d,k=0.;bool h=false;float mi=9.;for(int i=0;i<90;i++){d=M(p);mi=min(mi,d);if(d<.0035){h=true;break;}p.z-=max(d,.004);if(p.z<-1.3)break;}
 if(!h){float a=smoothstep(.014,.0,mi)*.7;O=vec4(vec3(.5,.85,1.)*a,a);return;}
 vec2 e=vec2(.006,0);vec3 n=normalize(vec3(M(p+e.xyy)-M(p-e.xyy),M(p+e.yxy)-M(p-e.yxy),M(p+e.yyx)-M(p-e.yyx)));
 float f=pow(1.-clamp(n.z,0.,1.),2.4);vec3 r=reflect(vec3(0,0,-1),n),g=refract(vec3(0,0,-1),n,.75);
 vec3 qs=p;qs.xz=rt(p.y*2.2)*qs.xz;float ca=mix(n3(qs*vec3(3.,8.,3.)+g*1.5+vec3(0,cos(t*6.2832),sin(t*6.2832))*.8),1.-bil(qs*vec3(2.6,4.,2.6)+vec3(cos(t*6.2832),0.,sin(t*6.2832))*.35),.6);vec3 dentro=mix(vec3(.01,.16,.55),vec3(.16,.72,1.),smoothstep(-.5,.6,-n.y*.8+ca-.35));dentro+=vec3(.65,.97,1.)*smoothstep(.60,.90,ca)*1.05;
 vec3 c=mix(dentro,ceu(r),.22+.70*f);c+=vec3(1.)*pow(max(dot(r,normalize(vec3(-.45,.62,.64))),0.),46.)*1.2;c=mix(c,vec3(.86,.98,1.),smoothstep(.45,1.,f)*.8);
 float a=mix(.86,1.,f);if(vr>.5)c=mix(c,vec3(.9,.985,1.),smoothstep(.45,.75,n3(p*7.+3.))*.75*smoothstep(.0,.25,t));O=vec4(min(c,1.)*a,a);}
