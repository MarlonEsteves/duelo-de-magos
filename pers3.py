# a mesma troca de cores, na figura de frente
from pers2 import *
def frente(cor,esc=2):
    i=cv2.resize(cv2.imread(A+'mago_f.webp',-1),None,fx=esc,fy=esc,interpolation=2);h,w=i.shape[:2];H=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2HSV).astype(int);hu,s,v=H[...,0],H[...,1],H[...,2];Y,X=np.mgrid[:h,:w];y,x=Y/h,X/w;a=i[...,3]>20
    az=a&(hu>100)&(hu<135);fm=lambda m,k=7:cv2.morphologyEx(cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_OPEN,np.ones((3,3))),cv2.MORPH_CLOSE,np.ones((k,k)))>0
    P={'chapeu':fm(az&(y<.165)&(s>105))};P['cabelo']=fm(a&(y>.11)&(y<.30)&(s<70)&(v>70)&(x>.28)&(x<.68))&~P['chapeu']
    P['capa']=fm(az&(y>.15)&(s<128),9)&~P['chapeu']&~P['cabelo'];P['botas']=fm(a&(y>.80)&((hu<24)|(hu>170))&(s>60)&(v<130))
    o=i[...,:3].astype(float);L=(o@np.array([.114,.587,.299]))/255
    for k,c in cor.items():
        m=P[k];md,hi=np.percentile(L[m],[55,98]);f=suave(m,.9)[...,None];c=hx(c);n=c*np.clip(L/md,0,1.25)[...,None];hl=np.clip((L-md)/(hi-md),0,1)[...,None]**2;n=n+(255-n)*hl*.22;o=o*(1-f)+np.clip(n,0,255)*f
    return np.dstack([np.clip(o,0,255).astype('uint8'),i[...,3]]),P
if __name__=='__main__':
    q,P=frente(dict(capa='#1e2f6b',cabelo='#6b3a1e',chapeu='#2a2b36',botas='#6b3a1e'))
    cv2.imwrite(D+'eu_f.webp',q,[64,92]);i=cv2.resize(cv2.imread(A+'mago_f.webp',-1),(q.shape[1],q.shape[0]));b=(i[...,:3]*.3).astype('uint8')
    for k,c in dict(capa=(200,60,200),chapeu=(255,120,0),cabelo=(255,255,255),botas=(0,160,255)).items():b[P[k]]=c
    f=lambda z:(z[...,:3]*(z[...,3:]/255.)+95*(1-z[...,3:]/255.)).astype('uint8');o=[f(i),b,f(q)]+[f(cv2.resize(cv2.imread(A+n,-1),(int(q.shape[0]*cv2.imread(A+n,-1).shape[1]/cv2.imread(A+n,-1).shape[0]),q.shape[0]))) for n in('r1.webp','r5.webp','r24.webp')];o=np.hstack(o);cv2.imwrite('r1.png',cv2.resize(o,None,fx=800/o.shape[0],fy=800/o.shape[0],interpolation=3))
