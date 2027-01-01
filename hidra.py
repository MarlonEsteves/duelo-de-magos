# pescoços de serpente: onda que corre da raiz à cabeça; no golpe as cabeças se firmam para mirar
import re
C='/home/user/duelo/cena.js';t=open(C).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("uniform vec4 Oa[27];uniform vec3 Ob[27];","uniform vec4 Oa[30];uniform vec3 Ob[30];uniform vec2 Oc[30];")
r("for(int i=0;i<9;i++){vec4 a=Oa[i+Jo*9];vec3 b=Ob[i+Jo*9];","for(int i=0;i<10;i++){vec4 a=Oa[i+Jo*10];vec3 b=Ob[i+Jo*10];")
r("z=a.xy+vec2(C*v.x-S*v.y,S*v.x+C*v.y);}u=vec2(z.x/E.y,z.y);","z=a.xy+vec2(C*v.x-S*v.y,S*v.x+C*v.y);vec2 oc=Oc[i+Jo*10];if(oc.x>0.){float kk=clamp(k,0.,.8);z+=normalize(vec2(-d.y,d.x))*oc.x*sin(kk*4.6-oc.y)*smoothstep(0.,.6,kk)*w;}}u=vec2(z.x/E.y,z.y);")
# a cabeça anda inteira: miolo firme largo, e só a beirada vazia estica
r("float w=smoothstep(b.x,b.x*.45,f)*","float w=smoothstep(b.x,b.x*(Oc[i+Jo*10].x>0.||Oc[i+Jo*10].y!=0.?.76:.45),f)*")
r("osA=new Float32Array(108),osB=new Float32Array(81)","osA=new Float32Array(120),osB=new Float32Array(90),osC=new Float32Array(60)")
r("(n*9+i)*4);","(n*10+i)*4);");r("(n*9+i)*3)});","(n*10+i)*3);osC.set([j[10]?j[10]*calma:0,j[10]?T*w*L*1.5+f:0],(n*10+i)*2)});")
r("function juntas(T){osB.fill(0);","function juntas(T){osB.fill(0);osC.fill(0);")
r("1.5*am*on(w,f);const s=","1.5*am*on(w,f);const calma=j[10]?1-.85*Math.max(0,Math.min(1,A.b)):1;a*=calma;const s=")
r("gl.uniform3fv(u('Ob'),osB)","gl.uniform3fv(u('Ob'),osB);gl.uniform2fv(u('Oc'),osC)")
r("osB[n*27+1]","osB[n*30+1]")
assert not re.search(r'n\*9|n\*27|Jo\*9',t),'sobrou junta antiga'
open(C,'w').write(t)
F='/home/user/duelo/index.html';t=open(F).read()
r("const PEITO={","const PEITO={m01:[.52,.57,.15,.12],");open(F,'w').write(t);print('hidra certo')
