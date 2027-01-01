import cv2,glob,sys,numpy as np
R=[]
for c in sys.argv[2:]:
    L=sorted(glob.glob(f't46/f{c}eu/*.png'));R.append(np.hstack([cv2.resize(cv2.imread(L[min(i,len(L)-1)]),(480,369)) for i in(6,12,18,26)]))
cv2.imwrite(sys.argv[1],np.vstack(R))
