# dados de pedra rúnica com pedras acesas no lugar dos pontos
F='/home/user/duelo/index.html';t=open(F).read()
assert t.count("VERP=17")==1;t=t.replace("VERP=17","VERP=19")
CSS='''
.f{background:#2c3b4f url(arte/i_dado.webp) 50%/100% 100%;border:0;border-radius:8px;padding:10px;overflow:hidden;backface-visibility:hidden;-webkit-backface-visibility:hidden;box-shadow:inset 0 0 0 1px #0b1420,inset 0 -6px 9px #0004}
.f i{width:9.5px;height:9.5px;border-radius:2.5px;transform:rotate(45deg);background:radial-gradient(circle at 38% 38%,#fffdf0,#ffdf7a 45%,#f0981c);box-shadow:0 0 0 1px #4a2a06,0 0 7px 1px #ffb93b}
.f.um i{width:17px;height:17px;border-radius:4px;background:radial-gradient(circle at 38% 38%,#fff,#7fe9ff 42%,#1b86e0);box-shadow:0 0 0 1.5px #06243f,0 0 12px 3px #46c8ff}
</style>'''
i=t.index("</style>");t=t[:i]+CSS+t[i+8:]
open(F,'w').write(t)
