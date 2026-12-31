from PIL import Image
P=Image.open('cd_a_991.png').convert('RGB');C=Image.open('pc_2.png').convert('RGB')
def gap(L,R,n):
    W=Image.new('RGB',(832,1024),(128,128,128));W.paste(L.crop((416,0,576,1024)),(0,0));W.paste(R.crop((0,0,160,1024)),(672,0));W.save(n)
gap(P,C,'gr_a.png');gap(C,P,'gr_b.png')
