import cv2,numpy as np
from meio import meio
R=[]
for k in 'n00 m11 n04 m10 n11 n10 n12'.split():
    o=meio(cv2.imread(f'fin2/{k}.png'),cv2.imread(f'e1_{k}_1.png'));cv2.imwrite(f'gq_{k}.png',o);R.append(o)
R+=[R[0]*0]*2
cv2.imwrite('../r1.png',cv2.resize(np.vstack([np.hstack(R[i:i+3]) for i in(0,3,6)]),None,fx=.72,fy=.72,interpolation=3))
