# a cena não pode sumir: imagem atrasada, falha de rede e placa gráfica derrubada pelo celular. Roda por último
D='/home/user/duelo/'
def abre(f):
    global t;t=open(D+f).read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
abre('cena.js')
# tenta de novo quando a imagem falha; se desistir, esquece para poder pedir outra vez
i=t.index("const carrega=n=>pronto[n]||");j=t.index("i.onerror=j;i.src='arte/'+n}));",i)
corpo=t[i:j]
corpo=corpo.replace("new Promise((r,j)=>{const i=new Image();i.onload=()=>{","new Promise((r,j)=>{let v=0;const g0=gl,pega=()=>{const i=new Image();i.onload=()=>{if(gl!==g0)return j();")
t=t[:i]+corpo+"i.onerror=()=>{if(++v<6&&gl===g0)setTimeout(pega,400*v*v);else{delete pronto[n];j()}};i.src='arte/'+n+(v?'?v='+v:'')};pega()}));\n// Vazio: textura transparente no lugar de quem ainda não chegou, para o resto da cena não travar\nlet vz=null;const Vazio=()=>{if(!vz){const x=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);vz={t:x,p:1}}return vz},tx=n=>tex[n]||Vazio();"+t[j+len("i.onerror=j;i.src='arte/'+n}));"):]
s("if(N.some(n=>!tex[n]))return;","if(!tex[N[0]])return;")
s("gl.bindTexture(gl.TEXTURE_2D,tex[n].t)});","gl.bindTexture(gl.TEXTURE_2D,tx(tex[n.replace(/m?\\.webp$/,'.webp')]&&tex[n.replace(/m?\\.webp$/,'m.webp')]||/^(caj|fundo)/.test(n)?n:'').t)});")
s("p=tex[x.img+'.webp'].p,dt","p=tx(x.img+'.webp').p,dt")
s("tex[c.img+'.webp'].p","tx(c.img+'.webp').p",2);s("tex[N[n]].p","tx(N[n]).p");s("tex[N[7]].p","tx(N[7]).p")
# quem está na cena e não chegou é pedido de novo até chegar
s("Promise.all(nomes(e).map(carrega)).then(roda,()=>{});roda()","const pede=()=>est===e&&ok&&Promise.all(nomes(e).map(carrega)).then(roda,()=>setTimeout(pede,1500));pede();roda()")
# o celular derrubou a placa gráfica: começa uma tela nova
s("cv.addEventListener('webglcontextlost',e=>{e.preventDefault();ok=false;","const meu=cv;cv.addEventListener('webglcontextlost',e=>{e.preventDefault();if(cv!==meu)return;ok=false;meu.remove();cv=null;extra=null;vz=null;tex={};pronto={};U={};est=null;")
s("function pintaCena(){if(!ok||!est||","function pintaCena(){if(!ok||!est||!cv||");s("raf=0;if(!ok||!cv.isConnected","raf=0;if(!ok||!cv||!cv.isConnected")
# solta da memória do celular o que não será mais usado
s("desloca(q,dx,dy,s){","larga(l){if(gl)for(const n of l)if(tex[n]&&!(est&&nomes(est).includes(n))){gl.deleteTexture(tex[n].t);delete tex[n];delete pronto[n]}},\n desloca(q,dx,dy,s){")
open(D+'cena.js','w').write(t)
abre('index.html')
s("const eu={liga,get ok()","const eu={liga,zera(){ok=false;indo=null;vivos.length=0;for(const n in E)delete E[n]},get ok()")
s("document.addEventListener('cena',()=>{app.querySelector('.gl')?.remove();if(app.querySelector('.arena>svg'))pinta()});","""let caiu=0;document.addEventListener('cena',()=>{app.querySelector('.gl')?.remove();Ef.zera();if(app.querySelector('.arena>svg'))pinta();if(caiu++<8)setTimeout(()=>prepara(E.luta),500)});""")
# os monstros baixam cedo, um de cada vez, sem ocupar a memória da placa
i=t.index("const traz=el=>");j=t.index("\n",i)
t=t[:i]+"""const GUARDA={},baixa=n=>GUARDA[n]||(GUARDA[n]=new Promise(r=>{let v=0;const i=new Image(),f=()=>{i.src='arte/'+n+(v?'?v='+v:'')};i.onload=()=>r(i);i.onerror=()=>{if(++v<6)setTimeout(f,500*v*v);else{delete GUARDA[n];r(null)}};f()})),arq=nb=>[nb+'.webp',nb+'m.webp'],
 figM=mo=>'m'+mo.el+(mo.nivel-1),traz=l=>l.reduce((p,n)=>p.then(()=>baixa(n)),Promise.resolve()),todosM=()=>traz([0,1,2,3].flatMap(e=>[0,1,2].flatMap(i=>FIG['m'+e+i]?arq('m'+e+i):[]))),
 // põe o monstro na placa antes de a luta abrir; espera no máximo 6 s
 chama=async nb=>{if(!usaGL())return;const p=Promise.all(arq(nb).map(n=>Cena.carrega(n))).then(()=>1,()=>0);if(await Promise.race([p,T(250).then(()=>2)])===2){msg('<b>O monstro está chegando</b>');await Promise.race([p,T(6000)])}};"""+t[j:]
s("E.prox=[X,el];","E.prox=[X,el];traz([X,el].flatMap(e=>[0,1,2].flatMap(i=>arq('m'+e+i))));")
s("F=[0,0],levas=[];let fs;","F=[0,0],levas=[];let fs;const nbs=par.map(figM);if(usaGL()){Cena.carrega(arq(nbs[1])[0]).catch(()=>{});await chama(nbs[0])}")
s("E.drag=M.sorteia();","{E.drag=M.sorteia();traz(arq(DRA[E.drag].img))}")
s("E.ele.mon=null;E.mon=null;E.prox=null;","E.ele.mon=null;E.mon=null;E.prox=null;setTimeout(()=>{if(usaGL())Cena.larga(nbs.flatMap(n=>[...arq(n),n+'b.webp']))},1500);")
s("leva(0);cena('ele',m2);","if(usaGL())await chama(nbs[1]);leva(0);cena('ele',m2);")
s("{pinta();Ef.liga()}})}","{pinta();Ef.liga()}if(!k&&E?.luta===l&&n===99&&window.WebGL2RenderingContext&&(prepara.v=(prepara.v||0)+1)<6)setTimeout(()=>prepara(l),3000)})}")
s("await oferta();await montar()}rola()}","await oferta();await montar()}if(E.rod===1)setTimeout(todosM,2500);rola()}")
s('src="arte/m${el}${i}.webp" alt="">','src="arte/m${el}${i}.webp" alt="" onerror="this.onerror=null;setTimeout(()=>{this.src+=\'?v=1\'},900)">')
open(D+'index.html','w').write(t)
