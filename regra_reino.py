# reino do jogador: construções, criatura que defende, loja entre jogadores e invasão. Só na história; o duelo livre não muda
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
r("mel:m('mel',{escudo:1,refl:1,primo:1})}},","mel:m('mel',{escudo:1,refl:1,primo:1}),t:i('t'),gd:this.limpaD(o.gd),loja:Array.isArray(o.loja)?o.loja.slice(0,this.LOJAMAX):[],ja:Array.isArray(o.ja)?o.ja.slice(-60):[],inv:o.inv||null,fui:m('fui',{}),cr:m('cr',{v:0,d:0,a:0,g:0,b:0})}},")
r(" // o mago entra na fase com o que já conquistou",""" // defesa: até 4 criaturas, que enfrentam o invasor uma atrás da outra. Cada reino da história solta um cristal: vida (v), defesa (d), ataque (a) e os dois da evolução (g, b)
 REGC:['v','d','a','g','b'],CRF:1,CRD:2,CAPF:[5,10,15],EVOQ:3,FORB:.05,CUSG:[0,100,250,500],nvG(g){return g.v+g.a+g.d},formaG(g){return g.f},
 limpaG(o){const f=[0,1,2].includes(o?.f)?o.f:0,T=this.CAPF[f],z=(k,m)=>Math.max(0,Math.min(m,Math.floor(+o?.[k])||0)),v=z('v',T),a=z('a',T-v);return{c:o?.c==='fera'?'fera':'drag',el:[0,1,2,3].includes(o?.el)?o.el:1,f,v,a,d:z('d',T-v-a)}},
 limpaD(o){return Array.isArray(o)?o.slice(0,4).map(g=>this.limpaG(g)):[]},
 podeCr(j,g,k){return j.cr[k]>0&&this.nvG(g)<this.CAPF[g.f]},cristalG(j,i,k){const g=j.gd[i];if(!g||!this.podeCr(j,g,k))return false;j.cr[k]--;g[k]++;return true},
 // a criatura evolui quando enche a forma dela e o dono tem cristais da evolução
 crEvo(g){return g.f<2?['g','b'][g.f]:null},podeEvo(j,g){const k=this.crEvo(g);return!!k&&this.nvG(g)>=this.CAPF[g.f]&&j.cr[k]>=this.EVOQ},evoluiG(j,i){const g=j.gd[i];if(!g||!this.podeEvo(j,g))return false;j.cr[this.crEvo(g)]-=this.EVOQ;g.f++;return true},
 chamaG(j,g){const n=j.gd.length,c=this.CUSG[n];if(c==null||j.moedas<c)return false;j.moedas-=c;j.gd.push({c:g.c,el:g.el,f:0,v:0,a:0,d:0});return true},
 GV0:135,GV:18,GA0:30,GA:.8,GP:.8,GD:1.5,defG(g){return Math.round(this.GD*g.d)},// quem está mais atrás na fila (i) enfrenta um mago já montado, por isso é mais forte
 FILV:.45,FILA:.36,vidaG(g,i=0){return Math.round((this.GV0+this.GV*g.v)*(1+this.FILV*i)*(1+this.FORB*g.f))},danoG(g,i=0){return Math.round((this.GA0+this.GA*g.a+this.GP*this.nvG(g))*(1+this.FILA*i)*(1+this.FORB*g.f))},
 bichoG(g,i=0){const v=this.vidaG(g,i);return{...this.BICHOS[this.formaG(g)],el:g.el,vida:v,max:v,dano:this.danoG(g,i),h:0,f:g.f,def:this.defG(g),rei:g.c}},
 // invasão: quem vence leva parte das moedas que o dono tem guardadas
 SAQ:.2,SAQMAX:200,saque(m){return Math.max(0,Math.min(this.SAQMAX,Math.floor((+m||0)*this.SAQ)))},
 // loja entre jogadores: o item sai da bolsa quando vai para a venda e volta se for retirado
 LOJAMAX:6,PRMIN:1,PRMAX:999,qtdV(j,k){return this.CRV[k]?j.cr[this.CRV[k]]:k==='arm'?j.parm:k==='primo'?j.primos:k==='escudo'||k==='refl'?j.bag[k]:j.ped[k]||0},
 poeQ(j,k,q){if(this.CRV[k])j.cr[this.CRV[k]]+=q;else if(k==='arm')j.parm+=q;else if(k==='primo')j.primos+=q;else if(k==='escudo'||k==='refl')j.bag[k]+=q;else j.ped[k]=(j.ped[k]||0)+q},
 CRV:{cv:'v',ca:'a',cd:'d',cg:'g',cb:'b'},VENDA:['cv','ca','cd','cg','cb','arm','escudo','refl','primo'],vale1(k){return this.CRV[k]?k==='cg'||k==='cb'?20:12:k==='primo'?25:k==='escudo'||k==='refl'?12:k==='arm'?10:this.deClasse(k)?14:8},
 itemV(k){return this.VENDA.includes(k)||this.CAJADOS.includes(k)},
 anuncia(j,i,k,q,p){if(j.loja.length>=this.LOJAMAX||!this.itemV(k)||q<1||this.qtdV(j,k)<q)return false;this.poeQ(j,k,-q);j.loja.push({i,k,q,p:Math.max(this.PRMIN,Math.min(this.PRMAX,Math.round(p)))});return true},
 retira(j,i){const n=j.loja.findIndex(x=>x.i===i);if(n<0)return false;const[x]=j.loja.splice(n,1);this.poeQ(j,x.k,x.q);return true},
 vendeu(j,i){const n=j.loja.findIndex(x=>x.i===i);if(n<0||j.ja.includes(i))return null;const[x]=j.loja.splice(n,1);j.moedas+=x.p;j.ja.push(i);return x},
 // o mago entra na fase com o que já conquistou""")
r("j.ped[fo[a]]=(j.ped[fo[a]]||0)+5;return j","{j.ped[fo[a]]=(j.ped[fo[a]]||0)+5;j.cr[this.REGC[a>>1]]+=5}return j")
# a defesa da criatura tira um tanto de cada golpe que ela leva
r(" caca(v,e,m,X,f,c=0){"," golpeia(v,e,mo,X,f,c=0){const r=this.caca(v,e,mo.el,X,f,c);if(mo.def&&r.dano)r.dano=Math.max(1,r.dano-mo.def);return r},\n caca(v,e,m,X,f,c=0){")
r("const r=this.caca(v,e,mo.el,X,mo.dano+6,c);","const r=this.golpeia(v,e,mo,X,mo.dano+6,c);")
open(F,'w').write(t)
