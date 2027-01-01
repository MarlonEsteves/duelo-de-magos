# os efeitos pequenos saem todos de arte/fx.webp
import json
F='/home/user/duelo/index.html';t=open(F).read();T=json.load(open('fx_lugar.json'))
def r(a,b):
    global t;assert t.count(a)==1,(t.count(a),a[:80]);t=t.replace(a,b)
r("function carregaFX(){if(calmo||carregaFX.ja)return;carregaFX.ja=1;for(const n of FXN)if(FIG[n]){const i=new Image();i.onload=()=>{","const FXL="+json.dumps(T,separators=(',',':'))+";\nfunction carregaFX(){if(calmo||carregaFX.ja)return;carregaFX.ja=1;const fx=new Image();let vz=0;fx.onerror=()=>{if(++vz<6)setTimeout(()=>{fx.src='arte/fx.webp?v='+vz},700*vz)};setTimeout(()=>{fx.src='arte/fx.webp'});for(const n of FXN)if(FIG[n]){const q=FXL[n],i=q?fx:new Image(),pr=()=>{")
r("c.width=i.width;c.height=i.height;const g=c.getContext('2d');g.drawImage(i,0,0);if(n[1]==='x')","c.width=q?q[2]:i.width;c.height=q?q[3]:i.height;const g=c.getContext('2d');q?g.drawImage(i,...q,0,0,q[2],q[3]):g.drawImage(i,0,0);if(n[1]==='x')")
r("FX[n]=c};i.src='arte/'+n+'.webp'}}","FX[n]=c};i.addEventListener('load',pr,{once:true});if(!q)i.src='arte/'+n+'.webp'}}")
open(F,'w').write(t);print('folha certo')
