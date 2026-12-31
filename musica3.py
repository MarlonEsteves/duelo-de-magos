# tema da capa: ré dórico, 3/4, calmo, com instrumentos de sabor medieval. Composição própria; instrumentos do MuseScore General (MIT)
import struct,subprocess,random
random.seed(5);TPQ=480;BPM=104
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nt(s):
    a=N[s[0]];i=1
    if s[1]=='b':a-=1;i=2
    elif s[1]=='#':a+=1;i=2
    return a+12*(int(s[i:])+1)
ev=[];cc=[]
def n(ch,t,no,d,v,h=8):
    no=nt(no) if isinstance(no,str) else no;ev.append((max(0,int(t*TPQ)+random.randint(0,h)),ch,no,max(1,min(127,int(v)+random.randint(-3,3))),int(d*TPQ)))
C={'Dm':'D3 A3 D4 F4','C':'C3 G3 C4 E4','Am':'A2 A3 C4 E4','G':'G2 G3 B3 D4','F':'F2 A3 C4 F4'}
def m(s):return [(x.split(':')[0],float(x.split(':')[1])) for x in s.split()]
A=['Dm','C','Dm','Am','Dm','G','Am','Dm'];B=['F','C','G','Dm','F','C','Am','Dm']
MA=[m('D5:1.5 E5:.5 F5:1'),m('E5:1 D5:.5 C5:.5 G4:1'),m('A4:1 D5:1 F5:1'),m('E5:2 C5:1'),m('D5:1.5 E5:.5 F5:1'),m('G5:1 D5:1 B4:1'),m('C5:1 E5:.5 D5:.5 C5:1'),m('D5:3')]
MB=[m('A5:1.5 G5:.5 F5:1'),m('G5:1 E5:1 C5:1'),m('B4:1 D5:1 G5:1'),m('F5:1.5 E5:.5 D5:1'),m('A5:1 F5:1 C5:1'),m('E5:1 G5:1 E5:1'),m('C5:1 E5:.5 D5:.5 C5:1'),m('D5:3')]
prog=A+A+B+B+A;mel=MA+MA+MB+MB+MA;T=len(prog)*3;fora=0
for i,(c,md) in enumerate(zip(prog,mel)):
    t=i*3;p=i//8;j=i%8;q=[nt(x) for x in C[c].split()];bx,ac=q[0],q[1:]
    # alaúde dedilhado o tempo todo
    ar=[bx,ac[1],ac[2],ac[0],ac[2],ac[1]] if i%2==0 else [bx,ac[0],ac[1],ac[2],ac[1],ac[0]]
    for k,x in enumerate(ar):n(0,t+k*.5,x,1.3,72 if k==0 else 54+(6 if k in(2,4) else 0),12)
    # cordas graves em quinta, como um bordão
    if p>0:n(1,t,bx if bx>=43 else bx+12,2.96,52 if p<4 else 46);n(1,t,ac[0] if ac[0]>bx+4 else ac[1],2.96,46)
    # harpa responde no alto
    if p in(2,3,4):
        for k,x in enumerate((ac[0]+12,ac[1]+12,ac[2]+12)):n(2,t+1+k*.5,x,1.6,42+3*k,10)
    # tambor de mão, leve
    if p in(1,2,3):
        n(9,t,41,.4,58);n(9,t+1.5,45,.3,36);n(9,t+2,45,.3,44)
        if p==3 and j%2:n(9,t+2.5,45,.3,34)
    if p==3:n(9,t+1,54,.2,26);n(9,t+2,54,.2,30)
    u=t
    for no,d in md:
        x=nt(no);fr=d*.96;v=74+(5 if u==t else 0)
        if p in(0,1,4):n(3,u,x,fr,v)
        if p==1:n(4,u,x-12,fr,v-20)
        if p in(2,3):n(4,u,x,fr,v-2)
        if p==3:n(3,u,x+12 if x<nt('E5') else x,fr,v-16)
        if d>=1.5 and x%12 not in {y%12 for y in q}:fora+=1
        u+=d
print('notas longas fora do acorde:',fora)
def vl(x):
    o=[x&127];x>>=7
    while x:o.insert(0,(x&127)|128);x>>=7
    return bytes(o)
L=[]
for r in range(3):
    b=r*T*TPQ
    for t,ch,no,v,d in ev:L.append((b+t,2,bytes([0x90|ch,no,v])));L.append((b+t+d,0,bytes([0x80|ch,no,0])))
    for t,ch,c,v in cc:L.append((b+t,1,bytes([0xB0|ch,c,min(127,v)])))
L.sort(key=lambda x:(x[0],x[1]))
prg={0:24,1:42,2:46,3:74,4:40,9:0};vol={0:98,1:62,2:74,3:84,4:70,9:66};pan={0:46,1:78,2:92,3:60,4:38,9:64}
tr=b'\x00\xff\x51\x03'+int(6e7/BPM).to_bytes(3,'big')
for c in prg:tr+=b'\x00'+bytes([0xC0|c,prg[c]])+b'\x00'+bytes([0xB0|c,7,vol[c]])+b'\x00'+bytes([0xB0|c,10,pan[c]])+b'\x00'+bytes([0xB0|c,91,70])
a=0
for t,_,x in L:tr+=vl(t-a)+x;a=t
tr+=b'\x00\xff\x2f\x00';open('capa.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TPQ)+b'MTrk'+struct.pack('>I',len(tr))+tr)
S=T*60/BPM;print('laço',round(S,4))
subprocess.run(['fluidsynth','-ni','-g','0.5','-r','44100','-o','synth.reverb.active=1','-o','synth.reverb.room-size=0.82','-o','synth.reverb.damp=0.3','-o','synth.reverb.width=1','-o','synth.reverb.level=0.8','-F','capa.wav','/usr/share/sounds/sf3/MuseScore_General_Full.sf3','capa.mid'],check=True,capture_output=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f'{S:.5f}','-t',f'{S+.4:.5f}','-i','capa.wav','-ar','44100','-ac','2','capac.wav'],check=True)
