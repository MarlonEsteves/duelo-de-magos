# regras: dois iguais viram um do nível seguinte, o ferreiro cobra moedas e cristais, item pode ficar na bag ou no depósito, e tudo se vende
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
r(" // Cada nível custa 1 cópia no C, 5 no R e 25 no SR. Do nível 5 para a classe seguinte não se paga: 5 C = 1 R, 5 R = 1 SR, 5 SR = 1 EX\n",
""" // Dois itens iguais viram um do nível seguinte. Um item no grau g vale 2^(g-1) cópias do C 1, então o par dele se faz com essas cópias
""")
r("custoG(g){return g>=this.GMAX?null:g<1?1:g%5===0?0:[1,5,25][this.classeR(g)]},","""valeG(g){return g<1?0:2**(g-1)},custoG(g){return g>=this.GMAX?null:g<1?1:this.valeG(g)},
 // o trabalho do ferreiro: moedas e cristais do elemento do item. Montar só gasta moedas. Índice = grau de antes
 FERM:[2,3,4,5,6,10,12,14,16,18,30,35,40,45,50,80],FERC:[0,1,1,1,1,2,2,2,2,2,4,4,4,4,4,6],FERE:{critico:1,cacador:1,furia:0,perfurante:0,veneno:2,oculto:2,vampiro:3,mercenario:3,doma:3,escudo:3,refl:1,primo:0,pesc:2},
 elF(k){const c=this.EQP[k]?.c;return c==null?this.FERE[k]:+c<4?+c:this.FERE[c]??this.AFEL[c]??3},
 grauF(j,k){return(this.EQP[k]?j.eq:j.mel[k]!=null&&!this.FCG[k]?j.mel:j.caj)[k]||0},
 pagaF(j,k){const g=this.grauF(j,k);return g>=this.GMAX?null:{m:this.FERM[g],c:this.FERC[g],e:this.elF(k)}},
 temF(j,k){const p=this.pagaF(j,k);return!!p&&j.moedas>=p.m&&j.ce[p.e]>=p.c},cobraF(j,k){const p=this.pagaF(j,k);j.moedas-=p.m;j.ce[p.e]-=p.c},""")
# copias e pagamento, separados: temQ/temJ/temX = tem o par; pode = tem o par e paga
r("podeQ(j,k){const c=this.custoQ(j,k);return c!=null&&(j.eqp[k]||0)>=c},","parQ(j,k){const c=this.custoQ(j,k);return c!=null&&(j.eqp[k]||0)>=c},podeQ(j,k){return this.parQ(j,k)&&this.temF(j,k)},")
r("melhoraQ(j,k){if(!this.podeQ(j,k))return false;j.eqp[k]-=this.custoQ(j,k);","melhoraQ(j,k){if(!this.podeQ(j,k))return false;j.eqp[k]-=this.custoQ(j,k);this.cobraF(j,k);")
r("podeJ(j,k){const c=this.custoJ(j,k);return c!=null&&(j.ped[k]||0)>=c},","parJ(j,k){const c=this.custoJ(j,k);return c!=null&&(j.ped[k]||0)>=c},podeJ(j,k){return this.parJ(j,k)&&this.temF(j,k)},")
r("podeD(j,k){return this.custoJ(j,k)!=null&&this.faltaJ","parD(j,k){return this.custoJ(j,k)!=null&&this.faltaJ")
r("forjaJ(j,k,o){if(!this.podeD(j,k))return false;const c=this.custoJ(j,k),f=this.faltaJ(j,k);","podeD(j,k){return this.parD(j,k)&&this.temF(j,k)},\n forjaJ(j,k,o){if(!this.podeD(j,k))return false;const c=this.custoJ(j,k),f=this.faltaJ(j,k);this.cobraF(j,k);")
r("podeE(j,k){const c=this.custoE(j,k);return c!=null&&this.temE(j,k)>=c},","parE(j,k){const c=this.custoE(j,k);return c!=null&&this.temE(j,k)>=c},podeE(j,k){return this.parE(j,k)&&this.temF(j,k)},")
r("melhoraE(j,k){if(!this.podeE(j,k))return false;const c=this.custoE(j,k);","melhoraE(j,k){if(!this.podeE(j,k))return false;const c=this.custoE(j,k);this.cobraF(j,k);")
# guardado: g[k]=1 = a peça ou o cajado está no depósito; o resto está na bag ou no corpo
r("lv:this.limpaB(o.lv),","lv:this.limpaB(o.lv),gu:this.limpaU(o.gu),")
r(" limpaQ(o){"," limpaU(o){const z={};for(const k in o||{})if(o[k]&&(this.EQP[k]||this.FCG[k]))z[k]=1;return z},\n guardaU(j,k){const s=this.EQP[k]?.s;if(s){if(!j.eq[k])return false;if(j.us[s]===k)delete j.us[s]}else{if(!j.caj[k])return false;if(j.arma===k)j.arma=null}j.gu[k]=1;return true},pegaU(j,k){if(!j.gu[k])return false;delete j.gu[k];return true},emUso(j,k){return this.EQP[k]?j.us[this.EQP[k].s]===k:j.arma===k},\n limpaQ(o){")
r("usaQ(j,k){if(!j.eq[k])return false;","usaQ(j,k){if(!j.eq[k])return false;delete j.gu[k];")
r("usaJ(j,k){if(!j.caj[k])return false;","usaJ(j,k){if(!j.caj[k])return false;delete j.gu[k];")
r("vesteS(j,c){for(const s of this.EQS)if(j.eq[s+c])j.us[s]=s+c},","vesteS(j,c){for(const s of this.EQS)if(j.eq[s+c])this.usaQ(j,s+c)},")
# venda: g = grau do item vendido inteiro (peça ou cajado montado). Sem g, é cópia, pedaço, cristal...
a=t.index("LOJAMAX:6,");b=t.index(" retira(j,i){")
t=t[:a]+"""LOJAMAX:6,PRMIN:1,PRMAX:999,
 CRV:{cv:'v',ca:'a',cd:'d',cg:'g',cb:'b'},CEV:{e0:0,e1:1,e2:2,e3:3},VENDA:['cv','ca','cd','cg','cb','e0','e1','e2','e3','rac','p1','p2','sang','trans','pesc','escudo','refl','primo'],
 qtdV(j,k,g){if(g)return(this.EQP[k]?j.eq:j.caj)[k]===g&&!this.emUso(j,k)?1:0;return this.EQP[k]?j.eqp[k]||0:this.CRV[k]?j.cr[this.CRV[k]]:k in this.CEV?j.ce[this.CEV[k]]:k==='p1'||k==='p2'?this.temB(j,k):k==='rac'||k==='pesc'||k==='sang'?j[k]||0:k==='primo'?j.primos:k==='escudo'||k==='refl'||k==='trans'?j.bag[k]:j.ped[k]||0},
 // entra (q>0) ou sai (q<0). Um item inteiro que chega fica com o melhor dos dois graus, e o outro vira o par dele
 poeQ(j,k,q,g){if(g){const[a,c]=this.EQP[k]?[j.eq,j.eqp]:[j.caj,j.ped];if(q<0){delete a[k];delete j.gu[k];if(this.EQP[k]&&c[k]>0){c[k]--;a[k]=1}return}const h=a[k]||0;a[k]=Math.max(h,g);const n=this.valeG(Math.min(h,g));if(n)c[k]=(c[k]||0)+n;return}
  if(this.EQP[k]){if(q>0)this.ganhaQ(j,k,q);else j.eqp[k]+=q}else if(this.CRV[k])j.cr[this.CRV[k]]+=q;else if(k in this.CEV)j.ce[this.CEV[k]]+=q;else if(k==='p1'||k==='p2'){const v=k==='p1'?this.CURA1:this.CURA2;for(let n=Math.abs(q);n--;)q>0?j.pocoes.push(v):j.pocoes.splice(j.pocoes.indexOf(v),1)}else if(k==='rac'||k==='pesc'||k==='sang')j[k]=(j[k]||0)+q;else if(k==='arm')j.bag.escudo+=q;else if(k==='primo')j.primos+=q;else if(k==='escudo'||k==='refl'||k==='trans')j.bag[k]=(j.bag[k]||0)+q;else j.ped[k]=(j.ped[k]||0)+q},
 vale1(k,g){if(g)return Math.min(this.PRMAX,this.vale1(k)*this.valeG(g));const p=this.EQP[k];return p?p.el!=null?10:16:this.CRV[k]?k==='cg'||k==='cb'?20:12:k in this.CEV?6:({rac:4,p1:6,p2:10,sang:60,trans:12,pesc:8})[k]||(k==='primo'?25:k==='escudo'||k==='refl'?12:this.deClasse(k)?14:8)},
 itemV(k,g){return(!g||Number.isInteger(g)&&g>0&&g<=this.GMAX&&!!(this.EQP[k]||this.FCG[k]))&&(k==='arm'||!!this.EQP[k]||this.VENDA.includes(k)||this.CAJADOS.includes(k)||!!g&&k==='doma')},
 anuncia(j,i,k,q,p,g){if(j.loja.length>=this.LOJAMAX||!this.itemV(k,g)||q<1||g&&q!==1||this.qtdV(j,k,g)<q)return false;this.poeQ(j,k,-q,g);j.loja.push({i,k,q,p:Math.max(this.PRMIN,Math.min(this.PRMAX,Math.round(p))),...(g?{g}:{})});return true},
"""+t[b:]
r("const[x]=j.loja.splice(n,1);this.poeQ(j,x.k,x.q);return true}","const[x]=j.loja.splice(n,1);this.poeQ(j,x.k,x.q,x.g);return true}")
r("if(!j.arma)j.arma=k;return true},","if(!j.arma){j.arma=k;delete j.gu[k]}return true},")
open(F,'w').write(t)
