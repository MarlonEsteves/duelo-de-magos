from PIL import Image
import sys;C=sys.argv[1];W=Image.new('RGBA',(1440,240))
for i,s in enumerate(['chapeu','colar','roupa','bota','livro','anel']):W.paste(Image.open(f'pq/q_{s}{C}.webp').convert('RGBA'),(i*240,0))
W.save(f'/home/user/duelo/arte/st_{C}.webp',quality=88);b=Image.new('RGB',W.size,(12,58,70));b.paste(W,(0,0),W);b.save('v2.png')
