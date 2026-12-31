import sys;from PIL import Image
o,h,*L=sys.argv[1:];h=int(h);I=[Image.open(f).convert('RGB') for f in L];I=[m.resize((int(m.width*h/m.height),h)) for m in I];n=int(1900//(I[0].width+6));q=Image.new('RGB',((I[0].width+6)*min(n,len(I)),(h+6)*((len(I)-1)//n+1)))
for i,m in enumerate(I):q.paste(m,((I[0].width+6)*(i%n),(h+6)*(i//n)))
q.save(o)
