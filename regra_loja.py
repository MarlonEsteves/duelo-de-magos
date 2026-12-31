# loja e economia em volta do cajado. Roda depois do regra_dragao.py
import sys
p=sys.argv[1] if len(sys.argv)>1 else '/home/user/duelo/regras.js';t=open(p).read()
def s(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
# prateleira: nada de cristal. Peça de cajado, peça de selo e as poções. Cajado com 3 peças
s("PRAT:['peca','cri','p1','p2']","PRAT:['peca','esc','p1','p2'],VIT:'primo',VITS:['primo','primo','primo','refl','refl','refl','escudo','escudo','pesc','pesc'],BCAJ:[0,3,6,9,13]")
s("BON:[0,0,2,4,6],DOM:[.5,.5,.6,.8,1]","BON:[0,0,3,5,8],DOM:[.5,.5,.7,.9,1]")
s("NVC:[1,3,6,9]","NVC:[1,3,5,8]")
s("mercenario:[8,12,16,22]","mercenario:[2,4,6,9]")
s("DRU:-25,GUA:1,ARC:12","DRU:-80,GUA:1,ARC:10")
s("FEIA:2","FEIA:3")
s("return{peca:this.VLOJA,cri:this.VCRI,p1:10,p2:20}[k]","return{peca:this.VLOJA,esc:{primo:this.VPRIMO,refl:this.VREFL,escudo:15,pesc:this.VLOJA}[this.VIT],p1:10,p2:20}[k]")
s("if(k==='cri')return this.cristal(X,onde);","if(k==='esc'){X.ouro-=this.custa(k);const v=this.VIT;if(v==='primo')X.primos++;else if(v==='pesc')X.pesc++;else X.bag[v]++;return true}")
s("(X.hoje=X.hoje||{})[k]=1;","(X.hoje=X.hoje||{})[k]=1;")
s("OURO:20,RENDA:10","OURO:40,RENDA:20")
# cajado montado bate mais: +3, +6, +9 e +13 em todo golpe
s("forca(X,e){return X.atk[e]+this.BON[X.nv[e]]}","forca(X,e){return X.atk[e]+this.BON[X.nv[e]]+this.BCAJ[X.nl||0]}")
# cartas de cristal um pouco menores
s("[[1,5,4,20],[2,5,4,20],[3,4,3,15]]","[[1,4,3,20],[2,4,3,20],[3,3,2,15]]")
s("{ops:[[e,8]],v:30}","{ops:[[e,6]],v:30}")
# o computador guarda ouro para as peças e monta sempre, em todos os níveis
s(" compras(X,"," compras(X,...a){const f=X.arma?(X.nl<this.NLMAX?1:0):Math.max(0,this.PECAS-X.pecas),g=Math.min(X.ouro,Math.ceil(f*.25)*this.VLOJA);X.ouro-=g;const o=this.compras0(X,...a);X.ouro+=g;return o},\n compras0(X,")
i=t.index("while(falta()>0&&X.ouro-this.VLOJA>=res&&rnd()<.4+n*.6)");t=t.replace("while(falta()>0&&X.ouro-this.VLOJA>=res&&rnd()<.4+n*.6)","while(falta()>0&&X.ouro-this.VLOJA>=(X.arma?Math.min(res,this.forja(X)):0)&&rnd()<(X.arma?.5:.75)+n*.25)")
a=t.index("if(!X.ia?.semC&&X.ouro-this.VCRI");b=t.index("for(const[c,v]of[['p2'",a);t=t[:a]+t[b:]
# quem domina o elemento tira mais de cada carta dele
s("cri(X,e,p){return p+","cri(X,e,p){return p+this.NVCRI[X.nv[e]]+")
s("BCAJ:[0,3,6,9,13]","BCAJ:[0,3,6,9,13],NVCRI:[0,0,1,1,2]")
# cada rodada: a loja sorteia um escudo, e a roda traz no máximo 2 cartas de cristal e no máximo 2 de item
s(" oferta(k){const o=[];"," oferta(k,rnd=Math.random){this.VIT=this.VITS[Math.floor(rnd()*this.VITS.length)];const o=[],cheio=c=>{const e=!!c.ops;return o.filter(x=>!!x.ops===e).length>=2};")
s("while(j>0&&o.some(x=>this.tipo(x)===this.tipo(k[j])))j--;","while(j>0&&(o.some(x=>this.tipo(x)===this.tipo(k[j]))||cheio(k[j])))j--;")
# as peças de cajado e de selo saem da roda quase todas: estão na loja
s("NPECAS:8","NPECAS:5");s("NESC:9","NESC:4");s("NPRIMO:5","NPRIMO:6");s("NREFL:5","NREFL:6")
# o computador também compra o escudo da loja
s("for(const[c,v]of[['p2',this.CURA2]","if(X.arma||X.pecas>=this.PECAS){const z=this.VIT,ja=z==='primo'?X.primos:z==='pesc'?X.pesc>=this.PESC:X.bag[z];if(!ja&&this.podePrat(X,'esc')&&X.ouro-this.custa('esc')>=res*.25&&rnd()<.3+n*.35)this.pega(X,'esc')}for(const[c,v]of[['p2',this.CURA2]")
s("vampiro:[.75,1,1.5,2]","vampiro:[.55,.7,.95,1.25]");s("perfurante:[1,2,3,6]","perfurante:[1,1,2,4]");s("cacador:[1.75,2.25,2.75,3.5]","cacador:[2.7,3.4,4.1,5.2]")
# os três monstros dão ouro, experiência e cristal; cada um dá mais do que é o forte dele
s("OUROM:10,XPM:6,","OUROM:15,XPM:6,CRIM:1,");s("tipo:'cri',t:[4,3,1]","tipo:'cri',t:[4,3,2]")
s("xp:this.XPM,cri:0};if(mo.vida>0)","xp:this.XPM,cri:this.CRIM};if(mo.vida>0)")
open(p,'w').write(t)
