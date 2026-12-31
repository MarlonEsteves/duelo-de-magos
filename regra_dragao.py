# dragão em conjunto. Roda depois do regra_v3.py
import sys
p=sys.argv[1] if len(sys.argv)>1 else '/home/user/duelo/regras.js';t=open(p).read()
def s(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
# nível 4 do cajado só existe com a peça rara do dragão
for a,b in [('vampiro:[.75,1,1.5]','vampiro:[.75,1,1.5,2]'),('mercenario:[8,12,16]','mercenario:[8,12,16,22]'),('perfurante:[1,2,3]','perfurante:[1,2,3,6]'),('veneno:[5,7,9]','veneno:[6,8,10,13]'),('cacador:[1.75,2.25,2.75]','cacador:[1.75,2.25,2.75,3.5]'),('critico:[1.6,2.1,2.5]','critico:[1.6,2.1,2.5,3.2]'),('furia:[25,20,15]','furia:[25,20,15,11]')]: s(a,b)
s("X.arma=tipo;X.nl=this.CAJCL[X.cam]===tipo?this.NCL:1;return true","X.arma=tipo;X.nl=this.CAJCL[X.cam]===tipo?this.NCL:1;this.encaixa(X);return true")
s("desmonta(X){if(!X.arma)return false;X.pecas+=this.volta(X);","desmonta(X){if(!X.arma)return false;if(X.temRara){X.temRara--;X.rara=(X.rara||0)+1;X.nl--}X.pecas+=this.volta(X);")
s(" premio(mo){",""" // ---- dragão: elemento neutro, os dois magos juntos. Celestial aguenta mais, Abissal bate mais. Os dois entram com a vida cheia e saem com a porcentagem que tinham
 RDRAG:9,DRAG:{celestial:{golpes:13,fr:.07,nome:'Dragão Celestial'},abissal:{golpes:8,fr:.128,nome:'Dragão Abissal'}},DOURO:60,DXP:14,DPR:{dano:30,menos:3,apoio:8},VDR:.35,MDR:1.5,
 ehDragao(rod){return rod===this.RDRAG},
 sorteia(rnd=Math.random){return rnd()<.5?'celestial':'abissal'},
 dragao(tipo,A,B){const d=this.DRAG[tipo],m=X=>3.5+this.dado(X)+Math.max(...[0,1,2,3].map(e=>this.forca(X,e))),vida=Math.round(d.golpes*(m(A)+m(B)));return{dr:tipo,tipo:'xp',t:[0,0,0],nivel:3,el:9.5,vida,max:vida,h:0,dano:Math.round((A.max+B.max)/2*d.fr),st:{dano:[0,0],tomou:[0,0],cura:[0,0],fim:-1}}},
 // o golpe do dragão pega os dois com a mesma força; cada um reduz com o que preparou
 sofre(X,f){let g=Math.max(1,f-(X.cam==='guardiao'?this.GUA:0)),bl=false,cort=false,volta=0;if(X.primo&&g>this.PRIMO)return{leva:0,bl:true,cort,volta};if(X.escudo){g=Math.ceil(g/2);cort=true}if(X.refl&&g>1){volta=Math.floor(g/2);g-=volta}return{leva:g,bl,cort,volta}},
 // fere o dragão e devolve o que saiu; k = quem bateu
 fereDragao(mo,X,k,d){const q=Math.min(mo.vida,d);mo.vida-=q;mo.st.dano[k]+=q;if(q&&mo.vida<=0)mo.st.fim=k;return q},
 // cajados que valem no dragão além do dano: o Vampiro cura uma parte
 suga(X,d){if(X.arma!=='vampiro'||!d)return 0;const g=Math.min(X.max-X.vida,Math.ceil(d*this.fc(X)*this.VDR));X.vida+=g;return g},
 // poção dada ao outro mago
 socorre(X,Y,mo,k){const g=this.bebe({pocoes:X.pocoes,vida:Y.vida,max:Y.max});Y.vida+=g;mo.st.cura[k]+=g;return g},
 entra(X){X.antesD={p:X.vida/X.max,u:X.usouVida};X.vida=X.max},
 sai(X){const a=X.antesD;X.vida=Math.max(1,Math.round(X.max*a.p));X.usouVida=a.u;X.salvo=X.primo=X.refl=X.escudo=false;delete X.antesD},
 encaixa(X){let n=0;while(X.rara&&X.arma&&X.nl<=this.NLMAX){X.rara--;X.nl++;X.temRara=(X.temRara||0)+1;n++}return n},
 // quatro prêmios: mais dano, último golpe, menos dano tomado e mais apoio. Empate vale para os dois; ninguém apoiou, ninguém ganha
 premios(mo){const s=mo.st,q=(l,f)=>l[0]===l[1]?2:f(l[0],l[1])?0:1;return{dano:q(s.dano,(a,b)=>a>b),fim:s.fim,menos:q(s.tomou,(a,b)=>a<b),apoio:s.cura[0]+s.cura[1]?q(s.cura,(a,b)=>a>b):-1}},
 pagaDragao(A,B,mo){const p=this.premios(mo),r=[A,B].map((X,k)=>{const g=x=>p[x]===k||p[x]===2,ouro=Math.round((this.DOURO+(g('dano')?this.DPR.dano:0))*(X.arma==='mercenario'?this.MDR:1)),xp=this.DXP+(g('apoio')?this.DPR.apoio:0),cri=g('menos')?this.DPR.menos:0,rara=g('fim')?1:0;return{ouro,xp,cri,rara,el:this.forte(X)}});[A,B].forEach((X,k)=>{const z=r[k];if(z.rara){X.rara=(X.rara||0)+1;z.subiu=this.encaixa(X)}z.lv=this.recebe(X,z,z.el,X.ia||k?'atk':'solto');this.sai(X)});return{p,r}},
 perdeDragao(A,B){for(const X of[A,B]){X.ouro=0;this.sai(X)}},
 // o computador no dragão: prepara escudo, bebe e socorre
 preparaD(X,mo){this.usa(X,'primo')||this.usa(X,'refl')||this.usa(X,'escudo')},
 apoiaD(X,Y,mo,k){const pior=mo.dano+6,ev=[];for(let z=0;z<3&&X.pocoes.length;z++){if(X.vida<=pior*2&&X.vida<=Y.vida)ev.push(['bebe',this.bebe(X)]);else if(Y.vida<=pior*3&&Y.vida<X.vida)ev.push(['socorre',this.socorre(X,Y,mo,k)]);else if(X.max-X.vida>=X.pocoes[0]*4&&Y.vida>pior*4)ev.push(['bebe',this.bebe(X)]);else break}return ev},
 magiasD(X,O,v,mo,rod,n){return this.especial(X,O,v,this.cacador(v,X,mo,1),mo,rod,1)},
 premio(mo){""")
open(p,'w').write(t)
