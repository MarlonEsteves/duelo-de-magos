import json,urllib.request,subprocess,os,concurrent.futures as c
R='OpenVINO/FLUX.2-klein-4B-int8-ov'
d=json.load(urllib.request.urlopen(f'https://huggingface.co/api/models/{R}?blobs=true'))
def f(s):
    n=s['rfilename'];o='ov8/'+n;os.makedirs(os.path.dirname(o),exist_ok=True)
    if os.path.exists(o) and os.path.getsize(o)==s['size']:return n,'ok'
    subprocess.run(['curl','-sL','--retry','3','-o',o,f'https://huggingface.co/{R}/resolve/main/{n}']);return n,s['size'],os.path.getsize(o)==s['size']
with c.ThreadPoolExecutor(6) as p:
    for r in p.map(f,d['siblings']):print(*r)
