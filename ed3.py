t=open('historia.js').read()
i=t.index("const suave=");j=t.index("/*VIVA*/")
t=t[:i]+r'''const suave=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)},
 // escada: 20 passos, um pé de cada vez. a = quanto já subiu (0 a 1), v = qual pé
 PASSO=.6,NPAS=20,sobe=t=>{const q=Math.min(NPAS,Math.max(0,(t-.9)/PASSO)),n=Math.min(NPAS-1,Math.floor(q)),f=q-n,a=(n+suave(f/.7))/NPAS,k=1-Math.pow(.33,a);return{a,v:n%2?-1:1,pulo:Math.sin(Math.PI*Math.min(1,f/.7)),h:.2*Math.pow(.33,a),x:.79-.262*k/.67,y:.955-.405*k/.67}},CONTO=[
 {img:'hist0',po:[[1,.85,.5],[1,-1]],foco:[.53,.37],luz:t=>.13+.1*Math.max(0,Math.sin(t*2.1))**6+.05*Math.sin(t*9)*Math.sin(t*3.3),cam:t=>[.5,.42,1.16-.1*suave(t/14)],t:['No começo, dois dragões cuidavam deste mundo: o <b>Celestial</b>, da luz, e o <b>Abissal</b>, da escuridão.','Até que cada um quis o mundo só para si, e começou uma guerra.']},
 {img:'hist4',po:[[1,.9,.6],[.6,-1.5]],foco:[.5,.3],luz:t=>.08+.06*Math.sin(t*3),cam:t=>[.5,.5-.05*suave(t/12),1.12-.08*suave(t/12)],t:['Quatro magos decidiram lutar juntos: um de água, um de fogo, um de ar e um de terra.','Separados, eles perderiam. Unidos, expulsaram os dois dragões.']},
 // o dragão vem de longe, para onde a cabeça aponta, e cresce até passar por cima
 {img:'hist1',po:[[1,1,.8],[2,-.4]],cam:t=>[.5,.46-.02*suave(t/12),1.1-.08*suave(t/12)],sp:[{img:'drv',tipo:1,eixo:[.5,.55],em:t=>{const k=((t-2.2)%13)/7.5;if(k<0||k>1)return[0,0,.1,0];const p=Math.pow(k,1.9);return[.6-1.02*p,.315-.15*p+.05*p*Math.sin(t*2.7-1.2),.022+.62*Math.pow(k,2.6),Math.min(1,k*7)]}}],t:['Os magos dividiram o mundo em reinos, e cada reino tem um <b>mestre</b> para protegê-lo.','Passou tanto tempo que os dragões viraram lenda. Até hoje.']},
 {img:'hist3',po:[[1,.55,.2],[1,-2.5]],cam:t=>[.5,.5,1.02+.1*suave(t/10)],t:['As feras fugiram da floresta com medo do dragão, e uma delas atacou a sua vila.','Você levantou a mão para se defender, e dela saiu <b>fogo</b>.']},
 {img:'hist2',po:[[1,1,.75],[1,-.5]],luz:t=>suave((t-12)/4)*.55,cam:t=>{const k=suave(t/14);return[.62-.1*k,.62-.1*k,1.3-.24*k]},sp:[
  {img:'passo',tipo:2,eixo:[.5,.97],em:t=>{const s=sobe(t);return[s.x+s.v*.006*s.pulo*(s.h/.2),s.y-.012*s.pulo*(s.h/.2),s.h*(1+.012*s.pulo),1-suave((s.a-.94)/.06),s.v]}},
  {nevoa:1.5,tipo:3,eixo:[.5,.5],em:t=>{const s=sobe(t);return[s.x,s.y+.012,.05+s.h*.62,.95*(1-suave((s.a-.85)/.15))]}},
  {nevoa:2.4,tipo:3,fase:9,eixo:[.5,.5],em:()=>[.78,.93,.26,.75]}],t:['A fera fugiu, mas o fogo quase queimou a vila. Você tem o dom, só não sabe controlar.','Ao amanhecer, você partiu para a <b>Escola de Magia</b>.']},
 {img:'fundo3',sala:1,po:[[1,.9,.6],[.6,-.5]],cam:t=>[.5,.42,1.12-.08*suave(t/12)],t:[`Os professores <b>${PROF[0]}</b> e <b>${PROF[1]}</b> já sabiam do dragão.`,'“Os mestres vão precisar de novos magos. Aprenda, passe na prova final e conquiste o seu lugar.”']}];
'''+t[j:]
open('historia.js','w').write(t)
v=open('viva.js').read()
def r(a,b,n=1):
    global v;assert v.count(a)==n,(v.count(a),a);v=v.replace(a,b)
r("uniform float T,G,P;uniform vec3 S,D;","uniform float T,G,P;uniform vec3 S,D;uniform vec2 O;")
r("(v-vec2(.535,.485))","(v-O)",2)
r("uniform float T,A,F,P;uniform vec2 B;\n","uniform float T,A,F,P;uniform vec2 B;\nfloat h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}\nfloat n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}\n")
r("void main(){vec2 q=u;if(F>.5","void main(){vec2 q=u;if(F>2.5){vec2 d=(u-.5)*2.;float m=smoothstep(1.,.15,length(d)),a=n(u*vec2(5.,3.)+vec2(T*.35,-T*.12))*.6+n(u*vec2(11.,7.)+vec2(-T*.3,-T*.25))*.4;a=smoothstep(.12,.75,a*m+m*.28)*m*A;gl_FragColor=vec4(vec3(.93,.97,1.)*P,1.)*a;return;}\n if(F>.5")
r("if(F>1.5){float w=smoothstep(.25,1.,q.y);q.x+=sin(T*7.)*.035*w*step(q.y,.86);}","if(F>1.5){float w=smoothstep(.2,.7,q.y)*smoothstep(.8,.7,q.y);q.x+=sin(T*3.5+q.y*5.)*.02*w;}")
r("...(c.sp||[]).map(s=>tx(s.img))","...(c.sp||[]).map(s=>s.nevoa?{r:s.nevoa}:tx(s.img))")
r("g.uniform1f(F.u('G'),c.luz?c.luz(t):0);","g.uniform1f(F.u('G'),c.luz?Math.max(0,c.luz(t)):0);g.uniform2f(F.u('O'),...(c.foco||[.535,.485]));")
r("const[x,y,h,al]=s.em(t)","const[x,y,h,al,vi=1]=s.em(t)")
r("(x-w*s.eixo[0]-x0)/sx,(y-h*s.eixo[1]-y0)/sy,w/sx,h/sy","(x-vi*w*s.eixo[0]-x0)/sx,(y-h*s.eixo[1]-y0)/sy,vi*w/sx,h/sy")
r("g.bindTexture(g.TEXTURE_2D,sp[i].t);","g.bindTexture(g.TEXTURE_2D,sp[i].t||I.t);")
open('viva.js','w').write(v)
s=open('oculto_ui.py').read();s=s.replace('"68.5714"','"87.2727"');open('oculto_ui.py','w').write(s)
