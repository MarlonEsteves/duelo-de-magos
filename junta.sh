# junta.sh saida pref telas...
o=$1;p=$2;shift 2;python3 - $o $p $@ <<'P'
import sys
from PIL import Image
I=[Image.open(f't46/at_{sys.argv[2]}_{n}.png').convert('RGB') for n in sys.argv[3:]];k=3 if len(I)>4 and I[0].height>I[0].width else len(I) if I[0].height>I[0].width else 2
w,h=I[0].size;c=Image.new('RGB',(w*k,h*((len(I)+k-1)//k)))
for j,i in enumerate(I):c.paste(i,(j%k*w,j//k*h))
c.save(sys.argv[1])
P
