import cv2,numpy as np,sys
# lupa.py pasta i,i,.. x y lado colunas
I=[int(v) for v in sys.argv[2].split(',')];x,y,l,n=map(int,sys.argv[3:7])
C=[cv2.resize(cv2.imread(sys.argv[1]+'/%03d.png'%i)[y:y+l,x:x+l],(560,560),interpolation=3) for i in I]
cv2.imwrite('r1.png',np.vstack([np.hstack(C[k:k+n]) for k in range(0,len(C),n)]))
