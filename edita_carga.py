D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:100]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"VIDA:75,OURO:20","CARGA:8,MAXC:3,VIDA:75,OURO:20")
r=s(r,"xp:0,level:1,","xp:0,level:1,cargas:0,pocoes:[],")
r=s(r,"else if(c.cura)X.vida=Math.min(X.max,X.vida+c.cura);","else if(c.cura)X.pocoes.push(c.cura);")
r=s(r," // um dado: devolve o dano de cada um",''' // ataque carregado: a "magia" 4 pula o ataque e guarda uma carga (até MAXC) para as próximas lutas. Soltar gasta todas num ataque só: +CARGA de dano cada
 bebe(X){if(!X.pocoes.length)return 0;const c=X.pocoes.shift(),g=Math.min(c,X.max-X.vida);X.vida+=g;return g},
 bebeSo(X){let g=0;while(X.pocoes.length&&X.max-X.vida>=X.pocoes[0])g+=this.bebe(X);return g},
 guarda(X,mags){X.cargas=Math.min(this.MAXC,X.cargas+mags.filter(e=>e===4).length)},
 gasta(X){const c=X.cargas*this.CARGA;X.cargas=0;return c},
 // o computador decide se pula um ataque para carregar e em qual solta as cargas (s=-1: guarda). mo=monstro, ou null contra o outro mago
 especial(X,O,vals,mags,mo,rod,n,rnd=Math.random){const m=[...mags],c=X.cargas*this.CARGA,ord=vals.map((v,i)=>i).sort((a,b)=>vals[a]-vals[b]);let s=-1;
  if(rnd()>n+.35){if(X.cargas<this.MAXC&&rnd()<.25)m[ord[0]]=4;if(c&&rnd()<.4)s=ord[2];return{m,s}}
  if(mo){const d=vals.map((v,i)=>this.caca(v,m[i],mo.el,X,1).dano),t=d.reduce((a,b)=>a+b,0),k=vals.map((v,i)=>c?this.caca(v+c,m[i],mo.el,X,1).dano-d[i]:0),j=k.indexOf(Math.max(...k));
   if(t<mo.vida&&c&&t+k[j]>=mo.vida)s=j;else if(X.cargas<this.MAXC&&X.vida>30){const w=d.indexOf(Math.min(...d));if(t<mo.vida||t-d[w]>=mo.vida)m[w]=4}return{m,s}}
  const h=ord[2],V=this.visto(O),mata=O.vida<=c+this.golpe(vals[h],m[h],X,V);if(c&&(mata||X.cargas===this.MAXC||X.vida<20||(!this.temMonstro(rod+1)&&X.cargas>1)))s=h;
  else if(X.cargas<this.MAXC&&X.vida>22&&vals[ord[0]]-this.bonus(rod)<=2)m[ord[0]]=4;return{m,s}},
 // um dado: devolve o dano de cada um''')
r=s(r," choque(v,a,b,A,B){if(b"," choque(v,a,b,A,B,ca=0,cb=0){if(a===4||b===4)return{eu:b===4?0:Math.ceil(this.golpe(v+cb,b,B,A)/2),ele:a===4?0:Math.ceil(this.golpe(v+ca,a,A,B)/2),g:null};if(b")
i=r.index("choque(v,a,b,A,B,ca=0");j=r.index(" aplica(v,a,b,A,B)")
bl=r[i:j];k=bl.index("if(b===(a+1)");bl=bl[:k]+bl[k:].replace("golpe(v,a,A,B)","golpe(v+ca,a,A,B)").replace("golpe(v,b,B,A)","golpe(v+cb,b,B,A)");r=r[:i]+bl+r[j:]
r=s(r,"aplica(v,a,b,A,B){const r=this.choque(v,a,b,A,B);","aplica(v,a,b,A,B,ca=0,cb=0){const r=this.choque(v,a,b,A,B,ca,cb);")
r=s(r,"const g=Math.max(1,f-X.def[m]),d=v","const g=Math.max(1,f-X.def[m]);if(e===4)return{dano:0,leva:g};const d=v")
r=s(r,"p=1/(1+Math.exp((mo.vida-c.dano*3)/3.5))","p=1/(1+Math.exp((mo.vida-c.dano*3-X.cargas*this.CARGA*(mo.el===(b+1)%4?2:1)*.8)/3.5))")
open(D+'regras.js','w').write(r)
m=open(S+'mk.js').read()
m=s(m,"const K1=","M.bebeSo(X);const K1=")
m=s(m,"for(let i=0;i<3;i++){const r=M.caca(v[i],p[i],mo.el,X,mo.dano+gs[i]);","const z=q===0&&est==='semcarga'?{m:p,s:-1}:q===0&&dado==='acaso'?{m:p,s:rn(4)-1}:M.especial(X,q?A:B,v,p,mo,rod,nn),fz=[];for(let i=0;i<3;i++){const r=M.caca(v[i]+(z.s===i?M.gasta(X):0),z.m[i],mo.el,X,mo.dano+gs[i]);fz.push(z.m[i]);")
m=s(m,"S.n=(S.n||0)+1;const K=","M.guarda(X,fz);S.n=(S.n||0)+1;const K=")
m=s(m,"  for(let i=0;i<v.length&&A.vida&&B.vida;i++)M.aplica(v[i],x[i],y[i],A,B);","""  M.bebeSo(A);M.bebeSo(B);let za={m:x,s:-1},zb={m:y,s:-1};if(!fin){if(est==='carrega'){if(A.cargas<3){za.m=[...x];za.m[v.indexOf(Math.min(...v))]=4}else za.s=v.indexOf(Math.max(...v))}else if(est!=='semcarga')za=M.especial(A,B,v,x,null,rod,1);zb=M.especial(B,A,v,y,null,rod,n)}
  for(let i=0;i<v.length&&A.vida&&B.vida;i++){const ca=za.s===i?M.gasta(A):0,cb=zb.s===i?M.gasta(B):0;if(ca)S.sol=(S.sol||0)+1;const r=M.aplica(v[i],za.m[i],zb.m[i],A,B,ca,cb);S.mx=Math.max(S.mx||0,r.eu,r.ele)}M.guarda(A,za.m);M.guarda(B,zb.m);""")
m=s(m,"H.push(...x);","H.push(...x.filter(e=>e<4));")
m=s(m,"['solta','bem'],","['semcarga','bem'],['carrega','bem'],['solta','bem'],")
m=s(m,"'maior',S.m","'maior golpe',S.mx,'soltou',(S.sol/S.J).toFixed(1),'maior',S.m")
open(S+'mk.js','w').write(m)
i=m.index("for(const[e,q]of[[");k=m.index("){S.R=S.g=0",i)
open(S+'mw.js','w').write(m[:i]+"for(const[e,q]of[['bem','bem'],['semcarga','bem'],['carrega','bem']]"+m[k:].replace("[0,1,2].map(L=>","[2].map(L=>"))
