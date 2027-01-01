# simulação da névoa que sai do corpo do Eremir; saída: nv/<quadro>.npz com densidade 540x540 (mundo 768)
import numpy as np,cv2,os,sys
from PIL import Image
cv2.setNumThreads(3);N=540;q=N/768;FPS=30;T0=10.7;T1=16.2
def sil(n,h,cx,py):
    a=np.asarray(Image.open(n).convert('RGBA'))[...,3].astype(np.float32)/255;k=h*q/a.shape[0];a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);o=np.zeros((N,N),np.float32);y=int(py*q)-a.shape[0];x=int(cx*q-a.shape[1]/2);o[y:y+a.shape[0],x:x+a.shape[1]]=a;return o
pe=sil('eremir_luta_r.png',285,384,590);jo=sil('eremir_joelho_r.png',186,388,603)
pe[:, :int(325*q)]*=.15 # cajado quase nao solta nevoa
f=np.fft.fftfreq(N)[:,None]*2*np.pi;g=np.fft.fftfreq(N)[None]*2*np.pi;K=f*f+g*g;K[0,0]=1
Y,X=np.mgrid[0:N,0:N].astype(np.float32);u=np.zeros((N,N),np.float32);v=u.copy();d=u.copy();rng=np.random.default_rng(7)
def ruido(s):
    r=np.zeros((N,N),np.float32)
    for k,a in((9,.5),(20,.3),(45,.2)):r+=a*cv2.resize(rng.random((k,k)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)
    return np.clip((r-.5)*3.2+.5,0,1)
R=[ruido(i) for i in range(6)];adv=lambda a,px,py:cv2.remap(a,px,py,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
def cub(a,px,py):return np.clip(cv2.remap(a,px,py,cv2.INTER_CUBIC,borderValue=0),0,None)
e=lambda t,a,b:(lambda z:z*z*(3-2*z))(min(max((t-a)/(b-a),0),1))
os.makedirs('nv',exist_ok=True);SUB=2;dt=1/FPS/SUB
for fr in range(int(T0*FPS),int(T1*FPS)+1):
    for s in range(SUB):
        t=fr/FPS+s*dt;em=e(t,T0,11.5)*(1-e(t,12.6,13.2));b=pe*(1-e(t,12.3,12.6))+jo*e(t,12.3,12.6);B=cv2.GaussianBlur(b,(0,0),6)
        i=(t*3)%6;r=R[int(i)]*(1-i%1)+R[(int(i)+1)%6]*(i%1);src=b*np.clip(r*1.5-.35,0,1)*em
        d+=cv2.GaussianBlur(src,(0,0),3)*dt*5.5
        gx=cv2.Sobel(B,cv2.CV_32F,1,0);gy=cv2.Sobel(B,cv2.CV_32F,0,1);G=np.hypot(gx,gy)+1e-4
        u-=gx/G*B*em*dt*330*r;v-=gy/G*B*em*dt*200*r
        v-=np.minimum(d,2)*dt*(95*(1-e(t,12.8,13.8))+25);u+=(r-.5)*np.minimum(d,1)*dt*900
        # depois o mago puxa a nevoa de volta para a noite, no alto a direita
        pu=e(t,12.5,13.9);tx,ty=(735*q-X),(60*q-Y);L=np.hypot(tx,ty)+30;m=np.minimum(d*1.5,1);u+=tx/L*m*pu*dt*430;v+=ty/L*m*pu*dt*400
        # redemoinhos
        w=cv2.Sobel(v,cv2.CV_32F,1,0,scale=.125)-cv2.Sobel(u,cv2.CV_32F,0,1,scale=.125);a=cv2.GaussianBlur(np.abs(w),(0,0),1.2);nx=cv2.Sobel(a,cv2.CV_32F,1,0);ny=cv2.Sobel(a,cv2.CV_32F,0,1);M=np.hypot(nx,ny)+1e-4;u+=ny/M*w*dt*2.5;v-=nx/M*w*dt*2.5
        U=np.fft.fft2(u);V=np.fft.fft2(v);D=(g*U+f*V+1j*np.fft.fft2(B*em*2.2+np.minimum(d,1)*.28))/K;u=np.fft.ifft2(U-g*D).real.astype(np.float32);v=np.fft.ifft2(V-f*D).real.astype(np.float32)
        px=X-u*dt*1.0;py=Y-v*dt*1.0;u=adv(u,px,py)*(1-.5*dt);v=adv(v,px,py)*(1-.5*dt);d=cv2.GaussianBlur(adv(d,px,py),(0,0),.55)*(1-dt*(.12+.75*e(t,13.6,15)))
    np.savez(f'nv/{fr:04d}.npz',d=d.astype(np.float16))
print('ok',d.max())
