# Tempestário: todo dado 1 ou 2 guarda um raio; no terceiro, a tempestade cai. Começa pelas regras, depois a tela (tempe_ui.py)
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
r("clerigo:.35},","clerigo:.35,tempestario:.25},")
r("clerigo:'vampiro'},NCL:2","clerigo:'vampiro',tempestario:'critico'},NCL:2");r("'piromante','clerigo'],LVCAM","'piromante','clerigo','tempestario'],LVCAM")
r("clerigo:0},CLC:","clerigo:0,tempestario:2},RAF:90,RAV:2,RAX:3,CLC:")
r("'piromante','clerigo','critico','vampiro'],EQK","'piromante','clerigo','tempestario','critico','vampiro'],EQK");r("clerigo:2,xama:6}","clerigo:2,tempestario:3,xama:6}")
r("est:0,luz:0,met:0,","est:0,luz:0,rai:0,met:0,")
r(" // meteoro do Piromante, guardado",""" // Tempestário: rai = raios guardados. Todo dado 1 ou 2 dele guarda um, seja qual for a jogada; no terceiro a tempestade cai na hora. Nenhum escudo segura. Devolve a força da queda
 forcaRa(X){return this.masC(X,this.RAF)},
 raio(X,v){if(X.cam!=='tempestario'||X.vida<=0||v>this.RAV)return 0;X.rai=(X.rai||0)+1;if(X.rai<this.RAX)return 0;X.rai=0;return this.forcaRa(X)},
 // meteoro do Piromante, guardado""")
r("if(X.cam==='piromante'&&X.vida>0){const f=this.caiMt(X,O);","{const n0=X.rai,f=this.raio(X,X===A?v:vb);if(f||X.rai!==n0)r['rai_'+k]=1;if(f){r['tem_'+k]={d:f};d+=f}}if(X.cam==='piromante'&&X.vida>0){const f=this.caiMt(X,O);")
r("{this.herdaMt(X,mo);const f=this.caiMt(X,mo)","{const n0=X.rai,f=this.raio(X,v);if(f||X.rai!==n0)r.rai=1;if(f){r.dano+=f;r.tem=f}}{this.herdaMt(X,mo);const f=this.caiMt(X,mo)")
open(F,'w').write(t)
