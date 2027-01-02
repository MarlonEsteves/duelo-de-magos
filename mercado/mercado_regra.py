# regras da loja de cosméticos: o que existe, quanto custa, o que está em uso e quantos lugares cada bag tem
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
COS='''
 // cosméticos: só aparência. t = lugar (d dados, b bag, h cabeça), r = raridade (0 comum, 1 raro, 2 super raro). j.cos = quantos tem de cada; j.cu = o que está em uso ('-' na cabeça = sem chapéu)
 COS:Object.fromEntries([...['marmore','jade','osso','rosa'].map(k=>['d_'+k,{t:'d',r:0}]),...['ambar','flores','borboleta','dragaozinho'].map(k=>['d_'+k,{t:'d',r:1}]),...['estrelas','gelo'].map(k=>['d_'+k,{t:'d',r:2}]),...['verde','pele','raposa','vermelha'].map(k=>['b_'+k,{t:'b',r:0}]),...['azul','borboleta','rosas','coruja'].map(k=>['b_'+k,{t:'b',r:1}]),...['escama','branca','fada','filhote'].map(k=>['b_'+k,{t:'b',r:2}]),['h_flores',{t:'h',r:0}],...['estrelas','ameixa','tiara','dragao'].map(k=>['h_'+k,{t:'h',r:1}]),...['coroa','galhada','gelo','obsidiana'].map(k=>['h_'+k,{t:'h',r:2}])]),
 COSP:{d:[120,450,1400],b:[200,600,1800],h:[150,500,1600]},precoK(k){const c=this.COS[k];return c?this.COSP[c.t][c.r]:0},
 limpaCo(o){const z={};for(const k in this.COS){const n=Math.min(99,Math.floor(+o?.[k])||0);if(n>0)z[k]=n}return z},
 limpaCu(o,co){const z={};for(const s of'dbh'){const k=o?.[s];if(k==='-'&&s==='h')z.h='-';else if(co[k]&&this.COS[k]?.t===s)z[s]=k}return z},
 compraK(j,k){const p=this.precoK(k);if(!p||j.cos[k]||!(j.moedas>=p))return false;j.moedas-=p;j.cos[k]=1;return true},
 usaK(j,s,k){if(k&&!(k==='-'&&s==='h')&&!(j.cos[k]&&this.COS[k]?.t===s))return false;if(k)j.cu[s]=k;else delete j.cu[s];if(s==='b')this.aparaB(j);return true},
 // lugares na bag: quem começa agora tem 4, quem já jogava continua com 8, e a bag em uso pode dar mais. Nunca menos do que a pessoa já tinha
 BAGC:[6,8,10],BAGI:4,bagM(j){const c=this.COS[j?.cu?.b];return Math.max(j?.bi||8,c?this.BAGC[c.r]:0)},
 aparaB(j){if(!j.lv)return;let s=this.bagM(j);const z={};for(const k of this.BAGK){const n=Math.min(s,this.levaB(j,k));if(n>0){z[k]=n;s-=n}}j.lv=z},
'''
r(' // bag: o que vai para a luta, até BAGM unidades.',COS[1:]+' // bag: o que vai para a luta, até BAGM unidades.')
r(" BAGM:8,BAGK:"," BAGM:10,BAGK:")
r("this.totB(j)>=this.BAGM)return false","this.totB(j)>=this.bagM(j))return false")
r("encheB(j,X=j){const o=j.lv||{},z={};let s=this.BAGM;","encheB(j,X=j){const o=j.lv||{},z={};let s=this.bagM(j);")
r("gd:this.limpaD(o.gd),","gd:this.limpaD(o.gd),...(c=>({cos:c,cu:this.limpaCu(o.cu,c)}))(this.limpaCo(o.cos)),bi:o.bi===4||o.bi===8?o.bi:o.nj>0||o.xp>0?8:this.BAGI,")
# mercado entre jogadores
r("PRMAX:999,","PRMAX:9999,")
r(" qtdV(j,k,g){"," qtdV(j,k,g){if(this.COS[k])return Math.max(0,(j.cos[k]||0)-(j.cu[this.COS[k].t]===k?1:0));")
r(" poeQ(j,k,q,g){"," poeQ(j,k,q,g){if(this.COS[k]){const n=(j.cos[k]||0)+q;if(n>0)j.cos[k]=n;else{delete j.cos[k];const s=this.COS[k].t;if(j.cu[s]===k)this.usaK(j,s,null)}return}")
r(" vale1(k,g){"," vale1(k,g){if(this.COS[k])return Math.round(this.precoK(k)*.7);")
r("(k==='arm'||!!this.EQP[k]||","(k==='arm'||!!this.COS[k]&&!g||!!this.EQP[k]||")
open(F,'w').write(t)
