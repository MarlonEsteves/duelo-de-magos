/* ---- passivas: uma por classe, na história ----
 Dois dados iguais na rodada acendem a passiva dos dois magos. Acesa, fica até o fim da luta.
 Aqui também mora o acerto das classes (KKC): um número por classe, em três tamanhos de vida, no poder principal dela */
(M=>{const rr=Math.round,o={};for(const k of['veste','aplica','rega','golpe','partes','defCl','forcaCl','podeCair','viraAn','tira','choque1','sacrifica','fimRodada','bebeSo','sacSo','cu','bebeS','pcl','curaL','vidaAn','forcaEp','feriEp','tirM','forcaMt','forcaRa'])o[k]=M[k];
Object.assign(M,{KKC:/*KKC*/{},KKN:[315,360,418,500,550,610],KKI:[0,42,42,38,91,105],PAV0:300,
 PAT:{pacto:1/3,casca:60,eco:.5,choq:5,brasa:.5,balanco:25,fo:[5,8,12,18],ca:[7,11,16,24],calG:1.2,cal3:30},
 // vida cheia do começo da luta, com os itens: é ela que diz o tamanho dos poderes de número fixo
 vida0(X){return X.v00??=(X.cam==='xama'?X.max/this.XAV:X.max)},
 cresc(X){return X.jo?Math.max(1,this.vida0(X)/this.PAV0):1},
 // força de cada classe conforme a vida cheia; a sétima conta é quanto dela vem dos itens e não do level
 acerto(X){const k=this.KKC[X.cam],N=this.KKN,I=this.KKI,u=N.length-1;if(!k||!X.jo)return 1;const n=this.vida0(X);let a=u,b=u,f=0;if(n<=N[0])a=b=0;else for(let i=1;i<=u;i++)if(n<N[i]){a=i-1;b=i;f=(n-N[a])/(N[b]-N[a]);break}const it=Math.max(0,n-147-12*(X.jo.nj||1));return(k[a]+(k[b]-k[a])*f)*Math.exp((k[6]||0)*(it-I[a]-(I[b]-I[a])*f)/50)},
 pag(X,n){return rr(n*this.cresc(X))},
 temPa(X){return!!(X.jo&&X.cam&&!X.fin)},
 iguais(v){return v.length===3?[0,1,2].filter(i=>v.some((x,j)=>j!==i&&x===v[i])):[]},
 // quem acendeu agora
 acendePa(A,B,v){return this.iguais(v).length?[A,B].filter(X=>this.temPa(X)&&!X.pa&&X.vida>0).map(X=>(X.pa=1,X)):[]},
 // dano direto: passa pela luz e pela Couraça, a não ser que seja puro
 fereP(O,d,puro){d=rr(d);const r={d:0,luz:0,cou:0,vive:false};if(d<=0||O.vida<=0)return r;if(!puro){r.luz=this.gastaL(O,d);d-=r.luz;r.cou=Math.min(O.cour||0,d);O.cour-=r.cou;d-=r.cou}r.d=d;if(d)r.vive=this.tira(O,d);return r},
 // começo da rodada do duelo, antes dos confrontos: o Eco do Cronomante
 ecoPa(X,O){X.vt=0;const e=X.ecd;X.ecd=0;return X.pa&&X.cam==='cronomante'&&e&&X.vida>0&&O.vida>0?this.fereP(O,e*this.PAT.eco):null},
 // Sequência perfeita: quanto o terceiro golpe ganha
 seqPa(X,e,i){if(!X.pa||X.cam!=='arcanista'||i!==2||X.vt!==2||e>3)return 0;const s=X.cargas;X.cargas=[4];const c=this.carga(X,e);X.cargas=s;return c},
 // Caldeirão: cabem duas poções, e três no fim da história. A cada rodada cada uma sobe um nível, até EX
 temCal(X){return X.cam==='alquimista'&&!!X.pa},calMax(X){return X.jo?.nj>=this.PAT.cal3?3:2},
 sobeCal(X){if(this.temCal(X))for(const p of X.cal||[])p.l=Math.min(3,p.l+1)},
 poeCal(X,k){if(!this.temCal(X)||!this.PAT[k]||!(X.elx[k]>0))return false;X.cal??=[];if(X.cal.length>=this.calMax(X))return false;X.elx[k]--;X.cal.push({k,l:0});return true},
 valCal(X,p){return rr(this.PAT[p.k][p.l]*(1+(this.cresc(X)-1)*this.PAT.calG))},
 tomaCal(X,i){const p=X.cal?.[i];if(!p)return null;X.cal.splice(i,1);const v=this.valCal(X,p);if(p.k==='fo')X.cfo=(X.cfo||0)+v;else X.cca=(X.cca||0)+v;return{...p,v}},
 // o computador espera a poção subir, e toma antes se a luta pedir. Devolve o que tomou
 calSo(X,O){if(!this.temCal(X)||!O)return[];const t=[];X.cal??=[];for(let i=X.cal.length;i--;){const p=X.cal[i];if(p.l>2||(p.k==='ca'?X.vida<X.max*.4||O.cargas.length>1:O.vida<X.max*.25))t.push(this.tomaCal(X,i))}for(const k of['fo','ca'])if(!X.cal.some(p=>p.k===k))this.poeCal(X,k);return t},
 // Xamã em forma de gente, com o espírito do animal do último elemento lançado
 veste(j){const X=o.veste.call(this,j);if(X.cam==='necromante')X.epx=X.epv=rr(this.pag(X,100)*this.acerto(X));return X},
 feriEp(X,d){const z=o.feriEp.call(this,X,d);if(z===2&&X.epx)X.epv=X.epx;return z},
 // Troca de almas: no golpe que mataria o Necromante, o espectro morre no lugar
 tira(X,d){if(X.pa&&X.cam==='necromante'&&!X.tro&&!X.epA&&!X.fin&&X.vida>0&&d>=X.vida&&this.temEp(X)&&X.epv>0){X.tro=1;X.trv=X.vida=Math.min(X.max,X.epv);X.epm=1;X.epc=0;return false}return o.tira.call(this,X,d)},
 // Terra queimada: com a brasa no chão, a cura vale metade
 cu(c,X){const v=o.cu.call(this,c,X);return X?.bra?rr(v*this.PAT.brasa):v},
 bebeS(X,...z){const g=o.bebeS.call(this,X,...z);if(!X.bra||g<1)return g;const m=g>>1;X.vida-=m;return g-m},
 // Casca viva: a cura que passaria da vida cheia vira casca, junto da Couraça
 rega(X){let q=o.rega.call(this,X);X.csg=0;if(X.bra&&q>0){const m=rr(q*(1-this.PAT.brasa));X.vida-=m;q-=m}if(X.pa&&X.cam==='druida'&&X.vida>0&&!X.bra){const s=this.pcl(X,this.DRUC)-q;if(s>0){X.csg=Math.max(0,Math.min(s,this.pag(X,this.PAT.casca)-(X.cour||0)));X.cour=(X.cour||0)+X.csg}}return q},
 // Memória da pedra: segura em dobro o elemento que acabou de levar
 golpe(v,e,A,B){if(!(B.pa&&B.cam==='guardiao'&&B.mem===e))return o.golpe.call(this,v,e,A,B);B.gd=1;const z=o.golpe.call(this,v,e,A,B);B.gd=0;return z},
 partes(v,c,e,A,B){if(!(B.pa&&B.cam==='guardiao'&&B.mem===e))return o.partes.call(this,v,c,e,A,B);B.gd=1;const z=o.partes.call(this,v,c,e,A,B);B.gd=0;return z},
 defCl(X){const a=X.cam==='alquimista',v=o.defCl.call(this,X);return X.gd?v*2:a?rr(v>0?v*this.acerto(X):v)+rr((X.cca||0)*this.acerto(X)):v},
 forcaCl(X){const v=o.forcaCl.call(this,X)+(X.cfo||0);return X.cam==='alquimista'||X.cam==='cronomante'?rr(v*this.acerto(X)):v},
 podeCair(X){return X.cam==='xama'&&(!X.pel||!!X.pf)&&!X.fin},viraAn(X){X.pf=0;X.vir=1;return o.viraAn.call(this,X)},
 // Luz que cega: o próximo golpe do outro não leva a vantagem
 cegou(a,b,A,B){const g=this.venceu(a,b);return g==='eu'&&!!A.ceg||g==='ele'&&!!B.ceg},
 choque1(v,a,b,A,B,ca=0,cb=0,vb=v){return this.cegou(a,b,A,B)?{eu:this.meio(vb,cb,b,B,A),ele:this.meio(v,ca,a,A,B),g:null}:o.choque1.call(this,v,a,b,A,B,ca,cb,vb)},
 sacrifica(X){const c=o.sacrifica.call(this,X);X.sg0=c||0;return c},
 bebeSo(X,O){X.cto=this.calSo(X,O);return o.bebeSo.call(this,X,O)},
 // com o Pacto aceso, o computador se sacrifica mais
 sacSo(X,O,v,m,n,R=Math.random){const k=o.sacSo.call(this,X,O,v,m,n,R);if(k>=0||X.cam!=='feiticeiro'||!X.pa||!this.podeSac(X)||X.vida<X.max*.45||R()>.45)return k;let b=-1;v.forEach((w,i)=>{if(m[i]<4&&(b<0||w>v[b]))b=i});return b},
 fimRodada(X){X.cfo=X.cca=0;const f=o.fimRodada.call(this,X);f.csg=X.csg||0;X.csg=0;X.bra=X.brn||0;X.brn=0;return f},
 aplica(v,a,b,A,B,ca=0,cb=0,vb=v){if(!A.pa&&!B.pa){const r=o.aplica.call(this,v,a,b,A,B,ca,cb,vb);for(const[X,k,q]of[[A,'ele','eu'],[B,'eu','ele']]){if(r.g===q)X.vt=(X.vt||0)+1;X.sg0=0;if(r[k]>0){X.ecd=r[k];X.ece=X===A?a:b}if(r[q]>0){const e=X===A?b:a;if(e<4)X.mem=e}if(X.vir&&X.pel)X.vir=0}return r}
  const P=[[A,B,'ele','eu',a,b],[B,A,'eu','ele',b,a]],ceg=this.cegou(a,b,A,B),l0=[A.luz||0,B.luz||0],r0=[A.rai||0,B.rai||0],t0=[A.tro,B.tro];
  for(const[X,,k,q,e]of P)if(X.cam==='xama'&&e<4){if(X.pa&&!X.pel){X.pel=1;X.pf=1;X.vir=0;X.esp=X.ue??e}X.ue=e}
  const es=[A.pf?A.esp:null,B.pf?B.esp:null],r=o.aplica.call(this,v,a,b,A,B,ca,cb,vb);r.ceg=ceg;
  for(const[X,,,,e]of P)if(X.ceg&&e<4)X.ceg=0;
  P.forEach(([X,O,k,q,e,f],x)=>{const bat=r[k]||0,tom=r[q]||0;
   if(X.pf){X.pf=0;X.pel=0;r['esp_'+q]=es[x]}else if(X.vir&&X.pel){X.vir=0;X.esp=this.escolheAn(X,O);if(es[x]!=null)r['esp_'+q]=es[x]}
   if(r.g===q)X.vt=(X.vt||0)+1;
   if(r.g===q&&X.sg0&&X.pa&&X.vida>0){const h=Math.min(X.max-X.vida,rr(X.sg0*this.PAT.pacto*(X.bra?this.PAT.brasa:1)));X.vida+=h;if(h)r['pac_'+q]=h}X.sg0=0;
   if(tom>0&&f<4){if(X.pa&&X.cam==='guardiao'&&X.mem===f)r['mem_'+q]=1;X.mem=f}if(bat>0){X.ecd=bat;X.ece=e}
   if(X.pa&&X.cam==='clerigo'&&l0[x]>0&&!X.luz&&O.vida>0){O.ceg=1;r['ceg_'+k]=1}
   if(X.pa&&r['mal_'+k]&&O.vida>0){O.mrc=1;r['mrf_'+k]=1}
   if(X.pa&&r['met_'+k]&&O.vida>0){O.brn=1;r['bra_'+k]=1}
   if(X.tro&&!t0[x])r['tro_'+q]=X.trv;
   if(X.pa&&X.cam==='tempestario'&&r0[x]&&tom>0&&X.vida>0&&O.vida>0){const c=this.fereP(O,this.pag(X,this.PAT.choq)*r0[x],1);r['chq_'+k]=c.d;if(c.vive)r.vive[k]=true;if(O.tro&&!t0[1-x])r['tro_'+k]=O.trv}
   if(X.cal?.length&&tom-bat>=this.pag(X,this.PAT.balanco)){const p=X.cal.reduce((m,p)=>p.l>m.l?p:m);r['bal_'+q]={k:p.k,l:p.l,q:p.l<1};if(--p.l<0)X.cal.splice(X.cal.indexOf(p),1)}});
  return r},
 // números que crescem com a vida e levam o acerto da classe
 pcl(X,l){let v=o.pcl.call(this,X,l);if(!X.jo)return v;const g=this.cresc(X)-1;if(l===this.DRUC)v=rr(v*1.35*(1+g*.1));else if(l===this.CLC)v=rr(v*(1+g*.45));return X.cam==='alquimista'||X.cam==='cronomante'?v:rr(v*this.acerto(X))},
 luzX(X){return X.jo?rr(this.CLX*(1+(this.cresc(X)-1)*.45)):this.CLX},
 curaL(X){const q=this.CLX;this.CLX=this.luzX(X);const z=o.curaL.call(this,X);this.CLX=q;return z},
 vidaAn(X){const v=o.vidaAn.call(this,X);return X.jo?rr(rr(v*1.25)*this.acerto(X)):v},
 forcaEp(X){return rr(this.pag(X,o.forcaEp.call(this,X))*this.acerto(X))},
 tirM(X,n){return rr(this.pag(X,o.tirM.call(this,X,n))*this.acerto(X))},
 forcaMt(X,n){return rr(o.forcaMt.call(this,X,n)*this.acerto(X))},
 forcaRa(X){return rr(o.forcaRa.call(this,X)*this.acerto(X))}})
})(Magos);
