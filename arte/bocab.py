# recorta só o focinho aberto (drgNb) alinhado com a base fechada, e confere se as duas têm o mesmo tamanho
import sys,numpy as np
from PIL import Image
D='/home/user/duelo/arte/';A='../aberta/'
for k in sys.argv[1:]:
    a=Image.open(A+f'drg{k}.webp').convert('RGBA');b=Image.open(D+f'drg{k}.webp').convert('RGBA');print(k,a.size,b.size)
    x=np.asarray(a,float);y=np.asarray(b.resize(a.size) if a.size!=b.size else b,float);d=np.abs(x*(x[...,3:]/255)-y*(y[...,3:]/255)).max(2)
    h,w=d.shape;ys,xs=np.where(d>40);print('difere fora da boca %',round(100*float((d[:, int(.3*w):]>40).mean()),3))
    bx=[0,.36,.31,.74];a.crop((0,int(bx[1]*h),int(bx[2]*w),int(bx[3]*h))).save(D+f'drg{k}b.webp',quality=90,method=6)
    H=int(bx[3]*h)-int(bx[1]*h);print('caixa',[0,round(int(bx[1]*h)/h,4),round(int(bx[2]*w)/w,4),round(H/h,4)])
