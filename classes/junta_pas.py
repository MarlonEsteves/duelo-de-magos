import glob,os,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
L=[('acende','Dois dados iguais acendem a passiva'),('feiticeiro','Feiticeiro: Pacto de sangue'),('druida','Druida: Casca viva'),('guardiao','Guardião: Memória da pedra'),('arcanista','Arcanista: Sequência perfeita'),('xama','Xamã: Espírito desperto'),('necroeu','Necromante: Troca de almas'),('cronomante','Cronomante: Eco'),('bruxo','Bruxo: Maldição eterna'),('piromante','Piromante: Terra queimada'),('clerigo','Clérigo: Luz que cega'),('tempeu','Tempestário: Para-raios'),('alquimista','Alquimista: Caldeirão')]
F=ImageFont.truetype(sys.argv[1],46);d='v_pas';os.makedirs(d,exist_ok=True);[os.remove(x) for x in glob.glob(d+'/*')];k=0
for n,tx in L:
    q=sorted(glob.glob(f't46/f_{n}/*.jpg'));ap=int(open(f't46/f_{n}/ap').read().split()[0]);a=max(0,ap-(70 if n=='acende' else 34));b=min(len(q),ap+(75 if n=='acende' else 52))
    for x in q[a:b]:
        i=Image.open(x).convert('RGB');W=Image.new('RGB',(i.width,i.height+92),(6,22,28));W.paste(i,(0,92));D=ImageDraw.Draw(W);w=D.textlength(tx,font=F);D.text(((i.width-w)/2,18),tx,font=F,fill=(255,224,150));W.save(f'{d}/{k:05d}.jpg',quality=93);k+=1
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',d+'/%05d.jpg','-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart','passivas.mp4'],check=True);print(k/30,'s')
