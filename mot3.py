import subprocess,concurrent.futures as c,os,sys,re
N=sys.argv[1];J=sys.argv[2]
def f(e):
    o=subprocess.run(['node','mg2.js',N,J,e+',bem'],capture_output=True,text=True,env={**os.environ,'INI':'5','TT':'20','L':'2'},timeout=280).stdout
    tz=re.search(r'TRANS.*',o);return e,tz and tz[0],re.search(r'bem\s+(\d+)|(\d+)\s+rodadas',o)[0],re.search(r'fim na rodada ([\d.]+)',o)[1]
with c.ThreadPoolExecutor(3) as p:
    for r in p.map(f,sys.argv[3:]):print(*r,flush=True)
