arte/ve/bin/python - <<'P'
import cv2,numpy as np
c=lambda i,x,y,l=250:cv2.resize(cv2.imread('t46/f121eu/%03d.png'%i)[y:y+l,x:x+l],(760,760),interpolation=3)
cv2.imwrite('r1.png',np.vstack([np.hstack([c(10,450,120),c(27,370,120)]),np.hstack([c(33,330,110),c(40,360,110)])]))
P
