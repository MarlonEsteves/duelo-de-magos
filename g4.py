from pw import *
import sys
o=['M.GUA=[1,2,2,3]','M.GUA=[1,1,2,2]'][int(sys.argv[1])]
roda({o:P+';'+o},6000,'.7',4)
