# reino do jogador: construções, criatura que defende, loja entre jogadores e invasão. Só na história; o duelo livre não muda
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
r("mel:m('mel',{escudo:1,refl:1,primo:1})}},","mel:m('mel',{escudo:1,refl:1,primo:1}),t:i('t'),rn:m('rn',{castelo:0,casa:0,muro:0,torre:0}),gd:this.limpaD(o.gd),loja:Array.isArray(o.loja)?o.loja.slice(0,this.LOJAMAX):[],ja:Array.isArray(o.ja)?o.ja.slice(-60):[],inv:o.inv||null,fui:m('fui',{})}},")
r(" // o mago entra na fase com o que já conquistou",""" // construções: preço de cada nível, em moedas, e quanto cada nível soma no poder do reino
 OBRA:{castelo:[100,200,350,550,800],casa:[30,60,100,150,220],muro:[50,100,170,260,380],torre:[80,150,240,360]},PODO:{castelo:50,casa:15,muro:30,torre:25},PODD:10,
 custoO(j,k){return this.OBRA[k][j.rn[k]]??null},podeO(j,k){const c=this.custoO(j,k);return c!=null&&j.moedas>=c},
 constroi(j,k){if(!this.podeO(j,k))return false;j.moedas-=this.custoO(j,k);j.rn[k]++;return true},
 poderR(rn,gd){return Object.keys(this.OBRA).reduce((a,k)=>a+rn[k]*this.PODO[k],0)+gd.reduce((a,g)=>a+20+(g.v+g.a)*this.PODD,0)},
 limpaR(o){const n={};for(const k in this.OBRA)n[k]=Math.max(0,Math.min(this.OBRA[k].length,Math.floor(+o?.[k])||0));return n},
 // defesa: até 4 criaturas, que enfrentam o invasor uma atrás da outra. Cada fase vencida depois da escola dá PTF pontos, para vida (v) ou ataque (a); a forma muda com o nível (v+a)
 PTF:2,NVG:14,FORG:[4,9],CUSG:[0,100,250,500],nvG(g){return g.v+g.a},formaG(g){const n=g.v+g.a;return n<this.FORG[0]?0:n<this.FORG[1]?1:2},
 limpaG(o){const z=k=>Math.max(0,Math.min(this.NVG,Math.floor(+o?.[k])||0)),v=z('v');return{c:o?.c==='fera'?'fera':'drag',el:[0,1,2,3].includes(o?.el)?o.el:1,v,a:Math.min(this.NVG-v,z('a'))}},
 limpaD(o){return Array.isArray(o)?o.slice(0,4).map(g=>this.limpaG(g)):[]},
 chamaG(j,g){const n=j.gd.length,c=this.CUSG[n];if(c==null||j.moedas<c)return false;j.moedas-=c;j.gd.push({c:g.c,el:g.el,v:0,a:0});return true},
 GV0:110,GV:24,GA0:27,GA:1.3,GP:1.55,// quem está mais atrás na fila (i) enfrenta um mago já montado, por isso é mais forte
 FILV:.45,FILA:.45,vidaG(g,i=0){return Math.round((this.GV0+this.GV*g.v)*(1+this.FILV*i))},danoG(g,i=0){return Math.round((this.GA0+this.GA*g.a+this.GP*(g.v+g.a))*(1+this.FILA*i))},
 bichoG(g,i=0){const v=this.vidaG(g,i);return{...this.BICHOS[this.formaG(g)],el:g.el,vida:v,max:v,dano:this.danoG(g,i),h:0,rei:g.c}},
 // invasão: quem vence leva parte das moedas que o dono tem guardadas
 SAQ:.2,SAQMAX:200,saque(m){return Math.max(0,Math.min(this.SAQMAX,Math.floor((+m||0)*this.SAQ)))},
 // loja entre jogadores: o item sai da bolsa quando vai para a venda e volta se for retirado
 LOJAMAX:6,PRMIN:1,PRMAX:999,qtdV(j,k){return k==='arm'?j.parm:k==='primo'?j.primos:k==='escudo'||k==='refl'?j.bag[k]:j.ped[k]||0},
 poeQ(j,k,q){if(k==='arm')j.parm+=q;else if(k==='primo')j.primos+=q;else if(k==='escudo'||k==='refl')j.bag[k]+=q;else j.ped[k]=(j.ped[k]||0)+q},
 VENDA:['arm','escudo','refl','primo'],vale1(k){return k==='primo'?25:k==='escudo'||k==='refl'?12:k==='arm'?10:this.deClasse(k)?14:8},
 itemV(k){return this.VENDA.includes(k)||this.CAJADOS.includes(k)},
 anuncia(j,i,k,q,p){if(j.loja.length>=this.LOJAMAX||!this.itemV(k)||q<1||this.qtdV(j,k)<q)return false;this.poeQ(j,k,-q);j.loja.push({i,k,q,p:Math.max(this.PRMIN,Math.min(this.PRMAX,Math.round(p)))});return true},
 retira(j,i){const n=j.loja.findIndex(x=>x.i===i);if(n<0)return false;const[x]=j.loja.splice(n,1);this.poeQ(j,x.k,x.q);return true},
 vendeu(j,i){const n=j.loja.findIndex(x=>x.i===i);if(n<0||j.ja.includes(i))return null;const[x]=j.loja.splice(n,1);j.moedas+=x.p;j.ja.push(i);return x},
 // o mago entra na fase com o que já conquistou""")
open(F,'w').write(t)
