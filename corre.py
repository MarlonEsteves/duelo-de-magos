# acertos da revisão geral: avisos da luta que se cobriam, cadeado gigante, botão por cima da bag, título e nomes na escolha de classe
import re
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:170]);t=t.replace(a,b)
# avisos da luta: se o lugar já tem um aviso, o novo entra logo acima dele (ou abaixo, se não houver espaço)
r("Math.max(w,Math.min(app.clientWidth-w,x))+'px';setTimeout(()=>e.remove(),1050)","Math.max(w,Math.min(app.clientWidth-w,x))+'px';{const h=e.offsetHeight*.62,X=parseFloat(e.style.left),v=[...app.querySelectorAll('.num')].filter(o=>o!==e).map(o=>({x:parseFloat(o.style.left),y:parseFloat(o.style.top),w:o.offsetWidth/2,h:o.offsetHeight*.62})),bate=q=>v.find(o=>Math.abs(o.x-X)<o.w+w-6&&Math.abs(o.y-q)<(o.h+h)/2);let q=y,b,i=0;while((b=bate(q))&&i++<8)q=b.y-(b.h+h)/2-1;if(q<96){q=y;i=0;while((b=bate(q))&&i++<8)q=b.y+(b.h+h)/2+1}e.style.top=q+'px'}setTimeout(()=>e.remove(),1050)")
# escolha de classe: dá lugar ao botão de voltar
r("</style>","""#folq li b>svg{width:20px;height:20px;vertical-align:-3px;margin-right:4px}
.ficha .pula{position:static;color:#a9c3bd;background:none;text-decoration:underline;justify-self:center;padding:0 8px}
@media(max-width:400px){.clj .corpoj h2{font-size:29px;padding-inline:48px 0}.clj .cam .mag.pint span{font-size:clamp(14px,4.3vw,17px)!important}.clj .cam .mag.pint small{font-size:11.5px!important}}
</style>""")
t,n=re.subn(r"\bVERP=46\b","VERP=47",t);print('versão',n)
open(F,'w').write(t)
