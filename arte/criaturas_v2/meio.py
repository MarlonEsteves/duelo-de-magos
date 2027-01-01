import cv2,sys,numpy as np
# junta a pintura detalhada (volume, escamas) com o desenho (traço e cor)
def alinha(a,b):
    f=cv2.DISOpticalFlow_create(2);g=lambda x:cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(x,6))
    F=f.calc(g(a),g(b),None);F=cv2.GaussianBlur(np.where(np.hypot(F[...,:1],F[...,1:])<7,F,0),(0,0),12);h,w=a.shape[:2];X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));return cv2.remap(b,X+F[...,0],Y+F[...,1],cv2.INTER_CUBIC,borderMode=1)
def meio(a,b,k=.5,sat=.85,det=.8):
    b=alinha(a,b);la,lb=[cv2.cvtColor(x.astype(np.float32)/255,cv2.COLOR_BGR2LAB) for x in(a,b)]
    A,B=la[...,0],lb[...,0];s=lambda x,r:cv2.bilateralFilter(x,0,25,r)
    Ab=s(A,4);Ad=A-Ab;Ac=np.clip((Ab-8)*1.25+12,0,96)  # clareia as sombras
    L=Ac*(1-k)+B*k+Ad*det;o=lb.copy();o[...,0]=np.clip(L,0,98);o[...,1:]=(lb[...,1:]*.8+la[...,1:]*.2)*sat
    return (cv2.cvtColor(o,cv2.COLOR_LAB2BGR).clip(0,1)*255).astype('uint8')
if __name__=='__main__':
    R=[]
    for k,f in(('m01','fin2/m01p.png'),('m00','fin2/m00.png')):
        o=meio(cv2.imread(f),cv2.imread(f'e1_{k}_1.png'));cv2.imwrite(f'gq_{k}.png',o);R.append(o)
    cv2.imwrite('../rasc.png',np.hstack(R))
