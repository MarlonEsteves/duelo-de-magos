# separa capa(1) cabelo(2) chapéu(3) botas(4) nas 14 pinturas do jogador
import cv2,numpy as np
A='/home/user/duelo/arte/';T=['apr','mg1','mago','mg3','ma1','maga','ma3']
def maior(m,k=1,mn=60):
    n,l,s,_=cv2.connectedComponentsWithStats(m.astype('uint8'));o=np.argsort(-s[1:,4])[:k]+1;return np.isin(l,[i for i in o if s[i,4]>mn])
def fe(m,k):return cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(k,k)))>0
def ab(m,k):return cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(k,k)))>0
def partes(n,f):
    i=cv2.imread(A+n+('_f' if f else '_c')+'.webp',-1);h,w=i.shape[:2];q=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2HSV).astype(int);H,S,V=q[...,0],q[...,1],q[...,2];Y,X=np.mgrid[:h,:w];y,x=Y/h,X/w;a=i[...,3]>60;L=np.zeros((h,w),'uint8');P={}
    lab=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2LAB).astype(int);b_=lab[...,2]-128;a_=lab[...,1]-128
    if not f:
        m=a&(H>=140)&(H<=178)&(S>70);P[1]=maior(fe(ab(m,2),5),3,300)
        if n=='mago':P[1]|=False
    else:
        if n=='apr':m=a&(H>=104)&(H<=140)&(S>38)&(V>25)
        elif n=='mg1':m=a&(H>=110)&(H<=140)&(S>50)
        elif n=='mago':m=a&(H>=104)&(H<=140)&(S<135)&(S>45)&(y>.15)&~((x>.47)&(x<.70)&(y>.24)&(y<.86)&(S>112))
        elif n=='mg3':m=a&(H>=104)&(H<=140)&(S<128)&(S>40)&(y>.155)&((x<.36)|(x>.60)|(y<.30))
        elif n=='ma1':m=a&(H>=114)&(H<=160)&(S>40)
        elif n=='maga':m=a&((((H>=106)&(H<=150)&(S<128)&(S>40))|(((H<8)|(H>150))&(S>110)&(V<175)&(y>.27)))&~((x>.40)&(x<.66)&(y>.20)&(y<.80)))&(y>.10)
        else:m=a&(H>=104)&(H<=150)&(S<128)&(S>40)&(y>.13)
        P[1]=maior(fe(ab(m,3),5),5,250)
    cin=a&(S<62)&(V>62)
    if n in('mg1','mago','mg3'):
        lim={('mg1',0):(0,.165,.0,1),('mago',0):(.12,.215,.3,.62),('mg3',0):(.10,.24,.25,.62),('mg1',1):(0,.255,.34,.60),('mago',1):(.12,.35,.27,.66),('mg3',1):(.13,.285,.34,.60)}[(n,f)]
        P[2]=maior(fe(ab(cin&(y>=lim[0])&(y<lim[1])&(x>lim[2])&(x<lim[3]),2),5),4,60)
    elif n!='apr':
        lim={('ma1',0):.37,('maga',0):.38,('ma3',0):.40,('ma1',1):.27,('maga',1):.20,('ma3',1):.24}[(n,f)]
        m=a&(y<lim)&(V<135)&((H<22)|(H>165)|(V<40))&(S>20 if f else S>-1)
        if n=='ma1':m&=(x>.28)&(x<.72) if not f else (x>.34)&(x<.60)
        if n=='maga':m&=(x<.72) if not f else (x>.36)&(x<.66)
        if n=='ma3':m&=(y>.065)&(x>.28)&(x<.66)&~((y>.30)&(V>110)) if not f else (y>.09)&(x>.36)&(x<.62)
        if f:m&=~((a_>10)&(V>105))
        P[2]=maior(fe(ab(m,2),4),3 if f else 2,80)
    if n in('mago','mg3'):
        m=a&(H>98)&(H<135)&(S>(70 if not f else 115))&(y<(.175 if not f else .19))
        P[3]=maior(fe(m,5),2,100)
    yb={('apr',0):.72,('mg1',0):.80,('mago',0):.885,('mg3',0):.90,('ma1',0):.79,('maga',0):.95,('ma3',0):2,('apr',1):.745,('mg1',1):.81,('mago',1):.815,('mg3',1):.84,('ma1',1):.86,('maga',1):.70,('ma3',1):.94}[(n,f)]
    m=a&(y>yb)&(V<190);
    m&=~((H>=100)&(H<=150)&(S>60)&(V>60))if n!='mg3' or f else m
    P[4]=maior(fe(ab(m,3),5),2,120)
    for k in(4,2,3,1):
        if k in P:
            z=P[k].copy()
            if k==1:z&=(L==0)|((L==4)&False)
            L[z]=k
    # a capa manda sobre bota e cabelo onde a cor é dela
    if not f:L[P[1]]=1
    return i,L
if __name__=='__main__':
    R=[]
    for f in(0,1):
        r=[]
        for n in T:
            i,L=partes(n,f);a=i[...,3:]/255.;g=(i[...,:3]*a*.45+60*(1-a));C={1:(200,70,200),2:(90,240,250),3:(255,130,0),4:(60,200,60)}
            for k,c in C.items():g[L==k]=g[L==k]*.5+np.array(c)*.5
            r.append(cv2.resize(g.astype('uint8'),(int(i.shape[1]*560/i.shape[0]),560)))
        R.append(np.hstack(r))
    W=max(z.shape[1] for z in R);cv2.imwrite('r1.png',np.vstack([cv2.copyMakeBorder(z,0,0,0,W-z.shape[1],0) for z in R]))
