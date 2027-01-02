# 4) um arquivo só com a loja e as cabeças: arte/mercado.webp + mercado_dados.json + atelie_dados.js
import numpy as np,json,io,base64,re,os,cv2
from PIL import Image
from assa import pacote,S0
import chapeu as CH
from camadas import NOMES,chapeu,LW,LH
D=os.environ.get('SAI','/home/user/duelo/arte/');T=np.load('assa_tmp.npy',allow_pickle=True)[0];C=256;W=2048;P='/tmp/claude-0/s/806285010649/scratchpad/'
DA=dict(marmore='d_marmore',jade='d_jade',osso='d_osso',rosa='d_rosa',ambar='d_ambar',flores='d_flores',borboleta='d_borboleta',dragaozinho='e_dragaozinho',estrelas='d_estrelas',gelo='d_gelo')
BA=dict(verde='c_verde',pele='c_pele',raposa='e_raposa',vermelha='c_vermelha',azul='c_azul',borboleta='e_borboleta',rosas='e_rosas',coruja='e_coruja',escama='c_escama',branca='c_branca',fada='c_fada',filhote='e_filhote')
im={}
for k,f in DA.items():im['d_'+k]=Image.open(f'lj/{f}.png').convert('RGBA').resize((C,C),3)
def caixa(q,m=6):
    q=q.crop(q.getbbox());q.thumbnail((C-2*m,C-2*m),3) if max(q.size)>C-2*m else None
    e=(C-2*m)/max(q.size);q=q.resize((round(q.width*e),round(q.height*e)),3);o=Image.new('RGBA',(C,C));o.paste(q,((C-q.width)//2,(C-q.height)//2));return o
for k,f in BA.items():im['b_'+k]=caixa(Image.open(f'lj/r_{f}.png'))
for k in NOMES:
    if k[0]=='h':
        c,a,_=chapeu(k,'f');a=np.where(a>.03,a,0);im[k]=caixa(Image.fromarray((np.dstack([c,a])*255).astype('uint8'),'RGBA'))
pos={k:[i%8*C,i//8*C] for i,k in enumerate(im)};y0=-(-len(im)//8)*C+4
# o remendo do corpo leva 4 pontos de sobra em volta: a compressão não escurece a emenda
for k in T['cel']:
    if k[0]=='r':T['cel'][k]=np.pad(T['cel'][k],((4,4),(4,4),(0,0)),'edge');T['lab'][k]=np.pad(T['lab'][k],4,'edge')
cel={k:(v.shape[1],v.shape[0]) for k,v in T['cel'].items()};Q,h=pacote(cel,W);H=y0+h
A=Image.new('RGBA',(W,H));M=np.zeros((h,W),'uint8');MA=np.zeros((h,W),'uint8')
for k,v in im.items():A.paste(v,tuple(pos[k]))
for k,(x,y) in Q.items():A.paste(Image.fromarray(T['cel'][k]),(x,y+y0));l=T['lab'][k];M[y:y+l.shape[0],x:x+l.shape[1]]=l;MA[y:y+l.shape[0],x:x+l.shape[1]]=np.where(k[0]=='r',255,(T['cel'][k][...,3]>127)*255)
A.save(D+'mercado.webp',quality=86,method=6)
CAB=T['CAB'];CAB['y']=y0;CAB['r']={n:[Q['r_'+n][0]+4,Q['r_'+n][1]+y0+4,cel['r_'+n][0]-8,cel['r_'+n][1]-8,*v] for n,v in CAB['r'].items()};CAB['h']={k:[Q[k][0],Q[k][1]+y0,*cel[k],*[round(z,1) for z in v]] for k,v in CAB['h'].items()}
z=io.BytesIO();Image.fromarray(np.dstack([M*40]*3+[MA])).save(z,'WEBP',lossless=True,exact=True,quality=100,method=6);ATM=dict(T['ATM']);ATM['cab']='data:image/webp;base64,'+base64.b64encode(z.getvalue()).decode()
s=open(P+'rt/antes/atelie_dados.js').read();atd=s[:s.index(',ATM=')]
js=lambda o:json.dumps(o,separators=(',',':'));open(P+'atelie_dados.js','w').write(atd+',ATM='+js(ATM)+',CAB='+js(CAB)+';\n')
html=open(os.environ.get('HTML','/home/user/duelo/index.html')).read();fig={}
if not os.path.exists('fig_antes.json'):
    F=html[html.index('/*FIG*/')+7:];F=json.JSONDecoder().raw_decode(F)[0];json.dump({n:F[n] for n in F if re.fullmatch(r'(apr|mg1|mago|mg3|ma1|maga|ma3)_[fc]',n)},open('fig_antes.json','w'))
fig=json.load(open('fig_antes.json'))
for b in('apr','mg1','mago','mg3','ma1','maga','ma3'):
    n=b+'_f';w,hh=Image.open(D+n+'.webp').size;fig.setdefault(n,{})['lar']=round(w/hh,3)
BR=json.load(open('brilhos.json')) if os.path.exists('brilhos.json') else {}
json.dump({'K':round(CAB['K'],5),'w':W,'h':H,'c':C,'p':pos,'b':BR,'fig':fig,'css':''},open(P+'mercado_dados.json','w'))
print(A.size,os.path.getsize(D+'mercado.webp')//1024,'KB',os.path.getsize(P+'atelie_dados.js')//1024,'KB dados',fig)
pv=Image.new('RGB',A.size,(40,70,80));pv.paste(A,(0,0),A);pv.save('../t46/atlas.png')
