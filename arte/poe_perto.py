# escurece o metal da metade de baixo e devolve o anel pintado de perto para a mao
import numpy as np
from PIL import Image,ImageFilter
def anel(perto,mao,B,GX,GY,ang,rx,ry,saida,FIM=213):
    a=np.asarray(Image.open(perto).convert('RGB').resize((640,640),Image.LANCZOS)).astype(float);yy,xx=np.mgrid[:640,:640].astype(float);t=np.radians(ang)
    u=(xx-GX)*np.cos(t)+(yy-GY)*np.sin(t);v=-(xx-GX)*np.sin(t)+(yy-GY)*np.cos(t)
    L=a@[.3,.59,.11];dist=np.sqrt((u/rx)**2+(v/ry)**2);aro=(np.abs(u-34*np.clip(np.abs(v)/222,0,1)**2.2*1.3-9)<72)&(np.abs(v)<FIM)&(np.abs(v)>ry*.85)
    ouro=np.clip((a[...,0]-a[...,2]-14-L*.06)/16,0,1)*((dist<.99)|aro)*np.clip(v/10+.5,0,1);ped=dist<.66;ouro=np.where(ped,0,ouro)
    k=np.asarray(Image.fromarray((ouro*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.3)))[...,None]/255.
    a=a*(1-k)+np.clip(L[...,None]*np.array([.78,.82,.95])+2,0,255)*k;Image.fromarray(a.astype('uint8')).save(saida)
    M=np.array(Image.open(mao).convert('RGB')).astype(float);w=B[2]-B[0];f=np.array(Image.fromarray(a.astype('uint8')).resize((w,w),Image.LANCZOS)).astype(float);r=M[B[1]:B[3],B[0]:B[2]]
    m=np.clip((1.32-dist)/.22,0,1);m=np.maximum(m,np.clip((92-np.abs(u-30*np.clip(np.abs(v)/222,0,1)**2.2))/22,0,1)*np.clip((262-np.abs(v))/14,0,1))
    m=np.asarray(Image.fromarray((m*255).astype('uint8')).resize((w,w),Image.LANCZOS))[...,None]/255.
    pele=(np.asarray(Image.fromarray((((dist>1.12)*(m.shape[0]>0))*255).astype('uint8')).resize((w,w)))>128);g=(r[pele].mean(0)/f[pele].mean(0));ring=np.asarray(Image.fromarray(((dist<1.06)|aro).astype('uint8')*255).filter(ImageFilter.GaussianBlur(4)).resize((w,w)))[...,None]/255.
    f=f*(ring+(1-ring)*g);M[B[1]:B[3],B[0]:B[2]]=r*(1-m)+np.clip(f,0,255)*m;return Image.fromarray(M.astype('uint8'))
if __name__=='__main__':
    k=640/190;anel('ap_1.png','dirf_121.png',(116,285,306,475),(204-116)*k,(381-285)*k,-7,87*1.32+8,113*1.32+8,'ap_1e.png').save('mao_mago.png')
    o=Image.new('RGB',(1280,640));o.paste(Image.open('ap_1e.png'),(0,0));o.paste(Image.open('mao_mago.png'),(640,0));o.save('../rasc.png')
