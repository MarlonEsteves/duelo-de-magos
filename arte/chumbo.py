# só a cor: roxo vira cinza chumbo fosco, o desenho não muda. uso: chumbo.py entra sai
import sys,numpy as np,cv2
I=cv2.imread(sys.argv[1]).astype(np.float32)/255
hsv=cv2.cvtColor(I,cv2.COLOR_BGR2HSV);H,S,V=cv2.split(hsv);lab=cv2.cvtColor(I,cv2.COLOR_BGR2LAB);L,a,b=cv2.split(lab)
h,w=L.shape;bg=np.median(I[:10].reshape(-1,3),0);d=np.abs(I-bg).max(2)
m=(d>.10).astype(np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats(m);m=(lb==1+np.argmax(st[1:,4])).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3)))
n,lb,st,_=cv2.connectedComponentsWithStats(1-m)
for i in range(1,n):
    if st[i,4]<900 and not(st[i,0]>355 and st[i,1]>500):m[lb==i]=1
mf=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)
box=lambda x0,y0,x1,y1:(lambda z:(z.__setitem__((slice(y0,y1),slice(x0,x1)),1),z)[1])(np.zeros((h,w),np.float32))
# boca (rosa) e olho ficam como estão
rosa=((H>300)|(H<25))&(S>.22)&(box(55,385,150,495)>0);olho=(cv2.ellipse(np.zeros((h,w),np.uint8),(111,376),(11,7),0,0,360,1,-1)>0)&(V>.40)
g=cv2.GaussianBlur(cv2.dilate((rosa|olho).astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),1)
# claridade: tons médios sobem para o chumbo aparecer, sombra continua preta
x=L/100;roxo=np.clip((S-.18)/.2,0,1)*np.clip(1-np.abs(H-272)/45,0,1)
y=np.where(x<.5,np.power(np.clip(x/.5,0,1),.80)*.5,x)*1.10
esc=roxo*(1-0);y=y+cv2.GaussianBlur(esc.astype(np.float32),(0,0),1)*(np.clip((y-.16)/.22,0,1)*.115)
claro=cv2.GaussianBlur((np.clip((x-.45)/.3,0,1)*(1-roxo)).astype(np.float32),(0,0),1.1);y=y*(1-claro)+(.27+(x-.45)*.40)*claro   # barriga branca vira cinza
asa=np.clip(cv2.GaussianBlur(((S>.55)&(V>.30)&(L>19)).astype(np.float32),(0,0),6)*1.6-.2,0,1)
ch=np.zeros((h,w),np.uint8);[cv2.fillPoly(ch,[np.array(p,np.int32)],1) for p in([(36,312),(48,312),(66,350),(66,382),(48,378)],[(84,262),(98,262),(104,300),(96,356),(68,356)],[(122,362),(110,340),(160,258),(174,262),(160,330),(146,364)],[(140,384),(150,358),(190,352),(212,318),(208,350),(180,392)])]
ch=cv2.GaussianBlur(ch.astype(np.float32),(0,0),1.5);y=y+ch*np.clip((y-.07)/.16,0,1)*.20   # luz nas voltas dos chifres
ca=a*(.055+.17*asa);cb=b*(.055+.14*asa)
o=cv2.cvtColor(np.dstack([np.clip(y*100,0,100),ca,cb]).astype(np.float32),cv2.COLOR_LAB2BGR)
k=(mf*(1-g))[...,None];cv2.imwrite(sys.argv[2],(np.clip(o*k+I*(1-k),0,1)*255).round().astype(np.uint8))
