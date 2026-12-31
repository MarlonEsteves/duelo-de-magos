# sim.py N json;est,est ...
import subprocess,concurrent.futures as c,os,sys,re
N=sys.argv[1];L=[(a.split(';')[0],e) for a in sys.argv[2:] for e in a.split(';')[1].split(',')]
def f(x):
    o=subprocess.run(['node','mf.js',N,x[0],x[1]+(',bem' if ',' not in x[1] else '')],capture_output=True,text=True,env={**os.environ,'INI':'5','TT':'20','L':os.environ.get('L','2')},timeout=110).stdout
    g=re.search(r'fim na rodada ([\d.]+)',o);q=re.search(r'especialista ([\d.]+) (\d+)',o);k=re.search(r'caminho ([\d.]+) (\d+)',o);ab=re.search(r'ABS por partida (.*)',o);t=re.search(r'usar 2\+ rodadas (\d+)',o)
    return x[0],x[1],o.split('\n')[0][28:34].strip()+'%','fim',g and g[1],'esp',q and q[0][13:],'cam',k and k[0][8:],'troca',t and t[1],'abs',ab and ab[1]
with c.ThreadPoolExecutor(4) as p:
    for r in p.map(f,L):print(*r)
