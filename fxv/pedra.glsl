uniform mat3 G;
// pedra pintada: poucas faces grandes, cor chapada por face, borda clara, contorno escuro, musgo e cristal
vec3 dr(int i){float f=float(i);vec3 v=vec3(h3(vec3(f,vr*13.,1.)),h3(vec3(f,vr*13.,5.)),h3(vec3(f,vr*13.,9.)))*2.-1.;float y=1.-2.*(f+.5)/13.,a=f*2.399963;return normalize(vec3(sqrt(1.-y*y)*cos(a),y,sqrt(1.-y*y)*sin(a))+v*.40);}
float al(int i){return .62+.15*h3(vec3(float(i),vr*3.,2.));}
// distância, face mais perto e folga até a segunda (borda)
float F(vec3 p,out int id,out float g){float a=-9.,b=-9.;id=0;for(int i=0;i<13;i++){float d=dot(p,dr(i))-al(i);if(d>a){b=a;a=d;id=i;}else if(d>b)b=d;}g=a-b;return a;}
float M(vec3 p){float k=-9.,s=0.;for(int i=0;i<13;i++){float d=dot(p,dr(i))-al(i);k=max(k,d);s+=exp(d*42.);}return log(s)/42.+(n3(p*3.)-.5)*.035-(vr>7.5?(fbm(p*3.4+vr)-.5)*.30:0.);}
void main(){vec2 u=(gl_FragCoord.xy*2.-S)/S.y*1.2;vec3 p=vec3(u,1.4);bool h=false;float d,mi=9.;for(int i=0;i<90;i++){d=M(G*p);mi=min(mi,d);if(d<.002){h=true;break;}p.z-=max(d*.9,.003);if(p.z<-1.4)break;}
 if(!h){float a=1.-smoothstep(.012,.030,mi);O=vec4(vec3(.075,.085,.13)*a,a);return;}
 vec3 q=G*p;int id;float g;F(q+(n3(q*7.)-.5)*.03,id,g);vec2 e=vec2(.02,0);vec3 n=normalize(vec3(M(q+e.xyy)-M(q-e.xyy),M(q+e.yxy)-M(q-e.yxy),M(q+e.yyx)-M(q-e.yyx)));
 vec3 nf=normalize(mix(n,dr(id),.75)),N=normalize(nf*G),Ns=normalize(n*G);vec3 L=normalize(vec3(-.50,.74,.45));
 float pin=(n3(q*vec3(4.,9.,4.)+3.)-.5)*.16+(n3(q*17.)-.5)*.05;float k=dot(N,L)*.62+.36+pin;
 vec3 c=mix(vec3(.125,.140,.200),vec3(.235,.262,.335),smoothstep(.05,.30,k));c=mix(c,vec3(.385,.42,.495),smoothstep(.34,.50,k));c=mix(c,vec3(.575,.615,.68),smoothstep(.62,.80,k));
 c*=.94+.12*h3(vec3(float(id),vr,4.));
 float bo=1.-smoothstep(.012,.050,g+pin*.10);c=mix(c,mix(vec3(.30,.335,.42),vec3(.83,.88,.92),smoothstep(-.15,.55,dot(Ns,L))),bo*.72);
 // tom quente bem leve em uma ou outra face, e musgo miúdo só em cantos
 c=mix(c,c*vec3(1.16,.98,.80),step(.68,h3(vec3(float(id),vr,8.)))*.75);
 // terra marrom agarrada: cobre um lado do bloco com borda irregular; de vr 8 em diante é torrão só de terra
 float gr=fbm(q*6.+vr),tb=dot(q,normalize(vec3(.35,-.8,.45)))+(fbm(q*3.2+vr*4.)-.5)*.95,co=vr>7.5?1.:smoothstep(.0,.03,tb-.02);
 float kt=k+(gr-.5)*.62;vec3 te=mix(vec3(.17,.095,.055),vec3(.335,.20,.115),smoothstep(.10,.32,kt));te=mix(te,vec3(.50,.325,.185),smoothstep(.36,.52,kt));te=mix(te,vec3(.67,.475,.295),smoothstep(.66,.84,kt));
 float gx=n3(q*9.+vr*3.);te=mix(te,vec3(.52,.55,.61)*(.55+.6*k),smoothstep(.87,.89,gx));te=mix(te,te*.6,smoothstep(.84,.87,gx)*(1.-smoothstep(.87,.89,gx)));
 c=mix(c,c*.55,vr>7.5?0.:smoothstep(-.05,.0,tb-.02)*(1.-co));c=mix(c,te,co);
 float mn=n3(q*2.2+vr*2.+31.)*.75+n3(q*6.+5.)*.25,pe=fbm(q*7.);float mu=smoothstep(.70,.72,mn+(pe-.5)*.16-co*.03);c=mix(c,c*.55,smoothstep(.67,.705,mn+(pe-.5)*.16)*.8);c=mix(c,mix(vec3(.13,.17,.06),vec3(.50,.55,.19),smoothstep(.15,.85,k+(pe-.5)*.9)),mu);
 c+=vec3(.25,.50,.58)*pow(1.-max(Ns.z,0.),3.)*max(dot(Ns,normalize(vec3(.8,-.2,.1))),0.)*.8;
 c=mix(c,vec3(.075,.085,.13),smoothstep(.34,.10,Ns.z)*.8);O=vec4(clamp(c,0.,1.),1.);}
