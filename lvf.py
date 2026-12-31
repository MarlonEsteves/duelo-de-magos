import sys
from PIL import Image
for c in sys.argv[1:]:Image.open(f'capa2_{c}.png').convert('RGBA').crop((95,54,425,446)).resize((221,260),Image.LANCZOS).save(f'/home/user/duelo/arte/lv_{c}.webp',quality=86,method=6)
