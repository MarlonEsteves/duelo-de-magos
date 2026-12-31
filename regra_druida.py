# Druida: escapa do golpe fatal uma vez, só se tinha ao menos RENA da vida antes do golpe; sem imunidade depois e sem vida extra
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r("DRU:[60,20,20,20]","DRU:[0,0,0,0],RENA:.06")
r("if(X.salvo){X.vida=1;return false}if(X.cam==='druida'&&!X.usouVida){X.usouVida=X.salvo=true;","if(this.podeRena(X)){X.usouVida=true;")
r(" tira(X,d){"," podeRena(X){return X.cam==='druida'&&!X.usouVida&&X.vida>=X.max*this.RENA},\n tira(X,d){")
open(F,'w').write(t)
# Víbora: cada vitória soma veneno, até VEMAX vezes; o dano sai no fim da rodada
t=open(F).read()
r("RENA:.06","RENA:.06,VEMAX:3")
r("W.veneno=3;W.vf=Math.round((this.fc(Z))*(this.lugar.veneno||1));","const vb=Math.round(this.fc(Z)*(this.lugar.veneno||1));W.vf=Math.min((W.veneno?W.vf:0)+vb,vb*this.VEMAX);W.veneno=3;")
open(F,'w').write(t)
# o veneno base dobra; nos reinos em que ele já é mais forte, o aumento do lugar cai pela metade para dar no mesmo
t=open(F).read()
r("veneno:[7,10,13,17]","veneno:[14,20,26,34]")
r("{veneno:3.5}","{veneno:1.75}");r("vida:.62,veneno:3}","vida:.62,veneno:1.5}")
open(F,'w').write(t)
# Vampiro cura menos (era .55/.7/.95/1.25): era o que deixava o Guardião acima dos outros
t=open(F).read()
r("vampiro:[.55,.7,.95,1.25]","vampiro:[.4,.5,.7,.95]")
open(F,'w').write(t)
