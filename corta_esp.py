import sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
f,o,y0,y1=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
a=np.asarray(Image.open(f).convert('RGB')).astype(float);H,W=a.shape[:2];m=a.max(2)
g=nd.gaussian_filter(m,1.2);l,n=nd.label(g<20);ed=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0};fora=np.isin(l,list(ed))
corpo=nd.binary_opening(~fora,iterations=9);cb,k=nd.label(corpo);z=nd.sum(corpo,cb,range(1,k+1));corpo=cb==int(np.argmax(z))+1
y=np.linspace(0,1,H)[:,None];q=np.clip((y1-y)/(y1-y0),0,1)
al_l=np.clip(m/150,0,1);al_c=nd.gaussian_filter(corpo.astype(float),2)*.93
al=np.maximum(al_l,al_c*q)
# pés somem na névoa
pele=(a[...,0]>a[...,2]*(float(sys.argv[5]) if len(sys.argv)>5 else .78))&(y>y0)&(m>70);pe=nd.gaussian_filter(nd.binary_dilation(pele,iterations=5).astype(float),3)
al*=1-pe*.95;al*=np.clip((1-y)/.06,0,1)
c=a/np.maximum(np.where(al_l>al_c,al_l,1),.05)[...,None]
im=Image.fromarray(np.dstack([np.clip(c,0,255),al*255]).astype('uint8'),'RGBA');im.save(o,quality=88)
b=Image.new('RGB',(W*2,H),(214,150,90));b.paste(Image.open(f),(0,0));b.paste(im,(W,0),im);b.save('ol1.png')
