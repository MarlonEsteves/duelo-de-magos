# 2) camadas na medida do jogo: corpo (760 de altura na caixa de antes), cabeça padrão e chapéus
import cv2,numpy as np,os,json,sys
from PIL import Image
sys.argv,ARG=['x','nada'],sys.argv;exec(open('recorte_cab.py').read().split("if sys.argv[1]")[0])
FI=['apr','mg1','mago','mg3','ma1','maga','ma3'];H0=760;K=928/760
def limpa(f):
    c=np.asarray(Image.open(f+'.png').convert('RGB'),np.float32)/255;A=np.load(f'eu/a_{f}.npy').astype('float32')/255;A=np.clip((A-.06)/.86,0,1)
    bg=np.median(np.concatenate([c[:8].reshape(-1,3),c[:,:8].reshape(-1,3)]),0);a=np.clip(A,.05,1)[...,None];return np.where(A[...,None]<.98,np.clip((c-bg*(1-a))/a,0,1),c),A
def bb(A):ys,xs=np.where(A>.5);return[max(xs.min()-14,0),max(ys.min()-6,0),min(xs.max()+14,A.shape[1]),min(ys.max()+2,A.shape[0])]
bl=lambda a,r:cv2.GaussianBlur(a.astype('float32'),(0,0),r)
FONTE=lambda n:'k2_mago_f' if n=='mago_f' else 'n_'+n
def corpo(n):
    """devolve cor, alfa, manto, sombra e rótulo na caixa do jogo, mais o ponto da cabeça e a escala"""
    f=FONTE(n);c,A=limpa(f);h,w=A.shape
    if n=='ma3_c':  # tira os fios de cabelo que sobraram na capa
        p=np.asarray(Image.open('fio_ma3_c.png').convert('RGB').resize((384,384),3),np.float32)/255;cx,y=topo(Image.open('g_ma3_c.png').convert('RGB'));m=np.zeros((384,384),'float32');m[85:170,70:190]=1;m[25:90,80:115]=1;m=bl(m,7)[...,None];r=(slice(y+200,y+584),slice(cx-192,cx+192));c[r]=c[r]*(1-m)+p*m
    if n=='mago_f':
        z=.850;b=bb(A);e=z;x0=b[0];y1=b[3];bw=int(round((b[2]-b[0])*e/2)*2);M=np.float32([[e,0,-x0*e],[0,e,H0-y1*e]])
    else:
        im=Image.open(n+'k.png');b=bb(np.load(f'eu/a_{n}k.npy')/255.);sx,sy=w/im.width,h/im.height;x0,y0,x1,y1=b[0]*sx,b[1]*sy,b[2]*sx,b[3]*sy;bw=int(round((b[2]-b[0])*H0/(b[3]-b[1])/2)*2);M=np.float32([[bw/(x1-x0),0,-x0*bw/(x1-x0)],[0,H0/(y1-y0),-y0*H0/(y1-y0)]]);e=H0/(y1-y0);corpo.z[n]=e
    # manto
    r,g,z=c[...,0],c[...,1],c[...,2];mx=c.max(2);mg=np.minimum(r,z)-g;k=np.clip((mg/np.maximum(mx,.05)-.22)/.2,0,1)*A;k=np.maximum(k,np.clip((.46-g/np.maximum(r,.01))/.14,0,1)*np.clip((r-.04)/.05,0,1)*np.clip((z-g*.95+.02)/.03,0,1)*A);bo=(A>.3)&(cv2.erode((A>.5).astype('uint8'),np.ones((13,13)))==0)&(cv2.dilate((k>.6).astype('uint8'),np.ones((11,11)))>0)&((np.minimum(r,z)-g>.03)|((r-g>.13)&(z>g*.9)));k=np.maximum(k,bo*A);k=bl(k,.8);v=np.maximum(r,z)*.75+g*.5;m=k>.5;p1,p2=np.percentile(v[m],[2,98]);v=np.where(k>.05,np.clip((v-p1)/(p2-p1),0,1)*.86+.06,c@[.3,.59,.11])
    s=np.clip(np.minimum(r,z)-g,0,1)*(1-k);c=c-np.stack([s*.8,s*0,s*.8],-1)
    # manequim: acha pela cor cinza ligada à cabeça
    cx,ty=topo(Image.open(('k2_mago_f' if n=='mago_f' else 'g_'+n)+'.png').convert('RGB'));sat=c.max(2)-c.min(2);lim=.16 if f[0]=='n' else .2
    G=((sat<lim)&(k<.3)&(A>.4)&(c.max(2)<(.8 if f[0]=='n' else .5))).astype('uint8');yy,xx=np.mgrid[:h,:w];G[(np.abs(xx-cx)>95)|(yy>ty+215)]=0
    N,lb,st,_=cv2.connectedComponentsWithStats(G);q=lb[ty+45:ty+85,cx-25:cx+25];i=np.bincount(q[q>0]).argmax();G=(lb==i)&((np.abs(xx-cx)<62)|(yy<ty+150));ys=np.where(G.any(1))[0];t0=ys[0]
    wd=np.array([G[y].sum() for y in range(t0,t0+190)]);jm=int(wd[20:120].argmax())+20;jn=jm+20+int(np.convolve(wd,np.ones(5)/5,'same')[jm+20:min(jm+110,185)].argmin());xs=np.where(G[t0+30:t0+jm+20])[1];mxx=float((xs.min()+xs.max())/2)
    if n=='maga_f':  # colo: só a pele, sem o bordado, o fecho nem as tiras do vestido
        z=np.zeros((h,w),'uint8');cv2.fillPoly(z,[np.int32([(416,219),(425,214),(443,214),(453,221),(434,239)])],1);G=G&((yy<204)&((xx>395)&(xx<462)|(yy<176))|(z>0))
    return dict(n=n,p12=(p1,p2),c=c,A=A,k=k,v=v,G=G,t0=int(t0),pesc=int(t0+jn),cx=mxx,M=M,bw=bw,e=e)
corpo.z={}
if __name__=='__main__':
    L=[b+'_'+v for v in 'cf' for b in FI];W=Image.new('RGB',(7*300,2*380),(70,120,90))
    for i,n in enumerate(L):
        d=corpo(n);print(n,'caixa',d['bw'],'escala %.3f'%d['e'],'cabeça',d['t0'],'pescoço',d['pesc'],'x %.0f'%d['cx'],'alt',d['pesc']-d['t0'],flush=True)
        o=d['c'].copy();o[d['G']]=[1,1,0];yy=np.arange(o.shape[0])[:,None];o[d['G']&(yy<d['pesc'])]=[0,1,1];o=o*d['A'][...,None]+np.float32([.27,.47,.35])*(1-d['A'][...,None])
        q=cv2.warpAffine(o,d['M'],(d['bw'],H0),flags=cv2.INTER_AREA);W.paste(Image.fromarray((np.clip(q,0,1)*255).astype('uint8')).resize((int(d['bw']*.48),365)),(i%7*300,i//7*380))
    W.save('../t46/corpos.png')
