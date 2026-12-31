# Feiticeiro: uma vez por rodada, no duelo, gasta parte da vida (SACV da vida máxima) para um golpe sair SACK vezes isso mais forte. Nunca mata quem usa
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r("RENA:.06,","RENA:.06,SACV:.1,SACK:2,SACP:.3,")
r(" extra(A){return(",""" custoSac(X){return Math.round(X.max*this.SACV/5)*5},
 forcaSac(X){return Math.round(this.custoSac(X)*this.SACK)},
 podeSac(X){return X.cam==='feiticeiro'&&X.vida>this.custoSac(X)},
 sacrifica(X){if(!this.podeSac(X))return 0;const c=this.custoSac(X);X.sacF=this.forcaSac(X);X.vida-=c;return c},
 // em qual dado o computador se sacrifica: o maior que ele usou para atacar (-1 = nenhum)
 sacSo(X,O,vals,mags,n,rnd=Math.random){if(!this.podeSac(X))return-1;let k=-1;vals.forEach((v,i)=>{if(mags[i]<4&&(k<0||v>vals[k]))k=i});if(k<0)return-1;const c=this.custoSac(X),f=this.forcaSac(X),mata=f+vals[k]>=O.vida;return!O.primo&&!O.refl&&!O.escudo&&(mata||(X.vida-c>X.max*this.SACP&&rnd()<.35+n*.5))?k:-1},
 extra(A){return(""")
r("const r=this.choque(v,a,b,A,B,ca,cb);if(A.lido","const r=this.choque(v,a,b,A,B,ca,cb);for(const[X,O,k,e,s]of[[A,B,'ele',a,'bEle'],[B,A,'eu',b,'bEu']]){if(X.sacF&&e<4&&!r[s]){if(O.primo)r['p'+k]=(r['p'+k]||0)+X.sacF;else{r[k]+=X.sacF;r['sac_'+k]=X.sacF}}X.sacF=0}if(A.lido")
open(F,'w').write(t)
