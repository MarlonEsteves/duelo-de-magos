import sys
from PIL import Image
# jn.py saida larg alt colunas arquivos...
o,w,h,c,*l=sys.argv[1:];w,h,c=int(w),int(h),int(c);q=Image.new('RGB',(w*c,h*-(-len(l)//c)))
for i,n in enumerate(l):q.paste(Image.open(n).convert('RGB').resize((w,h)),(i%c*w,i//c*h))
q.save(o)
