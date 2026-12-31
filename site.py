# site fora do Claude: copia o jogo pronto e troca só a ponte do PVP e os textos que falam da conta
import shutil,os
O='/home/user/duelo/';D='/home/user/duelo_site/';S='/tmp/claude-0/s/806285010649/scratchpad/'
import hashlib
SELO=hashlib.sha256(b''.join(open(O+f,'rb').read() for f in('index.html','regras.js','cena.js'))).hexdigest()
# trava: só sai versão que passou inteira pela conferência das telas (vigia.sh)
assert os.path.exists(S+'vigia.ok') and open(S+'vigia.ok').read().strip()==SELO,'NÃO CONFERIDO: rode vigia.sh antes de atualizar'
os.makedirs(D,exist_ok=True)
for p in['arte','ef','som']:shutil.copytree(O+p,D+p,dirs_exist_ok=True)
for f in['regras.js','cena.js']:shutil.copy(O+f,D+f)
shutil.copy(S+'pj/node_modules/peerjs/dist/peerjs.min.js',D+'peerjs.min.js');shutil.copy(S+'pj/node_modules/peerjs/LICENSE',D+'peerjs-LICENSE.txt');shutil.copy(S+'ponte.js',D+'ponte.js');open(D+'.nojekyll','w').close()
t=open(O+'index.html').read()
def r(a,b):
    global t;assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
r('<script src="regras.js"></script>','<script src="peerjs.min.js"></script>\n<script src="ponte.js"></script>\n<script src="regras.js"></script>')
r('<meta name="claude:search"','<meta name="description"')
r('O PVP precisa de internet, da conta do Claude aberta e de um convite para este jogo feito por e-mail.','Confira a internet e tente de novo.')
r('Deixe esta tela aberta.</p>','Depois de mandar o código, volte para esta tela.</p>')
r('Date.now()-t0>12000)','Date.now()-t0>30000)')
import re
V=re.search(r'VERP=(\d+)',t).group(1)
for n in('regras.js','cena.js'):
    assert t.count(f'src="{n}"')==1;t=t.replace(f'src="{n}"',f'src="{n}?v={V}"')
open(D+'index.html','w').write(t)
