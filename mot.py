import subprocess,concurrent.futures as c,os,sys,re
N=sys.argv[1]
def f(e):
    try:o=subprocess.run(['node','mf.js',N,'{}',e+',bem'],capture_output=True,text=True,env={**os.environ,'INI':'5','TT':'20','L':'2'},timeout=280).stdout
    except Exception as x:return e,'tempo'
    g=re.search(r'fim na rodada ([\d.]+)',o);return e,o.split('\n')[0][28:40].strip(),'fim',g and g[1],re.sub(r'.*(9: \S+ n\S+).*?(13: \S+ n\S+).*',r'\1 \2',(re.search('OURO.*',o)or[''])[0])
with c.ThreadPoolExecutor(3) as p:
    for r in p.map(f,sys.argv[2:]):print(*r,flush=True)
