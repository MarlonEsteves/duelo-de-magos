# dragão de Água: a cauda pintada segue um caminho novo, inteira à vista, até uma ponta fina
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
K=4;X=110 # folga à direita
im=Image.open('el0t_1601.png').convert('RGB');W,H=im.size;src=np.asarray(im,float);bg=src[330:380,575:620].reshape(-1,3);bg=np.median(bg,0)
Z=lambda L:np.array([(x/5+540,y/5+220) for x,y in L],float)
def curva(P,n):
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    # Catmull-Rom
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        t=np.linspace(0,1,40,endpoint=False)[:,None];a,b,c,e=Q[i-1:i+3];o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-e)*t**2+(-a+3*b-3*c+e)*t**3))
    o=np.vstack(o+[P[-1:]]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))];u=np.linspace(0,d[-1],n);return np.c_[np.interp(u,d,o[:,0]),np.interp(u,d,o[:,1])]
N=900
baixo=curva(Z([(235,1300),(300,1290),(500,1236),(640,1128),(738,1000),(776,870),(770,712),(724,568),(628,434),(508,326),(368,226)]),N)
cima=curva(Z([(262,978),(330,992),(480,955),(556,870),(580,745),(550,617),(445,460),(294,312),(232,262),(215,248),(205,242)]),N)
# apaga a cauda antiga e as bolinhas
E=Image.new('L',(W*K,H*K),0);d=ImageDraw.Draw(E);pol=Z([(300,1310),(500,1262),(655,1148),(765,1005),(800,870),(792,705),(745,555),(645,418),(522,308),(380,205),(215,128),(170,135),(105,190),(205,255),(290,330),(430,470),(530,615),(560,745),(540,850),(470,935),(330,980)])*K
d.polygon([tuple(p) for p in pol],fill=255)
for x,y,r in[(278,150,38),(342,182,30),(438,248,30),(482,285,38),(608,375,46),(733,530,46),(790,665,58),(812,795,48),(797,930,52),(182,262,40),(288,328,27),(370,400,64),(490,555,34),(525,592,24),(546,672,32),(570,755,16),(530,885,44),(470,945,44),(395,970,40)]:
    a,b=(x/5+540)*K,(y/5+220)*K;q=r/5*K;d.ellipse((a-q,b-q,a+q,b+q),fill=255)
E=np.asarray(E.resize((W,H),1).filter(ImageFilter.GaussianBlur(.8)),float)[...,None]/255
base=src*(1-E)+bg*E;tela=np.full((H,W+X,3),bg);tela[:,:W]=base
# borda de emenda do fundo à direita
for i in range(W-12,W):tela[:,i]=tela[:,i]*(1-(i-W+12)/12)+bg*(i-W+12)/12
# caminho novo
c0=(baixo[0]+cima[0])/2;w0=np.hypot(*(baixo[0]-cima[0]))/2
alvo=curva([c0,(606,452),(650,455),(700,446),(746,420),(780,382),(800,340)],N)
t=np.gradient(alvo,axis=0);t/=np.hypot(*t.T)[:,None];n=np.c_[-t[:,1],t[:,0]] # para baixo
u=np.linspace(0,1,N);larg=w0*1.06*(1-.66*u**1.1)*np.sqrt(np.clip(1-np.clip((u-.86)/.14,0,1)**2.2,0,1))
n0=(baixo[0]-cima[0])/np.hypot(*(baixo[0]-cima[0]));k=np.clip(u/.12,0,1)[:,None];n=n0*(1-k)+n*k;n/=np.hypot(*n.T)[:,None]
big=Image.fromarray(tela.clip(0,255).astype('uint8')).resize(((W+X)*K,H*K),3);B=np.asarray(big,float).copy()
S=np.asarray(im.resize((W*K,H*K),3),float).copy()
# a bolinha em cima da cauda dá lugar ao couro vizinho
def zz(x,y):return int((x/5+540)*K),int((y/5+220)*K)
x0,y0=zz(585,790);x1,y1=zz(715,910);dx,dy=zz(560,700)[0]-zz(570,820)[0],zz(560,700)[1]-zz(570,820)[1]
e=Image.new('L',(x1-x0,y1-y0),0);ImageDraw.Draw(e).ellipse((7,7,x1-x0-7,y1-y0-7),fill=255);e=np.asarray(e.filter(ImageFilter.GaussianBlur(6)),float)[...,None]/255
S[y0:y1,x0:x1]=S[y0:y1,x0:x1]*(1-e)+S[y0+dy:y1+dy,x0+dx:x1+dx].copy()*e
M=240;v=np.linspace(-1,1,M)
al=np.zeros(B.shape[:2]);acc=np.zeros(B.shape)
fin=np.linspace(0,N-1,N*4);cx=np.c_[np.interp(fin,range(N),alvo[:,0]),np.interp(fin,range(N),alvo[:,1])];nn=np.c_[np.interp(fin,range(N),n[:,0]),np.interp(fin,range(N),n[:,1])];lw=np.interp(fin,range(N),larg);bx=np.c_[np.interp(fin*.97,range(N),baixo[:,0]),np.interp(fin*.97,range(N),baixo[:,1])];ci=np.c_[np.interp(fin*.97,range(N),cima[:,0]),np.interp(fin*.97,range(N),cima[:,1])]
for q in v:
    px=cx+nn*(q*lw)[:,None];f=(q*.93+1)/2;s=ci*(1-f)+bx*f
    xi=(px[:,0]*K).round().astype(int);yi=(px[:,1]*K).round().astype(int);sx=(s[:,0]*K).round().astype(int).clip(0,W*K-1);sy=(s[:,1]*K).round().astype(int).clip(0,H*K-1)
    esc=1-.35*max(0,abs(q)-.8)/.2
    acc[yi,xi]=S[sy,sx]*esc;al[yi,xi]=1
# espinhos em cima, diminuindo
sp=[]
for uu in(.0,.13,.26,.38,.5,.61,.71,.8,.88):
    i=int(uu*(N-1));p=alvo[i]-n[i]*larg[i]*.9;h=17*(1-uu)+9;b=9*(1-uu)+5;sp.append([tuple((p-t[i]*b)*K),tuple((p+t[i]*h*.75-n[i]*h)*K),tuple((p+t[i]*b)*K)])
Es=Image.new('RGBA',((W+X)*K,H*K),(0,0,0,0));de=ImageDraw.Draw(Es)
for a,m,c in sp:
    de.polygon([a,m,c],fill=(24,74,112,255));g=((a[0]+c[0])/2,(a[1]+c[1])/2);de.polygon([a,m,g],fill=(58,150,196,255));de.line([a,m,c],fill=(10,34,58,255),width=3)
# chifres de bronze na ponta, como os da cabeça
for uu,lado,L_,g_ in((.80,-1,30,.75),(.84,1,28,.75),(.93,-1,36,.42),(.95,1,34,.42),(.985,0,40,0)):
    i=int(uu*(N-1));dr=t[i]*(1-abs(lado)*g_)+n[i]*lado*(.45+g_);dr/=np.hypot(*dr);p=alvo[i]+n[i]*lado*larg[i]*.7-dr*3;pe_=np.array([-dr[1],dr[0]]);q=[];o_=[]
    for f in np.linspace(0,1,14):
        c=p+dr*L_*f-n[i]*0-np.array([0,1])*(5*f*f);w_=5.2*(1-f)+.2;q.append(tuple((c+pe_*w_)*K));o_.append(tuple((c-pe_*w_)*K))
    m_=[((a[0]+b[0])/2,(a[1]+b[1])/2) for a,b in zip(q,o_)]
    de.polygon(q+o_[::-1],fill=(112,84,52,255));de.polygon((o_ if o_[3][1]<q[3][1] else q)+m_[::-1],fill=(188,154,104,255));de.line(q+o_[::-1]+[q[0]],fill=(48,32,20,255),width=3)
Es=np.asarray(Es,float);ae=Es[...,3:]/255;B=B*(1-ae)+Es[...,:3]*ae
A=Image.fromarray((al*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3));vaz=(np.asarray(A)>0)&(al==0)
if vaz.any():
    bl=np.asarray(Image.fromarray(acc.clip(0,255).astype('uint8')).filter(ImageFilter.MaxFilter(3)),float);acc[vaz]=bl[vaz]
A=np.asarray(A.filter(ImageFilter.GaussianBlur(1.5)),float)[...,None]/255;B=B*(1-A)+np.where(acc>0,acc,B)*A
Image.fromarray(B.clip(0,255).astype('uint8')).resize((W+X,H),1).save('drg0g.png')
