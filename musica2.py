# tema do reino, segunda versão: ré maior, 4/4, tema em quatro partes. Instrumentos gravados: MuseScore General (MIT)
import struct,subprocess,random
random.seed(11);TPQ=480;BPM=88
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nt(s):
    a=N[s[0]];i=1
    if s[1]=='b':a-=1;i=2
    elif s[1]=='#':a+=1;i=2
    return a+12*(int(s[i:])+1)
ev=[];cc=[]
def n(ch,t,no,d,v,h=8):
    no=nt(no) if isinstance(no,str) else no;ev.append((max(0,int(t*TPQ)+random.randint(0,h)),ch,no,max(1,min(127,int(v)+random.randint(-3,3))),int(d*TPQ)))
C={'D':'D2 D4 F#4 A4','A/C#':'C#3 C#4 E4 A4','Bm':'B2 D4 F#4 B4','F#m':'F#2 C#4 F#4 A4','G':'G2 D4 G4 B4','D/F#':'F#2 D4 F#4 A4','Em':'E2 E4 G4 B4','A':'A2 C#4 E4 A4','Bb':'Bb2 D4 F4 Bb4','C':'C3 E4 G4 C5'}
A=['D','A/C#','Bm','F#m','G','D/F#','Em','A'];A2=A[:6]+['A','D'];B=['G','A','F#m','Bm','G','A','Bb','C']
def m(s):return [(x.split(':')[0],float(x.split(':')[1])) for x in s.split()]
MA=[m('A4:1 D5:1.5 E5:.5 F#5:1'),m('E5:2 C#5:1 A4:1'),m('B4:1 D5:1.5 E5:.5 F#5:1'),m('C#5:3 A4:1'),m('B4:1 D5:1 G5:1.5 F#5:.5'),m('F#5:1.5 E5:.5 D5:2'),m('E5:1 F#5:.5 G5:.5 B4:2'),m('C#5:1 D5:.5 C#5:.5 A4:2')]
MA2=MA[:6]+[m('G5:1 F#5:.5 E5:.5 C#5:2'),m('D5:4')]
MB=[m('G5:1.5 F#5:.5 G5:1 B5:1'),m('A5:2.5 G5:.5 E5:1'),m('F#5:1.5 E5:.5 C#5:2'),m('D5:1 F#5:1 B5:2'),m('B5:1.5 A5:.5 G5:1 D5:1'),m('E5:1 A5:1 C#6:1 A5:1'),m('D5:1 F5:1 Bb5:2'),m('G5:1 E5:1 C5:1 E5:1')]
prog=A+A2+B+A2;mel=MA+MA2+MB+MA2;T=len(prog)*4
F=[.55,.72,1,.9] # força de cada parte
CH=dict(harpa=0,cordas=1,cello=2,flauta=3,trompa=4,timp=5,oboe=6,coro=7,viol=8,baixo=10,sino=11)
fora=0
for i,(c,md) in enumerate(zip(prog,mel)):
    t=i*4;p=i//8;j=i%8;f=F[p];q=[nt(x) for x in C[c].split()];bx,ac=q[0],q[1:]
    cres=1+.12*(j/7) if p in(1,2) else 1
    # harpa: arpejo que sobe e desce, mais aberto a cada parte
    r=bx+12 if bx<45 else bx;ar=[r,ac[0],ac[1],ac[2],ac[0]+12,ac[2],ac[1],ac[0]] if i%2==0 else [r,ac[1],ac[2],ac[0]+12,ac[1]+12,ac[0]+12,ac[2],ac[1]]
    for k,x in enumerate(ar):n(0,t+k*.5,x,1.6,(66 if k==0 else 50+4*(k in(2,4)))*(1 if p!=2 else .85),10)
    # cordas: acorde seguro, com respiração no meio
    for x in ac:n(1,t,x,3.96,46+34*f)
    for k in range(8):cc.append((int((t+k*.5)*TPQ),1,11,int((62+50*f)*cres*(.86+.14*(1-abs(k-3.5)/3.5)))))
    if p>0:n(10,t,bx,3.9,60+22*f)
    # violoncelo: responde ao tema com a terça e a quinta do acorde
    if p in(1,3):n(2,t,ac[1]-12,2,64);n(2,t+2,ac[2]-12 if j%2 else ac[0]-12,1.95,60)
    if p==2:
        for x in(ac[0]-12,ac[2]-12):n(4,t,x,3.8,70)
        for x in ac:n(7,t,x,3.96,66)
        n(5,t,bx if bx>=38 else bx+12,1,84 if j in(0,4,6) else 62)
        if j in(3,5,7):n(5,t+3,bx if bx>=38 else bx+12,.5,50);n(5,t+3.5,bx if bx>=38 else bx+12,.5,58)
    u=t
    for no,d in md:
        x=nt(no);fr=d*.98;v=(74 if d>=1.5 else 68)+(4 if u==t else 0)
        if p==0:n(3,u,x,fr,v)
        if p==1:n(3,u,x,fr,v);n(6,u,x-12,fr,v-14)
        if p==2:n(8,u,x,fr,v+10);n(8,u,x-12,fr,v);n(4,u,x-12,fr,v+4)
        if p==3:n(8,u,x,fr,v+2);n(3,u,x+12 if x<nt('E5') else x,fr,v-12)
        if d>=1 and x%12 not in {y%12 for y in q}:fora+=1
        u+=d
    if j==0 and p in(1,2,3):n(11,t,ac[2]+12,2,46)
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
prg={0:46,1:48,2:42,3:73,4:60,5:47,6:68,7:52,8:48,10:43,11:9};vol={0:96,1:70,2:78,3:92,4:72,5:76,6:62,7:62,8:88,10:70,11:44};pan={0:42,1:70,2:86,3:58,4:36,5:64,6:74,7:64,8:46,10:84,11:96}
tr=b'\x00\xff\x51\x03'+int(6e7/BPM).to_bytes(3,'big')
for c in prg:tr+=b'\x00'+bytes([0xC0|c,prg[c]])+b'\x00'+bytes([0xB0|c,7,vol[c]])+b'\x00'+bytes([0xB0|c,10,pan[c]])+b'\x00'+bytes([0xB0|c,91,70])
a=0
for t,_,x in L:tr+=vl(t-a)+x;a=t
tr+=b'\x00\xff\x2f\x00';open('reino2.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TPQ)+b'MTrk'+struct.pack('>I',len(tr))+tr)
S=T*60/BPM;print('laço',round(S,4))
subprocess.run(['fluidsynth','-ni','-g','0.5','-r','44100','-o','synth.reverb.active=1','-o','synth.reverb.room-size=0.82','-o','synth.reverb.damp=0.3','-o','synth.reverb.width=1','-o','synth.reverb.level=0.8','-F','reino2.wav','/usr/share/sounds/sf3/MuseScore_General_Full.sf3','reino2.mid'],check=True,capture_output=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f'{S:.5f}','-t',f'{S+.4:.5f}','-i','reino2.wav','-ar','44100','-ac','2','reino2c.wav'],check=True)
