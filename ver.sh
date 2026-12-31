arte/ve/bin/python eq_arte.py >/dev/null; timeout 100 node eq.js ${1:-390x844} ${2:-a} ${3:-16} $4; arte/ve/bin/python -c "
from PIL import Image
import sys
W0,H0=map(int,'${1:-390x844}'.split('x'));C=4 if H0>W0 else 2
W=Image.new('RGB',(C*(W0+5),(-(-6//C))*(H0+5)))
for i in range(6):
  try:W.paste(Image.open(f'eq_${2:-a}_{i+1}.png').convert('RGB'),(i%C*(W0+5),i//C*(H0+5)))
  except Exception as e:print(e)
W.save('ol_${2:-a}.png')"
