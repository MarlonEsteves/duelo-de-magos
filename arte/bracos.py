# separa braço e cajado das figuras e monta poses: peças em pc_<fig>_<base|manga|caj|mao>.png
import numpy as np,cv2
from PIL import Image
k=1/.6173
def P(l,ox=0):return np.array([((x-ox)*k,y*k) for x,y in l],np.float32)
D={'mago':('um_costas_r2',0,
 dict(manga=[(365,262),(405,240),(433,330),(455,350),(465,372),(469,402),(462,420),(434,470),(405,442),(379,398),(367,330)],
      caj=[(455,343),(464,362),(470,385),(470,405),(456,432),(438,468),(424,520),(412,590),(426,655),(445,655),(600,300),(600,-5),(490,-5),(478,240)]),
 dict(ombro=(392,262),pulso=(462,385))),
'elaor':('elaor_costas2_r2',592,
 dict(manga=[(972,250),(1018,243),(1042,322),(1064,362),(1070,392),(1062,426),(1020,442),(985,398),(972,330)],
      caj=[(1062,355),(1070,378),(1066,410),(1046,428),(1050,440),(1046,560),(1036,640),(1036,690),(1029,738),(1037,790),(1041,838),(1032,850),(1031,915),(1070,915),(1180,400),(1180,-5),(1050,-5),(1050,140),(1070,200)]),
 dict(ombro=(996,262),pulso=(1068,395))),
'er':('eremir_luta_r',1186,
 dict(manga=[(1384,278),(1436,296),(1432,372),(1420,398),(1360,414),(1330,427),(1310,420),(1310,345),(1345,330)],
      caj=[(1180,-5),(1312,-5),(1312,130),(1300,250),(1302,330),(1314,338),(1316,360),(1313,400),(1306,415),(1318,470),(1335,560),(1350,640),(1366,720),(1378,800),(1381,866),(1378,868),(1352,780),(1333,700),(1320,620),(1303,520),(1288,430),(1250,400),(1180,300)],
      mao=[(1606,290),(1680,318),(1732,392),(1815,412),(1815,522),(1745,518),(1698,472),(1692,441),(1640,404),(1600,372),(1588,320)]),
 dict(ombro=(1412,305),pulso=(1318,380),ombro2=(1622,312)))}
def sep(n):
    f,ox,ps,pt=D[n];a=np.asarray(Image.open(f+'.png').convert('RGBA')).astype(np.float32).copy();h,w=a.shape[:2];out={};tira=np.zeros((h,w),np.float32)
    for q in('caj','mao','manga'):
        if q not in ps:continue
        m=np.zeros((h*2,w*2),'uint8');cv2.fillPoly(m,[(P(ps[q],ox)*2).astype(int)],255,cv2.LINE_AA);m=cv2.GaussianBlur(cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA),(0,0),.8)/255.
        m=np.minimum(m,1-tira);b=a.copy();b[...,3]*=m;out[q]=b;tira=np.maximum(tira,m)
    base=a.copy()
    if n=='er':
        # onde cajado e mão passavam por cima da roupa, completa o pano escuro
        rgb=a[...,:3].astype('uint8')[...,::-1].copy();rgb[a[...,3]<250]=(18,8,26);mk=((tira>.02)*255).astype('uint8');mk=cv2.dilate(mk,np.ones((5,5)))
        pr=cv2.inpaint(cv2.resize(rgb,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),cv2.resize(mk,None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST),9,cv2.INPAINT_TELEA);pr=cv2.resize(pr,(w,h),interpolation=cv2.INTER_CUBIC)[...,::-1]
        dentro=np.zeros((h,w),'uint8');cv2.fillPoly(dentro,[P([(1356,520),(1372,462),(1396,425),(1426,392),(1440,290),(1600,290),(1680,370),(1740,600),(1780,720),(1700,760),(1400,870),(1330,800),(1325,640)],ox).astype(int)],255);dentro=cv2.GaussianBlur(dentro,(0,0),2)[...,None]/255.
        t=cv2.GaussianBlur(tira,(0,0),1)[...,None];base[...,:3]=a[...,:3]*(1-t)+pr*.8*t;base[...,3]=a[...,3]*((1-t)+t*dentro)[...,0]
    else:base[...,3]*=1-tira
    out['base']=base
    if n=='mago':
        # o cajado some atras da roupa: continua a madeira para baixo
        c=out['caj'];y1=955;L=300;lin=lambda y:float(np.average(np.arange(w),weights=c[y,:,3]+1e-6));xc=lin(y1);N=c.copy();N[y1:]=0
        M=np.float32([[-1,0,2*xc],[0,-1,2*y1]]);g=cv2.warpAffine(c,M,(w,h));N[y1:y1+L]=g[y1:y1+L]
        for y in range(y1+L-90,y1+L):   # ponta afinando
            t=(y-(y1+L-90))/90;l=np.where(N[y,:,3]>20)[0]
            if len(l):m=l.mean();N[y,:,3]*=np.clip((len(l)/2*(1-t**2)-np.abs(np.arange(w)-m))+.5,0,1)
        out['caj']=N
    for q,b in out.items():   # tira lascas soltas e fiapos
        m=(b[...,3]>60).astype('uint8');e=cv2.erode(m,np.ones((5,5)));z,lab,st,_=cv2.connectedComponentsWithStats(e)
        if z>1:
            kp=np.isin(lab,[i for i in range(1,z) if st[i,4]>(2500 if q!='caj' else 400)]).astype('uint8');kp=cv2.dilate(kp,np.ones((13,13)) if q=='caj' else np.ones((9,9)));b[...,3]*=cv2.GaussianBlur(kp.astype(np.float32),(0,0),.8)
    return out,{q:tuple(((v[0]-ox)*k,v[1]*k)) for q,v in pt.items()}
def rot(c,a,esc=1):
    r=np.radians(a);R=np.array([[np.cos(r),np.sin(r)],[-np.sin(r),np.cos(r)]])*esc;return np.hstack([R,(np.array(c)-R@np.array(c))[:,None]])
def pose(pc,pt,th,ph,sob=0,th2=0,PAD=260):
    """th: levanta o braço (graus, sentido do lado do cajado), ph: inclina o cajado em volta da mão, th2: outra mão"""
    h,w=pc['base'].shape[:2];T=np.float32([[1,0,PAD],[0,1,PAD]]);W,H=w+2*PAD,h+PAD
    def warp(a,M):M=np.vstack([M,[0,0,1]]);return cv2.warpAffine(a,(np.vstack([T,[0,0,1]])@M)[:2],(W,H),flags=cv2.INTER_LINEAR)
    A=rot(pt['ombro'],th);p=np.array([*pt['pulso'],1.]);d=A@p-p[:2];B=rot(pt['pulso'],ph);B=B.copy();B[:,2]+=d
    L=[('manga',A),('caj',B)] if 'mao' in pc else [('caj',B),('manga',A)]
    o=np.zeros((H,W,4),np.float32)
    def ov(s):
        al=s[...,3:]/255;o[...,:3]=o[...,:3]*(1-al)+s[...,:3]*al;o[...,3:]=o[...,3:]*(1-al)+s[...,3:]
    I=np.eye(3)[:2]
    if 'mao' in pc:ov(warp(pc['manga'],A));ov(warp(pc['base'],I));ov(warp(pc['caj'],B));ov(warp(pc['mao'],rot(pt['ombro2'],th2)))
    else:
        for q,M in L:ov(warp(pc[q],M))
        ov(warp(pc['base'],I))
    return o,B,T
if __name__=='__main__':
    o=Image.new('RGB',(2100,1500),(120,110,140))
    for i,(n,ps) in enumerate((('mago',((0,0,0),(28,22,0))),('elaor',((0,0,0),(28,20,0))),('er',((0,0,0),(-30,-14,26))))):
        pc,pt=sep(n)
        for j,(a,b,c) in enumerate(ps):
            q,_,_=pose(pc,pt,a,b,0,c);q=q.copy();al=q[...,3:]/255;q[...,:3]=np.where(al>0,q[...,:3]/np.maximum(al,.01),0);z=Image.fromarray(np.clip(q,0,255).astype('uint8'),'RGBA');z.thumbnail((690,745));o.paste(z,(i*700,j*750),z)
    o.save('../rasc.png')
