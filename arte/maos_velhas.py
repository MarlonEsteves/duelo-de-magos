import cv2,numpy as np,os
B=cv2.imread('elaor_costas.png');F=cv2.resize(cv2.imread('elaor_301.png'),(1152,1664),interpolation=cv2.INTER_LANCZOS4)
ce='mv_ce2' if os.path.exists('mv_ce2.png') else 'mv_ce'
C={ce:('B',60,740,[(215,62),(300,110),(302,250),(262,325),(235,400),(160,405),(85,380),(85,280),(130,190)]),
'mv_cd':('B',760,620,[(205,55),(345,80),(350,250),(290,275),(212,250),(232,200),(232,130)]),
'mv_fd':('F',190,500,[(590-512,90),(610-512,75),(700-512,72),(765-512,100),(768-512,260),(715-512,290),(575-512,275),(565-512,130)]),
'mv_fe':('F',680,740,[(1160-1024,125),(1230-1024,112),(1295-1024,170),(1300-1024,320),(1215-1024,380),(1120-1024,375),(1090-1024,290),(1120-1024,170)])}
I={'B':B,'F':F};L=280
for n,(w,x,y,p) in C.items():
    im=I[w];r=im[y:y+L,x:x+L].copy();h=cv2.imread(n+'.png');m=np.zeros((512,512),'uint8');cv2.fillPoly(m,[np.array(p)],255)
    f=h.astype(np.float32)/255;lab=cv2.cvtColor(f,cv2.COLOR_BGR2LAB);ro=cv2.cvtColor(cv2.resize(r,(512,512),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255,cv2.COLOR_BGR2LAB)
    bg=np.median(lab[:,:].reshape(-1,3)[np.abs(lab[...,1:]).sum(2).ravel()<6],0)
    # pele: dentro do contorno, nao fundo, nao metal escuro, nao tecido verde
    def sk(l):return (m>0)&(l[...,1]>3.5)&(l[...,0]>18)
    s=sk(lab);o=sk(ro);s2=cv2.morphologyEx(s.astype('uint8'),cv2.MORPH_CLOSE,np.ones((13,13)))>0
    veia=(s2&(lab[...,2]<2)&(lab[...,0]>28)&(m>0))
    alvo=s2&(m>0)&((lab[...,1]>1)|veia)&~((np.abs(lab-bg).sum(2)<9))
    metal=(np.abs(lab[...,1])+np.abs(lab[...,2])<5)&(lab[...,0]<62)&~veia;alvo&=~metal
    mo=np.median(ro[o],0);ms=np.median(lab[s],0);g=cv2.GaussianBlur(alvo.astype(np.float32),(0,0),1.2)[...,None]
    q=lab.copy();q[...,0]=np.clip(mo[0]+(lab[...,0]-ms[0])*.9-1,0,96)
    for c,k in((1,.3),(2,.22)):q[...,c]=mo[c]*.85+(lab[...,c]-ms[c])*k
    # veia vira sombra macia da propria pele
    bv=cv2.GaussianBlur(np.clip((ms[2]-4-lab[...,2])/14,0,1),(0,0),1);q[...,0]-=bv*5
    lab=lab*(1-g)+q*g;h=np.clip(cv2.cvtColor(lab.astype(np.float32),cv2.COLOR_LAB2BGR)*255,0,255)
    h=cv2.resize(h,(L,L),interpolation=cv2.INTER_AREA);a=cv2.GaussianBlur(cv2.resize(m,(L,L),interpolation=cv2.INTER_AREA),(0,0),3)[...,None]/255.
    # fundo do pedaço igual ao da figura
    d=np.abs(h-np.median(h[-40:,:60].reshape(-1,3),0)).sum(2)
    im[y:y+L,x:x+L]=np.clip(r*(1-a)+h*a,0,255)
cv2.imwrite('elaor_costas2.png',B);cv2.imwrite('elaor_frente2.png',F)
cv2.imwrite('../rasc.png',np.hstack([cv2.resize(I[w][y:y+L,x:x+L],(480,480),interpolation=cv2.INTER_CUBIC) for w,x,y,_ in C.values()]));print(ce)
for n in('um_c1','ua_c1'):cv2.imwrite(n+'d.png',cv2.resize(cv2.imread(n+'.png')[:,::-1],None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4))
