import cv2,numpy as np
from brasao import *
D2='arte/br/'
S=['trigo','cajado','arvore','lobo','aguia','urso','cervo','montanha','moinho','espada','livro','dragao']
I=[cv2.resize(cv2.imread(D2+'s_'+k+'.png'),(230,230)) for k in['med0','med1']+S]+[cv2.resize(cv2.imread(D2+'br_'+k+'.png'),(230,230)) for k in('vila','cagu','cter','car')]
cv2.imwrite('r1.png',np.vstack([np.hstack(I[i:i+6]) for i in(0,6,12)]))
