# prêmios do dragão: os dois ganham Sangue de dragão e um cajado à escolha (EX para quem colaborou mais, SR para quem colaborou menos ou empatou), e cada critério vale um prêmio
import re
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r("XML:10","XML:12");r("ANV:.8,","ANV:.94,")
r("ativ:null,elv:null,","sang:0,sgr:0,rr:[],rp:[],rs:[],grr:0,grp:0,grs:0,ativ:null,elv:null,")
# itens raros guardados: rr Revide, rp Primordial, rs Selo. O mais raro é usado primeiro; gr* é o que está valendo agora
r("gm(X,k){return Math.min(16,X?.jo?.mel[k]||1)},","gm(X,k){return Math.min(16,Math.max(X?.jo?.mel[k]||1,k==='refl'&&X?.refl&&X.grr||0,k==='primo'&&X?.grp||0,k==='pesc'&&X?.selo!=null&&X.grs||0))},tiraR(l){return l?.length?l.sort((a,b)=>a-b).pop():0},")
r("priR(X){return X?.jo?this.PRIMR[this.gm(X,'primo')-1]:0}","priR(X){return this.PRIMR[this.gm(X,'primo')-1]}")
r("volR(X){return X?.jo?this.REVG[this.gm(X,'refl')-1]:.5}","volR(X){return this.REVG[this.gm(X,'refl')-1]}")
r("selR(X){return X?.jo?this.SELG[this.gm(X,'pesc')-1]:0}","selR(X){return this.SELG[this.gm(X,'pesc')-1]}")
r("X.primos--;X.primo=true;return true}","X.primos--;X.grp=this.tiraR(X.rp);X.primo=true;return true}")
r("X.bag[k]--;X[k==='olho'?'ve':k]=true;return true}","X.bag[k]--;if(k==='refl')X.grr=this.tiraR(X.rr);X[k==='olho'?'ve':k]=true;return true}")
i=t.index("DPR:{celestial");j=t.index("VDR:",i)
t=t[:i]+"DPR:{celestial:{dano:{escudo:1},fim:{refl:1},menos:{primo:1},apoio:{cura:1}},abissal:{dano:{cri:14},fim:{carga:3},menos:{selo:1},apoio:{ouro:80}}},DRJ:[.05,.15],GRR:[0,1,6,11,16],CDSR:50,CDEX:70,SGV:200,SGA:30,SGC:10,"+t[j:]
i=t.index(" pagaDragao(A,B,mo");j=t.index("\n",i)
t=t[:i]+""" // quantos critérios cada um venceu. Empate conta para os dois
 placarD(p){return[0,1].map(k=>['dano','fim','menos','apoio'].filter(x=>p[x]===k||p[x]===2).length)},
 // raridade do que o dragão solta: 4 = EX, 3 = SR. No duelo é sempre EX para quem colaborou mais e SR para o outro. Na história é raro: 5% EX e 15% SR; no resto das vezes vem comum (0)
 rarD(X,mais,rnd){if(!X.jo)return mais?4:3;const x=rnd();return x<this.DRJ[0]&&mais?4:x<this.DRJ[0]+this.DRJ[1]?3:0},
 pagaDragao(A,B,mo,rnd=Math.random){this.fere(A);this.fere(B);const p=this.premios(mo),pl=this.placarD(p),sc=rnd(),si=rnd(),r=[A,B].map((X,k)=>{const w={ouro:0,cri:0,refl:0,escudo:0,primo:0,cura:0,carga:0,selo:0},D=this.DPR[mo.dr],mais=pl[k]>pl[1-k];for(const x in D)if(p[x]===k||p[x]===2)for(const q in D[x])w[q]+=D[x][q];w.ouro=Math.round((this.DOURO+w.ouro)*(X.arma==='mercenario'?this.MDR:1));return{...w,xp:this.DXP,caj:this.rarD(X,mais,()=>sc),it:this.rarD(X,mais,()=>si),el:this.forte(X)}});
  [A,B].forEach((X,k)=>{const z=r[k],so=X.ia||(k&&!this.pvp),g=this.GRR[z.it];if(z.primo){X.primos++;if(g)X.rp.push(g)}if(z.refl){X.bag.refl++;if(g)X.rr.push(g)}if(z.selo){X.pesc+=this.PESC;if(g)X.rs.push(g)}if(z.escudo)X.cour=(X.cour||0)+(!g?this.courM(X):X.jo?this.COUR[g-1]:z.it>3?this.CDEX:this.CDSR);for(let i=0;i<z.cura;i++)X.pocoes.push(this.CURA2);X.sang++;if(z.carga)X.cargas=[...X.cargas,...Array(z.carga).fill(6)].sort((a,b)=>b-a).slice(0,this.MAXC);if(so){const q=X.arma||this.CAJCL[X.cam]||'perfurante';if(z.caj)this.ganhaCaj(X,q,z.caj);else X.ped[q]=(X.ped[q]||0)+this.DPED}z.lv=this.recebe(X,z,z.el,so?'atk':'solto');this.sai(X);if(so&&X.max-X.vida>=this.SGM)this.bebeS(X,this.forte(X),'atk')});return{p,r,pl}},
 // Sangue de dragão: só o dragão solta. Cura 200 exatos, soma 30 nos golpes da rodada e dá 10 cristais do elemento escolhido. Logo depois da luta não conta como a poção da rodada
 SGM:100,podeSang(X){return X.sang>0&&(!X.bebeu||!!X.antesD||!!X.livre)},
 bebeS(X,e,onde='solto'){if(!(X.sang>0))return-1;X.sang--;X.sgr=1;const g=Math.min(this.SGV,X.max-X.vida);X.vida+=g;X[onde][e]+=this.SGC;X.pend.push([[e,this.SGC]]);return g},
 sgF(X){return X.sgr?this.SGA:0},"""+t[j:]
r("extra(A){return this.forcaCl(A)","extra(A){return this.sgF(A)+this.forcaCl(A)")
r("(X.arma==='cacador'?this.fc(X):1))+this.forcaCl(X)","(X.arma==='cacador'?this.fc(X):1))+this.sgF(X)+this.forcaCl(X)")
r("X.ativ=null;if(X.bst)X.bst--;","X.ativ=null;X.sgr=0;if(X.bst)X.bst--;")
# na história o cajado raro fica com ele
r("[j.caj[k],j.ped[k]]=this.sobeG(j.caj[k]||0,(j.ped[k]||0)+this.CAJI);","j.caj[k]=Math.max(j.caj[k]||0,this.GRR[n]);")
r("elx:m('elx',{fo:0,ca:0,es:0,mu:0}),","elx:m('elx',{fo:0,ca:0,es:0,mu:0}),sang:i('sang'),rr:[...(o.rr||[])],rp:[...(o.rp||[])],rs:[...(o.rs||[])],")
r("X.elx={fo:0,ca:0,es:0,mu:0,...j.elx};","X.elx={fo:0,ca:0,es:0,mu:0,...j.elx};X.sang=j.sang||0;for(const k of['rr','rp','rs'])X[k]=[...(j[k]||[])];")
r("j.elx={...X.elx};","j.elx={...X.elx};j.sang=X.sang;for(const k of['rr','rp','rs'])j[k]=[...X[k]];")
r("bebeSo(X,O){let g=0;","bebeSo(X,O){let g=0;if(this.podeSang(X)&&X.max-X.vida>=this.SGM){X.bebeu=true;return this.bebeS(X,this.forte(X),'atk')}")
r(" bebe(X){if(!this.podeBeber(X))return 0;X.bebeu=true;const c=this.qual(X);"," bebe(X,k){if(!this.podeBeber(X))return 0;X.bebeu=true;const c=X.pocoes.includes(k)?k:this.qual(X);")
r('X.pesc-=this.PESC;X.selo=e;return true}','X.pesc-=this.PESC;X.grs=this.tiraR(X.rs);X.selo=e;return true}')
open(F,'w').write(t)
