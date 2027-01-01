import json,cv2,numpy as np
a=cv2.imread('mv_ce.png');b=a.copy()
# quarto dedo atras, so onde e fundo cinza
pts=np.array([(190,262),(212,298),(222,330),(224,358)]);fino=[34,30,27,24]
def dedo(img,ex,c):
    for i in range(3):
        for t in np.linspace(0,1,30):
            p=pts[i]*(1-t)+pts[i+1]*t;r=(fino[i]*(1-t)+fino[i+1]*t)/2+ex;cv2.circle(img,tuple(int(v) for v in p),int(r),c,-1,cv2.LINE_AA)
dedo(b,2,(22,26,38));dedo(b,0,(112,132,160))
for y in(300,328):cv2.line(b,(206,y),(226,y-3),(80,98,125),2,cv2.LINE_AA)
bg=np.median(a[300:480,300:400].reshape(-1,3),0);m=(np.abs(a.astype(float)-bg).sum(2)<60).astype('uint8')
m=cv2.erode(m,np.ones((3,3)))[...,None];b=np.where(m==1,b,a);cv2.imwrite('gv_ce2.png',b)
L=json.load(open('l217.json'));t=L[0]['t'].replace("prominent raised blue veins","subtle raised veins the same color as the skin").replace("hanging relaxed at his side,","hanging relaxed at his side, four long fingers side by side and a thumb,")
json.dump([dict(L[0],o='mv_ce2.png',ref='gv_ce2.png',t=t,s=351)],open('l218.json','w'));cv2.imwrite('../rasc.png',b[60:420,60:340])
