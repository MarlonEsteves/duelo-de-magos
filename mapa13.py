# mapa com os 12 reinos: a parte de baixo (escola até Ruínas do Sol) é a do mapa anterior, e a de cima é montada aqui. Escreve mapa13.json e duas imagens
import json,re,os,numpy as np
from PIL import Image,ImageFilter
src=open('mapa11.py').read();exec(src[src.index('ab=lambda'):src.index('CT=16')],globals().update(dict(W=804,f=804/512)) or globals())
D='/home/user/duelo/arte/';NM=os.environ.get('NM','w');O=json.load(open('mapa12.json'));old=np.asarray(Image.open('mapat_v45.webp').convert('RGB'),float);HO=old.shape[0]
PC=['k4_711','mp_cle','mp_tem','mp_pir','k3_711','mp_arc','mp_fei','k2_711','mp_gua','mp_dru','k1_711'];OV=150;ALT=round(768*f);PAS=ALT-OV;YK1=3*PAS
t=None
for i,n in enumerate(PC):
    b=ab((n if os.path.exists('arte/'+n+'.png') else 'k0_711')+'.png')
    if t is None:t=b;continue
    c=(t[-OV:].mean((0,1))+b[:OV].mean((0,1)))/2;c=c*.55+255*.36;t=junta(t,b,5+i,c,.9,.6,OV)
t=np.concatenate([t[:10*PAS+500],old[YK1+500:]]);H=t.shape[0];M=H//2
for q,a in((1,t[:M]),(2,t[M:])):Image.fromarray(a.clip(0,255).astype('uint8')).save(D+f'mapa{NM}{q}.webp',quality=76,method=5)
print(t.shape,[os.path.getsize(D+f'mapa{NM}{q}.webp')//1024 for q in(1,2)])
dY=10*PAS-YK1;h=H/8.04;hy=lambda y:round((y/100*HO+dY)/H*100,2);hh=lambda y:round(y*HO/H,2)
N=[[x,hy(y)] for x,y in O['nodo'][:24]]
def desce(d):return re.sub(r'(-?[\d.]+) (-?[\d.]+)',lambda m:f'{m[1]} {float(m[2])+dY/8.04:.1f}',d)
T=[[i,desce(d)] for i,d in O['trilha'] if i<=23];S=[[a,hy(y),i,c,x] for a,y,i,c,x in O['tit'][:5]];F=[[a,x,hy(y),w,hh(z),b] for a,x,y,w,z,b in O['faixa'] if a not in(25,27,30)]
pt=lambda q:(q[0],round(q[1]*h/100,1))
exec(src[src.index('def tr('):src.index('T=[[i,tr(')])
K=lambda i:(lambda x,y:[round(x/5.12,1),round((i*PAS+y*f)/H*100,2)])
# reino, nome, cor, caça(s), ancião
R=json.load(open('mapa_nos.json'));SAI=((345,520),(455,430),(440,270),(330,110),(262,40));k0=K(10);ant=N[23]
for q,(nm,cor,cs,bo) in enumerate(R):
    i=9-q;k=K(i);cz=24+2*q;P=[k(*c) for c in cs]
    T.append([cz,tr(ant,*[k0(*z) for z in SAI],k(262,765),k(256,735),P[0])]);N+=P
    for z in range(1,len(P)):T.append([cz+z,tr(k(256,650),P[z])])
    N.append(k(*bo));b=cz+len(P);T.append([b,tr(k(256,735),k(260,565),N[-1])]);S.append([nm,k(0,118)[1],cz,cor,50]);y0=i*PAS+(30 if i else 0)
    F.append([b,0,round(y0/H*100,2),100,round((PAS+110-(0 if i else 0))/H*100,2),cz]);k0,ant=k,N[-1]
json.dump({'h':round(h,1),'nodo':N,'faixa':F,'trilha':T,'tit':S,'m':round(M/8.04,1)},open('mapa13.json','w'),ensure_ascii=False);print(len(N),len(T),len(F),len(S))
