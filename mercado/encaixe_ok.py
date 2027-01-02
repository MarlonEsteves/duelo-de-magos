"""encaixe aprovado de cada chapéu: python encaixe_ok.py grava | confere (roda antes de gerar as figuras)"""
import sys;M=sys.argv[1]
import camadas as C,numpy as np
D={}
for k in C.NOMES:
    for v in'fc':
        for s in'oanm':
            c,a,R=C.junto(s,v,k);D[f'{k}_{v}{s}']=(np.dstack([c*a[...,None],a])[::4,::4]*255).astype('uint8')
if M=='grava':np.savez_compressed('encaixe_ok.npz',**D);print('gravado',len(D))
else:
    O=np.load('encaixe_ok.npz');r=[k for k in D if np.abs(D[k].astype(int)-O[k]).max()>40];print('encaixe igual ao aprovado' if not r else 'MUDOU: '+', '.join(r));sys.exit(bool(r))
