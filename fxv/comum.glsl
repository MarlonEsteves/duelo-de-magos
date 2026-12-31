#version 300 es
precision highp float;out vec4 O;uniform vec2 S;uniform float t,vr;uniform sampler2D T0,T1;
float h3(vec3 p){uvec3 v=uvec3(ivec3(floor(p*1.0+.5))+4096);v=v*1664525u+1013904223u;v.x+=v.y*v.z;v.y+=v.z*v.x;v.z+=v.x*v.y;v^=v>>16u;v.x+=v.y*v.z;return float(v.x>>8u)/16777216.;}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
const mat3 RM=mat3(0.,.8,.6,-.8,.36,-.48,-.6,-.48,.64);
float fbm(vec3 p){p=RM*p;float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n3(p);p=RM*p*2.03+vec3(1.7,9.2,3.1);a*=.5;}return s/.97;}
mat2 rt(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
// tons chapados com passagem curta, como pincelada
vec3 fogo(float x){x=clamp(x,0.,1.)*7.;x=(floor(x)+smoothstep(.36,.64,fract(x)))/7.;vec3 c=mix(vec3(.10,.03,.02),vec3(.62,.07,.015),smoothstep(.0,.22,x));c=mix(c,vec3(1.,.34,.03),smoothstep(.2,.45,x));c=mix(c,vec3(1.,.74,.16),smoothstep(.42,.68,x));return mix(c,vec3(1.,.97,.78),smoothstep(.68,.95,x));}
float bil(vec3 p){p+=(vec3(n3(p*1.4),n3(p*1.4+19.),n3(p*1.4+37.))-.5)*1.1;p=RM*(p+vec3(.31,.77,.43));float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*abs(2.*n3(p)-1.);p=RM*p*2.1+vec3(1.7,9.2,3.1);a*=.5;}return s/.9375;}
