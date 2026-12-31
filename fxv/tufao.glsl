// redemoinho: anéis de vento quase deitados girando em volta de um funil de boca redonda, com fitas claras e vãos
float D(vec3 p,out float q){float h=(p.y+.92)/1.72;p.xz-=.10*vec2(sin(h*4.2+t*6.2832),.6*cos(h*3.6+t*6.2832))*h*(1.-h)*2.4;float r=length(p.xz),a=atan(p.z,p.x);
 float hc=clamp(h,0.,1.),R=.045+.17*hc+.40*pow(hc,3.2);float k=r/R;
 float an=3.*(a-h*2.1)+t*6.2832;vec2 c=vec2(cos(an),sin(an));
 float bx=h*8.5+a*0.+k*1.2;float n=n3(vec3(c*.9,bx+3.)),f=n3(vec3(c*1.7,h*21.+k*4.)),g=n3(vec3(c*2.6,h*52.+k*9.));
 float fita=n*.55+f*.32+g*.13;q=smoothstep(.28,.72,fita);
 float casca=1.-abs(k-.86)*3.0;float dentro=(.70-k)*.55;float b=max(casca+(fita-.50)*3.2,dentro+(fita-.56)*2.2);
 // fiapos que escapam da borda de cima
 float topo=smoothstep(.90,1.02,h+(f-.5)*.16);b-=topo*2.6;b-=smoothstep(.02,-.02,h)*3.;b-=smoothstep(1.12,1.5,k)*1.5;return clamp(b*2.6,0.,1.);}
void main(){vec2 u=(gl_FragCoord.xy*2.-S)/S.y;vec3 C=vec3(0);float A=0.;const int N=110;vec3 L=normalize(vec3(-.65,.45,.6));float ca=cos(.36),sa=sin(.36);
 for(int i=0;i<N;i++){float z=1.-2.*(float(i)+.5)/float(N);vec3 p=vec3(u.x,u.y-.02,z);p.yz=vec2(p.y*ca+p.z*sa,-p.y*sa+p.z*ca);if(abs(p.y)>1.02||length(p.xz)>.95)continue;float q,q2,d=D(p,q);if(d<.004)continue;float s=D(p+L*.07,q2);
  float li=clamp(1.10-(s-d*.45)*.8,.15,1.)*mix(.42,1.,q);vec3 c=mix(vec3(.13,.40,.46),vec3(.70,.93,.95),smoothstep(.2,.62,li));c=mix(c,vec3(1.),smoothstep(.62,.95,li));float a=1.-exp(-d*.26);C+=(1.-A)*a*c;A+=(1.-A)*a;if(A>.97)break;}
 O=vec4(C,A)*smoothstep(1.,.95,abs(u.y))*smoothstep(S.x/S.y,S.x/S.y*.94,abs(u.x));}
