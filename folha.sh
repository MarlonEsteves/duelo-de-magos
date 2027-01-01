# folha.sh pasta i,j,k...  recorte x y w h -> r1.png
arte/ve/bin/python - "$@" <<'P'
import cv2,numpy as np,glob,sys
F=sorted(glob.glob(sys.argv[1]+'/*.png'));I=[int(v) for v in sys.argv[2].split(',')];x,y,w,h=map(int,sys.argv[3:7]);n=int(sys.argv[7]) if len(sys.argv)>7 else 3
C=[cv2.imread(F[min(i,len(F)-1)])[y:y+h,x:x+w] for i in I]
for c,i in zip(C,I):cv2.putText(c,str(i),(6,h-8),0,.7,(255,255,255),2)
cv2.imwrite('r1.png',np.vstack([np.hstack(C[k:k+n]) for k in range(0,len(C),n)]))
P
