# compara o jogo daqui com o que está no link do Claude
import json,hashlib,os
t=open('vivo_lista.json').read();d=json.JSONDecoder().raw_decode(t[t.index('{"version_note'):])[0]
V={f['path']:f.get('sha256') for f in d['files']};O='/home/user/duelo/'
L={os.path.relpath(os.path.join(r,f),O):hashlib.sha256(open(os.path.join(r,f),'rb').read()).hexdigest() for r,_,fs in os.walk(O) for f in fs}
novo=[k for k in L if k not in V];muda=[k for k in L if k in V and V[k]!=L[k]];sobra=[k for k in V if k not in L]
if __name__=='__main__':print(len(V),len(L),'\nNOVOS',sorted(novo),'\nMUDAM',len(muda),sorted(muda),'\nSOBRAM',sorted(sobra))
