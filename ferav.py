import cv2,numpy as np,sys,glob
R=[]
for d in sys.argv[1:]:
    f=sorted(glob.glob(f't46/{d}/*.png'));n=len(f)
    if n<20:print(d,n);continue
    R.append(np.hstack([cv2.resize(cv2.imread(f[i]),None,fx=.45,fy=.45,interpolation=3) for i in(1,12,17,21,30)]))
cv2.imwrite('rasc.png',np.vstack(R))
