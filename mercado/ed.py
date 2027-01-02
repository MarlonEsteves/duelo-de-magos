t=open('rt/antes/atelie.js').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
i=t.index("async function figura(n,V,e=1.5){");j=t.index(" const M=new Float32Array(T);for(let i=0;i<T;i++)M[i]=Math.max(",i)
t=t[:i]+"""// a pintura tem folga em cima (CAB.K) para o chapéu. Camadas: corpo com a gola livre (CAB.r), cabeça padrão já com o chapéu (CAB.h), presas no mesmo ponto (CAB.p)
// V.h: nada = o chapéu da própria roupa; '-' = cabeça livre; 'h_…' = cosmético. V.m = maga
async function figura(n,V,e=1){const b=n.replace(/_.$/,''),fr=n.slice(-1),sx=b==='apr'?(V.m?'a':'o'):/^ma(1|3|ga)$/.test(b)?'a':'o',R=CAB.r[n],q0=V.h&&R&&CAB.h[sx+fr+'_'+V.h],sem=!!q0,pt=CAB.p[n],P=sem?[[...R,1],[q0[0],q0[1],q0[2],q0[3],pt[0]+q0[4]*pt[2],pt[1]+q0[5]*pt[2],pt[2]]]:[],[im,ms,at,m2]=await Promise.all([img('arte/'+n+'.webp'),img(ATM[n]),sem?img('arte/mercado.webp'):0,sem?img(ATM.cab):0]),bw=Math.round(im.width/CAB.K/2)*2,bh=Math.round(im.height/CAB.K),w=Math.round(bw*e),h=Math.round(bh*e),c=tela(w,h),g=ctx2(c),pc=(i,G,y0=0)=>{for(const[x,y,a,b,X,Y,z]of P)G.drawImage(i,x,y-y0,a,b,X,Y,a*z,b*z)},li=G=>G.clearRect(R[4],R[5],R[2],R[3]);g.imageSmoothingQuality='high';g.scale(e,e);g.drawImage(im,-(im.width-bw)/2,bh-im.height);if(sem){li(g);pc(at,g)}g.setTransform(1,0,0,1,0,0);const I=g.getImageData(0,0,w,h),d=I.data,c2=tela(w,h),g2=ctx2(c2);g2.imageSmoothingEnabled=false;g2.drawImage(ms,0,0,w,h);if(sem){g2.scale(e,e);li(g2);pc(m2,g2,CAB.y)}const q=g2.getImageData(0,0,w,h).data,T=w*h,L=new Uint8Array(T);for(let i=0;i<T;i++)L[i]=Math.round(q[i*4]/40);
 const L0=L.slice();
"""+t[j:]
r("[4,V.botas]]){if(!cor)continue;","[4,V.botas]]){if(!cor)continue;")
r("""d[i*4+z]=d[i*4+z]*(1-a)+(x+(255-x)*l)*a}}}
""","""d[i*4+z]=d[i*4+z]*(1-a)+(x+(255-x)*l)*a}}}
 // pele: troca o tom e guarda a pintura (sombra, rugas, boca e bochecha), canal por canal
 if(V.pele&&V.pele!=='orig'){const m=new Float32Array(T),S=[0,0,0];let t=0;for(let i=0;i<T;i++)if(L[i]===5)m[i]=1;const hs=[0,1,2].map(()=>new Uint32Array(256));for(let i=0;i<T;i++)if(m[i]&&d[i*4+3]>200){for(let z=0;z<3;z++)hs[z][d[i*4+z]]++;t++}if(t>40){for(let z=0;z<3;z++){let s=0,k=0;while(k<255&&(s+=hs[z][k])<t*.6)k++;S[z]=k}const C=H2(V.pele),f=suave(m,w,h,.6*e),es=1-(C[0]*.3+C[1]*.59+C[2]*.11)/255;for(let i=0;i<T;i++){const a=f[i];if(a<=0)continue;for(let z=0;z<3;z++){const q=d[i*4+z]/Math.max(S[z],8),x=q<1?C[z]*Math.pow(q,1-.25*es):C[z]+(255-C[z])*Math.min(1,(q-1)*(1.1-.45*es));d[i*4+z]=d[i*4+z]*(1-a)+x*a}}}}
""")
r(" g.putImageData(I,0,0);c.partes=pode;return c}"," g.putImageData(I,0,0);const o=tela(Math.round(w*CAB.K/2)*2,Math.round(h*CAB.K)),G=ctx2(o),oy=o.height-h;G.drawImage(c,(o.width-w)/2,oy);if(sem){G.save();G.beginPath();G.rect(0,0,o.width,oy);G.clip();G.translate((o.width-w)/2,oy);G.scale(e,e);G.imageSmoothingQuality='high';pc(at,G);G.restore()}return o}")
# cabelo claro na pintura: pouco brilho por cima e mais contraste entre os fios, para a cor nova não ficar listrada
r("gm=k===2&&md<.3?.62:1,br=k===2?.3:.22","gm=k===2?(md<.3?.62:md>.5?1.45:1):1,br=k===2?.3*cl(1.5-1.45*md,.14,1):.22")
t=t.replace("const[k,cor]of[[1,V.capa],[2,V.cabelo],[3,V.chapeu],[4,V.botas]]","const[k,cor]of[[1,V.capa],[2,V.cabelo],[3,V.chapeu],[4,V.botas]]")
open('atelie.js','w').write(t)
# borrão: a conta da borda repetia a primeira linha até o fim quando a figura encosta no topo (chapéu alto) e riscava o cabelo
t=open('atelie.js').read();assert t.count("z=a[o]*(r+1)")==1 and t.count("z=b[x]*(r+1)")==1
t=t.replace("z=a[o]*(r+1)","z=a[o]*r").replace("z=b[x]*(r+1)","z=b[x]*r");open('atelie.js','w').write(t)
