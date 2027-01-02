import sys;AR=list(sys.argv)
import camadas as C,cv2,numpy as np
B=np.array([.78,.80,.82]);L=[]
for g in AR[2].split(','):
    k,f=g.split(':');m=C.monta(f,k);a=m['a'][...,None];o=m['c']*a+B*(1-a);N=m['N'];s=N[0,0];cx=int(N[0,2]+320*s);cy=int(N[1,2]+310*s);o=(np.clip(o,0,1)*255).astype('uint8')[cy-75:cy+75,cx-75:cx+75];L.append(cv2.resize(o,(600,600),interpolation=cv2.INTER_CUBIC))
n=3;cv2.imwrite(AR[1],np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)])[...,::-1])
