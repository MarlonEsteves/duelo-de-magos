import cv2,numpy as np
a=cv2.imread('fim_arena2.png').astype(np.float32)/255;l=cv2.cvtColor(a,cv2.COLOR_BGR2LAB);H,W=768,768;X=385
l[:,X-2:X+3]=np.nan
E=np.nanmedian(l[:,X-9:X-2],1);D=np.nanmedian(l[:,X+3:X+10],1)
b=lambda v:cv2.GaussianBlur(np.repeat(v[:,None,:],3,1),(1,61),sigmaX=.1,sigmaY=7)[:,1]
d=b((D-E).astype(np.float32))
for k,(s) in enumerate((1,-1)):
    for x in(range(0,X-2) if s==1 else range(X+3,W)):
        larg=np.where(np.arange(H)<440,300,230)*(1+.16*np.sin(np.arange(H)/41.+k)+.07*np.sin(np.arange(H)/17.))
        t=np.clip(1-abs(x-X)/larg,0,1);f=(t*t*(3-2*t)*.25+t**2.2*.25)[:,None]
        l[:,x]+=s*d*f
for x in range(X-2,X+3):
    u=(x-(X-3))/6;l[:,x]=l[:,X-3]*(1-u)+l[:,X+3]*u
l[...,0]=np.clip(l[...,0],0,100);o=np.clip(cv2.cvtColor(l,cv2.COLOR_LAB2BGR)*255,0,255).astype('uint8')
cv2.imwrite('fim_arena2e.png',o)
