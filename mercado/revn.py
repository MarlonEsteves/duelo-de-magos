import sys;AR=list(sys.argv)
import camadas as C,cv2,numpy as np
# cada linha: mago frente, maga frente, mago costas, maga costas; recorte ampliado do encaixe; fundo claro denuncia sobra
B=np.array([.78,.80,.82])
for k in AR[2].split(','):
    L=[]
    for v in'fc':
        for n,g in(('mago',1),('maga',1)):
            m=C.monta(n+'_'+v,None if k=='-' else k,0,g);a=m['a'][...,None];o=m['c']*a+B*(1-a);N=m['N'];s=N[0,0];cx=int(N[0,2]+320*s);cy=int(N[1,2]+300*s);h=150
            o=cv2.copyMakeBorder((np.clip(o,0,1)*255).astype('uint8'),h,h,h,h,cv2.BORDER_CONSTANT,value=(199,204,209));L.append(cv2.resize(o[cy-20:cy+2*h-60,cx:cx+2*h],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC))
    cv2.imwrite(f'../t46/rn_{k}.png',np.hstack(L)[...,::-1])
