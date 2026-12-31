# boca que abre e fecha: base = dragão de boca fechada, drgNb = só o focinho aberto, no mesmo lugar. fora da boca as duas são idênticas
import sys,json,numpy as np
from PIL import Image,ImageFilter
D='/home/user/duelo/arte/';k=sys.argv[1];A=Image.open(f'j_{k}.png').convert('RGB');F=Image.open(f'f_{k}.png').convert('RGB');W,H=A.size
m=Image.new('L',(W,H),0);from PIL import ImageDraw
ImageDraw.Draw(m).polygon([(x*W,y*H) for x,y in[(.02,.44),(.13,.40),(.235,.475),(.262,.55),(.25,.66),(.10,.72),(.02,.66)]],fill=255);m=m.filter(ImageFilter.GaussianBlur(7))
C=Image.composite(F,A,m);C.save(f'fc_{k}.png')
