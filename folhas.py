# as 6 peças de cada set ficam numa imagem só (st_<set>.webp); a página recorta na hora de mostrar
import re
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
r("const icoA=(n,c='ico')=>`<img class=\"${c}\" src=\"arte/${n}.webp\" alt=\"\">`,","""const PQU={},PQF={},VAZ='data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==';
// peça k: devolve o src; na primeira vez de cada set, busca a folha e completa o que já está na tela
function pecaS(k){if(PQU[k])return PQU[k];const c=M.EQP[k].c;if(!PQF[c]){PQF[c]=1;const i=new Image();i.onload=()=>{const h=i.height,v=document.createElement('canvas');v.width=v.height=h;const x=v.getContext('2d');M.EQS.forEach((s,n)=>{x.clearRect(0,0,h,h);x.drawImage(i,n*h,0,h,h,0,0,h,h);PQU[s+c]=v.toDataURL()});document.querySelectorAll('img[data-q]').forEach(e=>{const u=PQU[e.dataset.q];if(u&&e.src!==u)e.src=u})};i.onerror=()=>{PQF[c]=0};i.src=`arte/st_${c}.webp`}return VAZ}
const pecaI=k=>`src="${pecaS(k)}" data-q="${k}"`;
const srcA=n=>n.startsWith('q_')&&M.EQP[n.slice(2)]?pecaI(n.slice(2)):`src="arte/${n}.webp"`,icoA=(n,c='ico')=>`<img class="${c}" ${srcA(n)} alt="">`,""")
r('src="arte/q_${s+c}.webp" alt="${EQN[s+c][0]}" loading="lazy"','${pecaI(s+c)} alt="${EQN[s+c][0]}"')
r('src="arte/q_chapeu${c}.webp"','${pecaI(`chapeu${c}`)}')
t=t.replace('.ci img[src*="/q_"]','.ci img[data-q]').replace('.lq img[src*="/q_"]','.lq img[data-q]')
assert 'src*="/q_' not in t,re.findall('.{40}src\\*="/q_.{40}',t)
for i in('i','x.ic','s','l.i'):
    a='src="arte/${'+i+'}.webp"';assert a in t,a;t=t.replace(a,'${srcA('+i+')}')
open(F,'w').write(t)
