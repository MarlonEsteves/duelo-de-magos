# desenha o anel (guia) num recorte de 640 da base do dedo: anel_perto(img, cx,cy, meia-altura do dedo, angulo) em coords do recorte
import numpy as np
from PIL import Image
def poe(im,GX,GY,R,ang,esc=1.0):
    a=np.asarray(im.convert('RGB')).astype(float);h,w=a.shape[:2];yy,xx=np.mgrid[:h,:w].astype(float);t=np.radians(ang)
    u=(xx-GX)*np.cos(t)+(yy-GY)*np.sin(t);v=-(xx-GX)*np.sin(t)+(yy-GY)*np.cos(t)
    b=np.clip(v/3+.5,0,1)[...,None];C=lambda x,y:np.array(x,float)*(1-b)+np.array(y,float)*b
    def mix(k,c):
        nonlocal a;k=np.clip(k,0,1)[...,None];a=a*(1-k)+np.asarray(c,float)*k
    f=np.clip(np.abs(v)/R,0,1);cur=34*esc*f**2.2;uu=u-cur          # aro acompanha a volta do dedo
    W=(38-10*f)*esc;dentro=np.clip((R-np.abs(v))/2+.5,0,1)
    mix(np.exp(-((uu-10)/(66*esc))**4)*np.clip((R+6-np.abs(v))/8,0,1)*.5,(64,24,16))
    mix(np.clip((W+5-np.abs(uu))/2+.5,0,1)*dentro,(28,17,12))
    br=np.exp(-((uu+W*.35)/(W*.22))**2)[...,None];so=np.clip(uu/W,0,1)[...,None]
    mix(np.clip((W-np.abs(uu))/2+.5,0,1)*dentro,C((190,134,48),(66,69,82))+C((62,92,110),(120,124,135))*br-so*55-(f**3)[...,None]*55)
    for s in(-1,1):mix(np.exp(-((uu-s*W*.62)/(2.2*esc))**2)*dentro*.75,C((84,50,18),(20,21,28)))
    el=lambda x,y:np.clip((1-np.sqrt((u/(x*esc))**2+(v/(y*esc))**2))*min(x,y)*esc/2+.5,0,1)
    l=np.clip(.5-(u*.7+v*.5)/(150*esc),0,1)[...,None]
    mix(el(92,118),(26,15,11));mix(el(87,113),C((150,98,32),(48,50,62))+C((105,115,110),(110,114,126))*l**1.4)
    mix(el(77,103),C((92,56,20),(22,23,30)));mix(el(74,100),C((206,152,62),(84,88,102))+C((40,60,70),(50,52,60))*(1-l))
    mix(el(66,91),(24,14,12));mix(el(62,87),C((214,206,190),(14,12,20))+C((41,46,56),(38,33,52))*l)
    r=np.sqrt((u/(62*esc))**2+(v/(87*esc))**2)
    mix(np.exp(-((r-.82)/.1)**2)*(u+v>20)*(r<.97)*.45,C((255,250,238),(96,84,128)))
    mix(np.exp(-((u+22*esc)/(15*esc))**2-((v+44*esc)/(13*esc))**2),(255,255,255));mix(np.exp(-((u+24*esc)/(18*esc))**2-((v-22*esc)/(6*esc))**2)*.55,(150,142,180))
    for sx,sy in((-1,-1),(1,-1),(-1,1),(1,1)):                      # quatro garras
        gx,gy=sx*47*esc,sy*66*esc;k=np.hypot(u-gx,v-gy);mix(np.clip((14*esc-k)/2,0,1),(26,16,12));mix(np.clip((11*esc-k)/2,0,1),C((226,176,84),(98,102,118)));mix(np.exp(-((u-gx+3*esc)**2+(v-gy+3*esc)**2)/(20*esc**2)),C((255,240,200),(205,208,222)))
    return Image.fromarray(np.clip(a,0,255).astype('uint8'))
