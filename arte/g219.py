import json,cv2,numpy as np
S=" Painterly realistic dark fantasy illustration, crisp sharp focus, plain light grey background. Keep exactly the same pose, the same position, the same sleeve. Correct human anatomy."
L=[]
for n,(x,y),pts,f in(('um',(70,740),[(1,1)],0),('ua',(80,780),[(1,1)],0)):
    a=cv2.imread(n+'_c1d.png')[y:y+280,x:x+280];a=cv2.resize(a,(512,512),interpolation=cv2.INTER_CUBIC);b=a.copy()
    # coordenadas vistas no recorte 480/260 -> 512/280
    k=512/280;cv=lambda X,Y,ox,oy:((X*260/480+ox-x)*k,(Y*260/480+oy-y)*k)
    if n=='um':p=[cv(665-480,185,80,760),cv(682-480,205,80,760),cv(690-480,235,80,760),cv(688-480,268,80,760)];c=(92,118,165)
    else:p=[cv(1120-960,215,100,800),cv(1150-960,232,100,800),cv(1172-960,252,100,800),cv(1186-960,278,100,800)];c=(66,84,118)
    w=[27,25,22,19]
    for e,cor in((2,(22,26,38)),(0,c)):
        for i in range(3):
            for t in np.linspace(0,1,30):
                q=np.array(p[i])*(1-t)+np.array(p[i+1])*t;cv2.circle(b,(int(q[0]),int(q[1])),int((w[i]*(1-t)+w[i+1]*t)/2+e),cor,-1,cv2.LINE_AA)
    bg=np.median(a[-120:,:120].reshape(-1,3),0);m=cv2.erode((np.abs(a.astype(float)-bg).sum(2)<60).astype('uint8'),np.ones((3,3)))[...,None]
    b=np.where(m==1,b,a);cv2.imwrite(f'gv_{n}.png',b)
    quem='man, strong bony hand' if n=='um' else 'woman, slender delicate hand'
    L.append(dict(o=f'mv_{n}.png',w=512,h=512,s=361,p=4,ref=f'gv_{n}.png',t=f"Close up of the bare left hand of an eighty five year old {quem}, hanging relaxed, four long fingers side by side and a thumb, aged wrinkled skin, subtle tendons, no rings, charcoal grey sleeve with silver embroidery."+S))
A="Fantasy game arena background, hand painted digital illustration, vivid rich colors, crisp details. View from a standing person across a wide spacious flat ancient stone paved floor, big round carved stone seal engraved in the floor in the foreground seen in perspective with simple geometric dragon shaped curves. In the background a colossal open ruined sanctuary carved in a mountain: two giant empty stone thrones with broken chains facing each other, left half of the scene lit by warm white golden light from the open sky, right half in cool deep charcoal and violet twilight, the two halves meeting in the middle with first snow falling. Bright and readable, nobody, no people, no creatures, no text, no letters, no frame."
L+=[dict(o='fim_arena.png',w=768,h=768,s=371,p=4,t=A)]
json.dump(L[2:]+L[:2],open('l219.json','w'));cv2.imwrite('../rasc.png',np.hstack([cv2.imread('gv_um.png'),cv2.imread('gv_ua.png')]))
