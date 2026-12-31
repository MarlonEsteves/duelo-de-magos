# Piromante: o meteoro. Começa pelas regras, depois a tela (piro_ui.py)
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
r("bruxo:.25},","bruxo:.25,piromante:.25},")
r("oculto'},NCL:2","oculto',piromante:'perfurante'},NCL:2");r("'cronomante','bruxo'],LVCAM","'cronomante','bruxo','piromante'],LVCAM")
r("cronomante:0,bruxo:2},","cronomante:0,bruxo:2,piromante:1},MTB:70,MTC:20,MTX:3,MTR:2,")
r("'cronomante','bruxo','critico','vampiro'],EQK","'cronomante','bruxo','piromante','critico','vampiro'],EQK");r("bruxo:3,xama:6}","bruxo:3,piromante:3,xama:6}")
r("mrc:0,est:0,","mrc:0,est:0,met:0,mef:0,")
r(" marcaB(X,T,acertou",""" // meteoro do Piromante, guardado em quem vai levar (T): met = rodadas até cair, mef = golpes de Fogo que o deixaram maior. c = '0' ou '1' no dragão, um para cada mago
 forcaMt(X,n){return this.masC(X,this.MTB+this.MTC*n)},
 // nenhum escudo segura a queda, e ela também não gasta nem quebra o escudo
 // no primeiro dado da rodada: chama o meteoro, conta a rodada ou ele cai. Devolve a força da queda; ao cair, o próximo já foi chamado
 caiMt(X,T,c=''){if(X.cam!=='piromante'||X.pos)return 0;const a='met'+c,b='mef'+c;if(!T[a]){T[a]=this.MTR;T[b]=0;return 0}if(--T[a])return 0;const f=this.forcaMt(X,T[b]);T[a]=this.MTR;T[b]=0;return f},
 cresceMt(X,T,sim,c=''){if(X.cam!=='piromante'||!sim||!T['met'+c])return 0;return T['mef'+c]<this.MTX?++T['mef'+c]:0},
 // criatura: se ela cair antes, o meteoro segue no céu e passa para a próxima
 herdaMt(X,mo){if(X.cam==='piromante'&&X.mtk&&!mo.met){[mo.met,mo.mef]=X.mtk;X.mtk=null}},
 marcaB(X,T,acertou""")
r("{const n=this.forcaEp(X);if(n){r['nec_'+k]=n;d+=n}}if(d){","""{const n=this.forcaEp(X);if(n){r['nec_'+k]=n;d+=n}}if(X.cam==='piromante'&&X.vida>0){const f=this.caiMt(X,O);if(f){r['met_'+k]={d:f};d+=f}if(this.cresceMt(X,O,e===1&&r[k]>0&&r.g!==k))r['mec_'+k]=1}if(d){""")
r("r.mal=m;r.mrs=n}}X.aperta","r.mal=m;r.mrs=n}}{this.herdaMt(X,mo);const f=this.caiMt(X,mo);if(f){r.dano+=f;r.met=f}if(this.cresceMt(X,mo,e===1&&r.dano>0&&mo.el!==0))r.mec=1;if(X.cam==='piromante')X.mtk=mo.vida-r.dano<=0&&mo.met?[mo.met,mo.mef]:null}X.aperta")
open(F,'w').write(t)
