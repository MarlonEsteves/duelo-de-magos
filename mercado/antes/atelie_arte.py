# junta tudo que o ateliê precisa em 1 imagem (arte/atelie.webp) + máscaras em texto (atelie_dados.js)
import cv2,numpy as np,base64,json
import bordado as B
from brasao import *
from atelie import _tec,_p
from partes2 import partes2,T
N=288;S='dragao lobo leao aguia urso cervo arvore serpente corvo polvo touro javali cavalo grifo fenix coruja caveira espadas'.split()
def partes_b(k,fo):  # o bordado é soma de camadas: descobre cada uma bordando com cores puras
    f=lambda cs,cf,cr:B.borda_fio((k,cs,cf,cr,None,fo),n=640).astype('float32')
    P='#000000';z=f(P,P,P);r=f(P,P,'#ffffff');c=f(P,'#ffffff',P);s=f('#ffffff',P,P);return z[...,0],(r-z)[...,0],(c-z)[...,0],(s-z)[...,0],z[...,3]
red=lambda g,n=N:np.clip(cv2.resize(g,(n,n),interpolation=cv2.INTER_AREA),0,255).astype('uint8')
def um(t):
    cv2.setNumThreads(1);k,fo=t;z,r,c,s,a=partes_b(k,fo);return red(z*2),red(r),red(a),red(c),red(s)
if __name__=='__main__':
  from multiprocessing import Pool
  import os
  if not os.path.exists('atelie_cel.npy'):
    with Pool(4) as p:np.save('atelie_cel.npy',np.array(p.map(um,[(k,fo) for fo in('med0','med1') for k in S],1)))
  R=np.load('atelie_cel.npy');W=N*12;at=np.zeros((700+6*N,W),'uint8')
  for j in(0,1):at[:N,j*3*N:(j*3+3)*N]=np.hstack(R[j*18][:3])
  for i in range(36):
    for q in(0,1):y,x=divmod(i*2+q,12);at[700+y*N:700+y*N+N,x*N:x*N+N]=R[i][3+q]
  g=_p.max(2).astype('float32');g=cv2.resize(cv2.GaussianBlur(g,(0,0),.8),(240,700),interpolation=3);g=np.clip(128*(1+(g/np.median(g)-1)*1.15),0,255)
  ar=_tec('arabesco')*255;print(ar.shape);x=6*N+6;pos={}
  for nome,im,w,h in(('pano',g,240,700),('arabesco',ar,ar.shape[1],ar.shape[0]),('galhos',_tec('galhos')*255,512,512),('chamas',_tec('chamas')*255,512,512)):
    at[:h,x:x+w]=np.clip(cv2.resize(im.astype('float32'),(w,h),interpolation=cv2.INTER_AREA),0,255);pos[nome]=[x,0,w,h];x+=w+6
  print(x,W)
  cv2.imwrite('/home/user/duelo/arte/atelie.webp',cv2.cvtColor(at,cv2.COLOR_GRAY2BGR),[64,84])
  M={}
  for f in(0,1):
      for n in T:
          i,L=partes2(n,f);ok,b=cv2.imencode('.png',(L*60).astype('uint8'),[cv2.IMWRITE_PNG_COMPRESSION,9]);from PIL import Image;import io
          q=io.BytesIO();im=Image.fromarray((L*60).astype('uint8'));im.convert('RGB').save(q,'WEBP',lossless=True,quality=100,method=6);q2=io.BytesIO();im.quantize(5).save(q2,'PNG',optimize=True);v=min((q.getvalue(),'webp'),(q2.getvalue(),'png'),key=lambda z:len(z[0]))
          M[n+('_f' if f else '_c')]=f'data:image/{v[1]};base64,'+base64.b64encode(v[0]).decode()
  j={'N':N,'S':S,'pos':pos};open('atelie_dados.js','w').write('const ATD='+json.dumps(j,separators=(',',':'))+',ATM='+json.dumps(M,separators=(',',':'))+';\n')
  import os;print(at.shape,os.path.getsize('/home/user/duelo/arte/atelie.webp')//1024,'KB',os.path.getsize('atelie_dados.js')//1024,'KB')
