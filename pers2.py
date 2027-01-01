from brasao import *
A='/home/user/duelo/arte/';S=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def suave(m,r=1.0):return np.clip(cv2.GaussianBlur(m.astype('float32'),(0,0),r)*1.5-.25,0,1)
def figura(n,cor,cx=None,pos=None,esc=2,tex=None):
    i=cv2.imread(A+n+'.webp',-1);i=cv2.resize(i,None,fx=esc,fy=esc,interpolation=cv2.INTER_CUBIC);h,w=i.shape[:2];H=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2HSV).astype(int);hu,s,v=H[...,0],H[...,1],H[...,2];Y,X=np.mgrid[:h,:w];y=Y/h;x=X/w;a=i[...,3]>20
    P={'capa':a&(hu>=138)&(hu<=176)&(s>60)}
    fm=lambda m,k=5:cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,np.ones((k,k)))>0
    P['capa']=fm(P['capa'],7)
    P['chapeu']=fm(a&(hu>98)&(hu<130)&(s>np.where(y<.115,60,125))&(y<.165)&~P['capa'],5)
    if n=='maga_c':P['cabelo']=fm(a&(y<.37)&(x<.62)&~P['capa']&(v<150)&((hu<30)|(hu>165)|(v<45))&~((y>.035)&(y<.1)&(s<60)&(v>85)),5)
    else:P['cabelo']=fm(a&(y<.215)&(y>.12)&(s<75)&(v>45)&~P['chapeu']&~P['capa'],5)
    P['botas']=fm(a&(y>(.885 if n=='mago_c' else .76))&((hu<24)|(hu>170))&(s>40)&~P['capa'],5)
    o=i[...,:3].astype(float);L=(o@np.array([.114,.587,.299]))/255
    for k,c in cor.items():
        m=P[k]
        if m.sum()<50:continue
        g=L if k!='capa' else o.max(2)/255;md,hi=np.percentile(g[m],[55,98]);gg=np.clip(g/max(md,.05),0,3);f=suave(m,.9)[...,None]
        c=hx(c);base=c*np.minimum(gg,1.25)[...,None];hl=np.clip((g-md)/(max(hi-md,.02)),0,1)[...,None]**2;n2=base+(255-base)*hl*(.22 if k!='cabelo' else .3);o=o*(1-f)+np.clip(n2,0,255)*f
    if tex is not None:o=tex(o,i,P['capa'])
    if cx is not None:  # bordado de verdade: fios, e as dobras do pano passam por cima
        from bordado import borda_fio,no_pano
        px,py,d=pos;N=int(d*h);g=cv2.GaussianBlur((i[...,:3].max(2)/255.).astype('float32'),(0,0),h*.003);b=borda_fio(cx);x0,y0=int(px*w),int(py*h);md=np.median(g[y0-N//2:y0+N//2,x0-N//2:x0+N//2]);sh=np.clip((g/md)**1.15,.30,1.45)
        gx=cv2.Sobel(cv2.GaussianBlur(g,(0,0),h*.004),cv2.CV_32F,1,0,ksize=3);q=o.copy();
        no_pano(q,b,x0,y0,N,sh);dx=(X+gx*h*.022).astype('float32');q=cv2.remap(q.astype('float32'),dx,Y.astype('float32'),1);z=np.zeros((h,w),'float32');cv2.circle(z,(x0,y0),int(N*.56),1,-1);z=cv2.GaussianBlur(z,(0,0),N*.02)*suave(P['capa'],1);o=o*(1-z[...,None])+q*z[...,None]
    return np.dstack([np.clip(o,0,255).astype('uint8'),i[...,3]])
POS={'mago_c':(.40,.45,.19),'maga_c':(.44,.50,.17),'apr_c':(.43,.43,.20),'mg3_c':(.44,.44,.17)}
if __name__=='__main__':
    c1=brasao('trigo','#ffd663','#2f6b3a','#b9743f',n=400);c2=brasao('lobo','#e9eef2','#1f3f8f','#c9ced6',n=400);c3=brasao('aguia','#ffd663','#8c1f24','#e0b04a','#1d1d26','med1',n=400);o=[]
    for n,c,b in(('apr_c',dict(capa='#4f6a3c',botas='#5a3a22'),c1),('mago_c',dict(capa='#1e2f6b',cabelo='#6b3a1e',chapeu='#23242e',botas='#2b2b33'),c2),('maga_c',dict(capa='#7c1f26',cabelo='#d9a441'),c3),('mago_c',dict(capa='#5b2f86',cabelo='#e6e6e6',chapeu='#5b2f86',botas='#6b3a1e'),c3),('maga_c',dict(capa='#1f6b6a',cabelo='#a8331f'),c1)):
        f=figura(n,c,b,POS[n]);al=f[...,3:]/255.;f=(f[...,:3]*al+95*(1-al)).astype('uint8');o.append(cv2.resize(f,(400,int(400*f.shape[0]/f.shape[1])),interpolation=3))
    h=max(x.shape[0] for x in o);cv2.imwrite('r1.png',np.hstack([cv2.copyMakeBorder(x,h-x.shape[0],0,0,0,0,value=(95,95,95)) for x in o]))
