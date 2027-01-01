# separa capa, cabelo, chapéu e botas das figuras e troca a cor de cada parte
import cv2,numpy as np
A='/home/user/duelo/arte/'
def partes(n):
    i=cv2.imread(A+n+'.webp',-1);h,w=i.shape[:2];H=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2HSV).astype(int);hu,s,v=H[...,0],H[...,1],H[...,2];Y,X=np.mgrid[:h,:w];y=Y/h;a=i[...,3]>40
    P={'capa':a&(hu>=143)&(hu<=172)&(s>70)}
    P['chapeu']=a&(hu>98)&(hu<128)&(s>70)&(y<.19)&(v>18)
    P['cabelo']=a&(y<.24)&(y>.1)&(s<60)&(v>70)
    P['botas']=a&(y>.74)&((hu<22)|(hu>172))&(s>45)&~P['capa']
    return i,P
if __name__=='__main__':
    o=[]
    for n in('apr_c','mago_c','maga_c','mg3_c','apr_f','mago_f','maga_f','mg3_f'):
        i,P=partes(n);b=(i[...,:3]*.25).astype('uint8')
        for k,c in dict(capa=(200,60,200),chapeu=(255,120,0),cabelo=(255,255,255),botas=(0,160,255)).items():b[P[k]]=c
        al=i[...,3:]/255.;f=(i[...,:3]*al+80*(1-al)).astype('uint8')
        q=np.hstack([f,b]);o.append(cv2.resize(q,(480,430)))
    cv2.imwrite('r2.png',np.vstack([np.hstack(o[:4]),np.hstack(o[4:])]))
