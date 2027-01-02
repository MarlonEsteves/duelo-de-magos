t=open('rt/antes/atelie.js').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
i=t.index("async function figura(n,V,e=1.5){");j=t.index(" const M=new Float32Array(T);for(let i=0;i<T;i++)M[i]=Math.max(",i)
t=t[:i]+"""// a pintura tem folga em cima (CAB.K) para o chapéu. Camadas: corpo com a gola livre (CAB.r), cabeça padrão já com o chapéu (CAB.h), presas no mesmo ponto (CAB.p)
// V.h: nada = o chapéu da própria roupa; '-' = cabeça livre; 'h_…' = cosmético. V.m = maga
const negra=p=>{if(!p||p==='orig')return 0;const c=H2(p);return c[0]*.3+c[1]*.59+c[2]*.11<108};
// tom escuro: rosto negro próprio (n = maga, m = mago), também com o chapéu da própria roupa
async function figura(n,V,e=1){const b=n.replace(/_.$/,''),fr=n.slice(-1),s0=b==='apr'?(V.m?'a':'o'):/^ma(1|3|ga)$/.test(b)?'a':'o',ng=negra(V.pele),sx=ng?(s0==='a'?'n':'m'):s0,Vh=V.h||(ng&&b!=='apr'?({mago:'o_mago',mg3:'o_mg3',maga:'o_maga',ma3:'o_ma3'})[b]||'-':''),R=CAB.r[n],q0=Vh&&R&&CAB.h[sx+fr+'_'+Vh],sem=!!q0,pt=CAB.p[n],P=sem?[[...R,1],[q0[0],q0[1],q0[2],q0[3],pt[0]+q0[4]*pt[2],pt[1]+q0[5]*pt[2],pt[2]]]:[],[im,ms,at,m2]=await Promise.all([img('arte/'+n+'.webp'),img(ATM[n]),sem?img('arte/mercado.webp'):0,sem?img(ATM.cab):0]),bw=Math.round(im.width/CAB.K/2)*2,bh=Math.round(im.height/CAB.K),w=Math.round(bw*e),h=Math.round(bh*e),c=tela(w,h),g=ctx2(c),pc=(i,G,y0=0)=>{for(const[x,y,a,b,X,Y,z]of P)G.drawImage(i,x,y-y0,a,b,X,Y,a*z,b*z)},li=G=>G.clearRect(R[4],R[5],R[2],R[3]);g.imageSmoothingQuality='high';g.scale(e,e);g.drawImage(im,-(im.width-bw)/2,bh-im.height);if(sem){li(g);pc(at,g)}g.setTransform(1,0,0,1,0,0);const I=g.getImageData(0,0,w,h),d=I.data,c2=tela(w,h),g2=ctx2(c2);g2.imageSmoothingEnabled=false;g2.drawImage(ms,0,0,w,h);if(sem){g2.scale(e,e);li(g2);pc(m2,g2,CAB.y)}const q=g2.getImageData(0,0,w,h).data,T=w*h,L=new Uint8Array(T);for(let i=0;i<T;i++)L[i]=Math.round(q[i*4]/40);
 const L0=L.slice();
"""+t[j:]
r("[4,V.botas]]){if(!cor)continue;","[4,V.botas]]){if(!cor)continue;")
r("""d[i*4+z]=d[i*4+z]*(1-a)+(x+(255-x)*l)*a}}}
""","""d[i*4+z]=d[i*4+z]*(1-a)+(x+(255-x)*l)*a}}}
 // pele: o tom novo entra pela luz da pintura (sombra quente, brilho quente), sem cinza nem verde; 6 = rosto negro, já pintado no tom
 if(V.pele&&V.pele!=='orig')for(const k of[5,6]){const m=new Float32Array(T),hs=[0,1,2].map(()=>new Uint32Array(256));let t=0;for(let i=0;i<T;i++)if(L[i]===k){m[i]=1;if(d[i*4+3]>200){for(let z=0;z<3;z++)hs[z][d[i*4+z]]++;t++}}if(t<40)continue;const S=hs.map(H=>{let s=0,a=0;while(a<255&&(s+=H[a])<t*.55)a++;return Math.max(a,8)}),_=b==='apr'&&!sem&&S.splice(0,3,214,150,112),C=H2(V.pele),f=suave(m,w,h,.6*e),lu=(r,g,b)=>r*.3+g*.59+b*.11,lS=lu(...S),lC=lu(...C)/255,BR=[255,205,165],es=1-lC;
  for(let i=0;i<T;i++){const a=f[i];if(a<=0)continue;const o=i*4,q=lu(d[o],d[o+1],d[o+2])/lS,cr=cl(d[o]/Math.max(d[o+1],1)/(S[0]/S[1]),.8,1.5);for(let z=0;z<3;z++){let x;if(k===6){const u=d[o+z]/S[z];const v=q*.65+u*.35;x=u<1?C[z]*Math.pow(u,.96):C[z]*(1+Math.min(v-1,1.3)*(.62-.5*cl(lC-.24,0,.2)))+BR[z]*Math.max(0,v-2)*.10}else{x=q<1?C[z]*Math.pow(q,[.82,1,1.1][z]*(1-.12*es)):C[z]+(BR[z]-C[z])*Math.min(1,(q-1)*(.95-.55*es));x*=z?Math.pow(cr,-.35):Math.pow(cr,.2)}d[o+z]=d[o+z]*(1-a)+Math.min(255,x)*a}}}
""")
r(" g.putImageData(I,0,0);c.partes=pode;return c}"," g.putImageData(I,0,0);const o=tela(Math.round(w*CAB.K/2)*2,Math.round(h*CAB.K)),G=ctx2(o),oy=o.height-h;G.drawImage(c,(o.width-w)/2,oy);if(sem){G.save();G.beginPath();G.rect(0,0,o.width,oy);G.clip();G.translate((o.width-w)/2,oy);G.scale(e,e);G.imageSmoothingQuality='high';pc(at,G);G.restore()}return o}")
# cabelo claro na pintura: pouco brilho por cima e mais contraste entre os fios, para a cor nova não ficar listrada
r("gm=k===2&&md<.3?.62:1,br=k===2?.3:.22","gm=k===2?(md<.3?.62:md>.5?1.45:1):1,br=k===2?.3*cl(1.5-1.45*md,.14,1):.22")
t=t.replace("const[k,cor]of[[1,V.capa],[2,V.cabelo],[3,V.chapeu],[4,V.botas]]","const[k,cor]of[[1,V.capa],[2,V.cabelo],[3,V.chapeu],[4,V.botas]]")
open('atelie.js','w').write(t)
# borrão: a conta da borda repetia a primeira linha até o fim quando a figura encosta no topo (chapéu alto) e riscava o cabelo
t=open('atelie.js').read();assert t.count("z=a[o]*(r+1)")==1 and t.count("z=b[x]*(r+1)")==1
t=t.replace("z=a[o]*(r+1)","z=a[o]*r").replace("z=b[x]*(r+1)","z=b[x]*r");open('atelie.js','w').write(t)

# cabelo quase preto (tranças): a cor nova abre o contraste da pintura, para os fios continuarem aparecendo
t=open('atelie.js').read();a="const r=Math.pow(v[i]/Math.max(md,.05),gm),b=Math.min(r,1.25)*(1-chao)+chao";assert t.count(a)==1
t=t.replace(a,"const r=Math.pow(v[i]/Math.max(md,.05),gm),b=preto?.2+1.0*Math.pow(cl((v[i]-lo)/Math.max(hi-lo,.02),0,1),.75):Math.min(r,1.25)*(1-chao)+chao")
a="const[md,hi]=perc(v,k,[.55,.98])";assert t.count(a)==1
t=t.replace(a,"const[md,hi,lo]=perc(v,k,[.55,.98,.04]),preto=k===2&&ng&&md<.2");a="if(k===2)v=borra(v,w,h,.45*e);";assert t.count(a)==1
t=t.replace(a,"if(k===2&&!(ng&&s0==='a'))v=borra(v,w,h,.45*e);");open('atelie.js','w').write(t)
# ponta do chapéu: fica na folga de cima, sai inteira e na mesma cor do resto
t=open('atelie.js').read()
a="if(sem){G.save();G.beginPath();G.rect(0,0,o.width,oy);G.clip();G.translate((o.width-w)/2,oy);G.scale(e,e);G.imageSmoothingQuality='high';pc(at,G);G.restore()}return o}";assert t.count(a)==1
t=t.replace(a,"if(oy>0){const p=tela(o.width,oy),g3=ctx2(p);g3.imageSmoothingQuality='high';g3.translate((o.width-w)/2,oy);g3.scale(e,e);if(sem)pc(at,g3);else g3.drawImage(im,-(im.width-bw)/2,bh-im.height);if(rc&&(!sem||Vh[0]==='o')){g3.setTransform(1,0,0,1,0,0);const J=g3.getImageData(0,0,p.width,oy),x=J.data;for(let i=0;i<x.length;i+=4){if(!x[i+3])continue;const a=cl((x[i+2]-x[i])/Math.max(x[i+2]*.15,2),0,1);if(!a)continue;const v=(x[i]*.299+x[i+1]*.587+x[i+2]*.114)/255,b=Math.min(v/Math.max(rc[0],.05),1.25),l=cl((v-rc[0])/Math.max(rc[1]-rc[0],.02),0,1)**2*.22;for(let z=0;z<3;z++){const q=Math.min(255,rc[2][z]*b);x[i+z]=x[i+z]*(1-a)+(q+(255-q)*l)*a}}g3.putImageData(J,0,0)}G.drawImage(p,0,0)}return o}")
a="preto=k===2&&ng&&md<.2";assert t.count(a)==1
t=t.replace(a,a+",_r=k===3&&(rc=[md,hi,H2(cor)])")
a=" const L0=L.slice();\n";assert t.count(a)==1
t=t.replace(a,a+" let rc=0;\n");open('atelie.js','w').write(t)
