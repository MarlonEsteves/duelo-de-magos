import re,json,subprocess,os
s=open('/home/user/duelo/index.html').read();M=json.loads(re.search(r'SOMI=(\{.*?\})',s).group(1));b=open('/home/user/duelo/som/sons.mp3','rb').read();os.makedirs('sl',exist_ok=True)
# quadro do som: (nome, instante, volume, tom)
L=[('ambiente',0,.5,1),('c1',1.2,.7,.75),('v1',2.42,.8,.75),('b1',3.0,1,.7),('tremor',3.0,.8,.9),('c0',4.5,.7,1),('v0',5.32,.8,1),('b0',5.9,1,1),('c1',6.55,.7,1),('v1',7.32,.8,1),('b1',7.9,1,1),
('c1',8.8,.7,.75),('c0',9.0,.7,1),('c1',9.15,.6,1),('v1',10.0,.9,.8),('b1',10.53,1,.8),('b0',10.56,.9,1),('tremor',10.55,1,.8),('sopro',11.3,.8,.6),('tornado',11.7,.75,.6),('tornado',13.3,.55,.7),('firme',13.05,.8,.7),('engasta',15.9,.7,1.2)]
a=['ffmpeg','-v','error','-y'];f=[]
for i,(n,t,v,p) in enumerate(L):
    o,l=M[n];open(f'sl/{n}.mp3','wb').write(b[o:o+l]);a+=['-i',f'sl/{n}.mp3'];f.append(f'[{i}]aresample=44100,asetrate={int(44100*p)},aresample=44100,volume={v},adelay={int(t*1000)}:all=1[a{i}]')
a+=['-i','/home/user/duelo/som/reino.mp3'];n=len(L);f.append(f'[{n}]aresample=44100,volume=.28,atrim=0:17.9[a{n}]')
f.append(''.join(f'[a{i}]' for i in range(n+1))+f'amix={n+1}:normalize=0,volume=.55,alimiter=limit=.85:level=0,afade=t=out:st=16.9:d=1,apad,atrim=0:17.9[o]')
subprocess.run(a+['-filter_complex',';'.join(f),'-map','[o]','-ac','2','luta.wav'],check=True)
