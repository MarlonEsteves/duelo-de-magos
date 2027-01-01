from afina import afina
# leva a pintura nova (768x608) para o mesmo quadro do dragão da luz (768x656), trocando só a ponta da cauda e, no de Fogo, a boca
import sys,cv2,numpy as np,json,os
SX,SY=768/831,608/663;ES=json.load(open('escolha_n.json')) if os.path.exists('escolha_n.json') else {}
def leva(a):
    bg=np.median(np.concatenate([a[:6].reshape(-1,3),a[:,:6].reshape(-1,3)]),0);M=np.float32([[1/SX,0,-51+23],[0,1/SY,-35+44]])
    return cv2.warpAffine(a,M,(768,656),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_CONSTANT,borderValue=[float(x) for x in bg])
def masc(a):
    bg=np.median(a[:20].reshape(-1,3),0);m=(abs(a.astype(float)-bg).sum(2)>60).astype(np.uint8);m[:60]=0;m[:,:110]=0;m[:,540:]=0;m[380:]=0;return cv2.erode(m,np.ones((9,9)))>0,bg
def cor(R,g):   # iguala a cor da cauda nova à aprovada, comparando cada canal por faixa de claro
    mr,br=masc(R);mg,bg=masc(g);o=R.astype(float)+0;q=np.linspace(1,99,25);dist=np.clip(abs(R.astype(float)-br).sum(2)/60,0,1)[...,None];n=np.stack([np.interp(R[...,c],np.percentile(R[mr][:,c],q),np.percentile(g[mg][:,c],q)) for c in range(3)],2);dk=np.clip(R.astype(float).max(2)/26,.0,1)[...,None];return np.clip((n*(.25+.75*dk))*dist+(R.astype(float)-br+bg)*(1-dist),0,255).astype('uint8')
def sobe(m,f):return cv2.GaussianBlur(m.astype(np.float32),(0,0),f)[...,None]/255
for i in map(int,sys.argv[1:]):
    a=cv2.imread(f'cr_drg{i}_1.png');e=ES.get(str(i),{})
    if e.get('boca'):
        b=cv2.imread(e['boca']);m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(e['polBoca'],np.int32)],255);t=sobe(m,2.2);a=(a*(1-t)+b*t).round().astype('uint8')
    a=afina(a)
    cv2.imwrite(f'jn_{i}.png',leva(a));j=leva(a);w=leva(cv2.imread(f'wn_{i}.png')).astype(float);bg=np.median(w[:20].reshape(-1,3),0)
    m=np.zeros(w.shape[:2],bool);m[400:560,210:540]=1;m&=(abs(w-bg).sum(2)>70)&(abs(j.astype(float)-np.median(j[:20].reshape(-1,3),0)).sum(2)>70);q=np.linspace(1,99,30)
    n=np.stack([np.interp(w[...,c],np.percentile(w[m][:,c],q),np.percentile(j[m][:,c],q)) for c in range(3)],2);k=np.clip(abs(w-bg).sum(2)/60,0,1)[...,None];cv2.imwrite(f'wj_{i}.png',(n*k+w*(1-k)).clip(0,255).round().astype('uint8'))
