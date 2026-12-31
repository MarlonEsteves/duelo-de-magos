cd /tmp/claude-0/s/806285010649/scratchpad; until ! pgrep -f "^bash grava.sh" >/dev/null;do sleep 2;done; cat grava.txt; bash monta.sh; python3 - <<'P'
from PIL import Image
q=Image.new('RGB',(1720,1500))
for i,(e,n) in enumerate(((1,'160'),(0,'160'),(2,'160'),(3,'160'),(1,'232'),(3,'238'))):
    m=Image.open(f't46/v{e}/{n}.png').convert('RGB');w,h=m.size;c=m.crop((int(.42*w),int(.05*h),w,int(.92*h))) if i<4 else m;c=c.resize((570,int(570*c.height/c.width)),3);q.paste(c,(i%3*575,i//3*750))
q.save('perto.png')
P
python3 folha.py vd0.png 330 $(for i in 008 014 020 026 034 046 070 120 160 200 222 228 234 242 256 290;do echo t46/v0/$i.png;done)
