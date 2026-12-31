# tema do reino: composto aqui, tocado com instrumentos gravados (FluidR3, licença MIT). compasso 3/4, ré dórico/fá, sem emenda no laço
import struct,subprocess,random
random.seed(7);TPQ=480;BPM=84
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nt(s):
    a=N[s[0]];i=1
    if s[1]=='b':a-=1;i=2
    elif s[1]=='#':a+=1;i=2
    return a+12*(int(s[i:])+1)
ev=[] # tick,ch,nota,vel,dur
def n(ch,t,no,d,v):ev.append((int(t*TPQ)+random.randint(0,9),ch,nt(no) if isinstance(no,str) else no,max(1,min(127,v+random.randint(-4,4))),int(d*TPQ*.97)))
# acordes por compasso: (baixo, notas)
A=[('D3',['D4','F4','A4']),('Bb2',['D4','F4','Bb4']),('F3',['C4','F4','A4']),('C3',['C4','E4','G4']),('G2',['D4','G4','Bb4']),('D3',['D4','F4','A4']),('Bb2',['D4','F4','Bb4']),('A2',['C#4','E4','A4'])]
A2=A[:6]+[('A2',['C#4','E4','A4']),('D3',['D4','F4','A4'])]
B=[('F3',['C4','F4','A4']),('C3',['C4','E4','G4']),('G2',['Bb3','D4','G4']),('D3',['D4','F4','A4']),('Bb2',['D4','F4','Bb4']),('F3',['C4','F4','A4']),('G2',['D4','G4','Bb4']),('A2',['C#4','E4','A4'])]
prog=A+A2+B+A2
# melodia por compasso: (nota,duração)
MA=[[('A4',1),('D5',1.5),('E5',.5)],[('F5',2),('D5',1)],[('C5',1.5),('D5',.5),('C5',1)],[('G4',2),('E4',1)],[('Bb4',1),('A4',.5),('G4',.5),('Bb4',1)],[('A4',2),('F4',1)],[('G4',1),('F4',1),('D4',1)],[('E4',3)]]
MA2=MA[:6]+[[('G4',1),('E4',1),('C#4',1)],[('D4',3)]]
MB=[[('A5',1.5),('G5',.5),('F5',1)],[('E5',2),('C5',1)],[('D5',1.5),('E5',.5),('F5',1)],[('A5',2),('F5',1)],[('G5',1),('F5',1),('D5',1)],[('C5',1.5),('D5',.5),('F5',1)],[('E5',1),('D5',1),('Bb4',1)],[('C#5',1),('E5',2)]]
mel=MA+MA2+MB+MA2
T=len(prog)*3
for i,(b,c) in enumerate(prog):
    t=i*3;parte=i//8;sobe=parte in(1,2)
    q=[nt(b)]+[nt(x) for x in c];arp=[q[0],q[1],q[2],q[3],q[2],q[1]] if i%2==0 else [q[0],q[2],q[3],q[1]+12,q[3],q[2]]
    for k,x in enumerate(arp):n(0,t+k*.5,x,1.2,58 if k==0 else 46)       # harpa
    for x in c:n(1,t,x,3.05,38+(10 if parte==2 else 0))                     # cordas
    n(2,t,nt(b)-(12 if nt(b)>47 else 0),3,46+(10 if sobe else 0))           # violoncelo
    if parte==2:
        n(4,t,nt(b)+12,3,44)                                                # trompa
        for k in(0,2):n(9 if 0 else 5,t+k,nt(b)-12,1,46 if k==0 else 34)    # tímpano
    u=t
    for no,d in mel[i]:
        if parte!=0 or i>=0:n(3 if parte in(0,1,3) else 6,u,no,d,62 if parte!=1 else 66)
        if parte==1 or parte==3 and i%8>3:n(7,u,nt(no)-(5 if 0 else 12),d,34)
        u+=d
def vl(x):
    o=[x&127];x>>=7
    while x:o.insert(0,(x&127)|128);x>>=7
    return bytes(o)
# toca duas vezes: a segunda volta é o laço, já com a cauda da primeira por baixo
L=[]
for r in range(3):
    for t,ch,no,v,d in ev:t+=r*T*TPQ;L.append((t,1,bytes([0x90|ch,no,v])));L.append((t+d,0,bytes([0x80|ch,no,0])))
L.sort(key=lambda x:(x[0],x[1]))
prg={0:46,1:48,2:42,3:73,4:60,5:47,6:68,7:71};vol={0:92,1:62,2:74,3:84,4:58,5:70,6:80,7:56};pan={0:44,1:76,2:84,3:60,4:40,5:64,6:68,7:52}
tr=b'\x00\xff\x51\x03'+int(6e7/BPM).to_bytes(3,'big')
for c in prg:tr+=b'\x00'+bytes([0xC0|c,prg[c]])+b'\x00'+bytes([0xB0|c,7,vol[c]])+b'\x00'+bytes([0xB0|c,10,pan[c]])+b'\x00'+bytes([0xB0|c,91,90])
a=0
for t,_,m in L:tr+=vl(t-a)+m;a=t
tr+=b'\x00\xff\x2f\x00'
open('reino.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TPQ)+b'MTrk'+struct.pack('>I',len(tr))+tr)
S=T*60/BPM;print('laço',S,'s')
subprocess.run(['fluidsynth','-ni','-g','0.55','-r','44100','-o','synth.reverb.active=1','-o','synth.reverb.room-size=0.75','-o','synth.reverb.level=0.75','-F','reino.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','reino.mid'],check=True,capture_output=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f'{S:.5f}','-t',f'{S+.4:.5f}','-i','reino.wav','-af','loudnorm=I=-20:TP=-3','-ar','44100','-ac','2','-b:a','80k','/home/user/duelo/som/reino.mp3'],check=True)
