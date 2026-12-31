import subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
P="{const ms=M.montaSo;M.montaSo=function(X,O,...r){if(X.arma||this.junta(X)<this.PECAS||!X.cam)return false;const k=this.CAJCL[X.cam];return this.jun(X,k)>=this.PECAS?this.monta(X,k):false};M.desmontaSo=()=>false}"
def go(a):
    n,o,h,N=a
    r=subprocess.run(['node','dur4.js',str(N),h,'1'],env={**os.environ,'NOVA':'1','RG':os.getcwd()+'/clreg.js','NOME':n,'OP':o},capture_output=True,text=True,timeout=58);return '\n'.join(x for x in r.stdout.split('\n') if x.startswith('RES')) or r.stderr[-400:]
def roda(V,N=2000):
    with ThreadPoolExecutor(4) as e:
        for r in e.map(go,[(n,o,h,N) for n,o,h in V]):print(r)
