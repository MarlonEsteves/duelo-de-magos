D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:90]);return t.replace(a,b)
def corta(t,a,b,novo):
    i=t.index(a);j=t.index(b,i);return t[:i]+novo+t[j:]
r=open(D+'regras.js').read()
r=corta(r," // monstros entre as batalhas"," premio(mo,",''' // criaturas elementais entre as batalhas: a mesma, com os mesmos dados e golpes, para os dois. ouro=[quem causa mais dano, o outro]
 MONSTROS:{3:{nome:'Criatura',dano:1,ouro:[15,8]},6:{nome:'Criatura grande',dano:3,ouro:[25,12]},9:{nome:'Criatura gigante',dano:5,ouro:[35,18]}},
 // três golpes escondidos: dois do elemento dela e um surpresa, de outro elemento, em posição sorteada. f = força, revelada só na hora
 golpes(el,mo,rnd=Math.random){const s=Math.floor(rnd()*3),o=(el+1+Math.floor(rnd()*3))%4;return[0,1,2].map(i=>({m:i===s?o:el,f:mo.dano+1+Math.floor(rnd()*6)}))},
 // um dado contra a criatura (m = elemento do golpe dela, f = força). Vencer dobra o dano e evita o golpe; perder corta o dano e dobra a ferida
 caca(v,e,m,X,f){const g=Math.max(1,f-X.def[m]),d=v+this.forca(X,e);return m===(e+1)%4?{dano:d*2,leva:0}:e===(m+1)%4?{dano:Math.floor(d/2),leva:g*2}:{dano:d,leva:g}},
 // o computador só sabe o elemento da criatura, como o jogador
 cacador(vals,el,X,mo,n,rnd=Math.random){return vals.map(v=>{const w=[0,1,2,3].map(e=>[0,1,2,3].reduce((a,m)=>{const r=this.caca(v,e,m,X,mo.dano+3.5);return a+(m===el?2/3:1/9)*(r.dano-(X.vida<15?1.6:.7)*r.leva)},0)+(1-n)*rnd()*9);return w.indexOf(Math.max(...w))})},
''')
t=open(D+'index.html').read()
t=corta(t,"const BIXO={","const CEU=",'''const BIXO=[
 `<path d="M-30 34q-8-26 10-38-10-22 2-40 8-20 26-22-8 12-2 20 18 12 14 40 16 14 10 40z" fill="#2f8fe0"/><path d="M8-66q-8 12-2 20 18 12 14 40 16 14 10 40H2q14-30 4-52-6-26 2-48z" fill="#1b5fa8"/><path d="M-26 0q-18 0-16 18 0 8 8 8-4-10 10-14zM22 0q18 0 16 18 0 8-8 8 4-10-10-14z" fill="#4db5ff"/><path d="M-34 34q6-12 14-4 8-12 18-2 10-10 18 2 10-6 16 4z" fill="#a9dcff"/><path d="M-14-36l11 5-9 5zM14-36L3-31l9 5z" fill="#fff"/><path d="M-8-18q8 8 16 0-3 12-8 12t-8-12z" fill="#0b2b52"/>`,
 `<path d="M-30 34q-10-26 4-42 0 10 6 12-6-34 10-46-2 10 4 14 0-24 10-42 4 22 14 32 2-6 0-12 14 16 8 46 8-4 8-12 10 26-4 50z" fill="#ff7433"/><path d="M4-70q4 22 14 32 2-6 0-12 14 16 8 46 8-4 8-12 10 26-4 50H4z" fill="#c8431a"/><path d="M-20 34q-6-20 6-34 2 8 6 10 0-18 8-28 2 14 10 22 4 2 4-4 10 18 2 34z" fill="#ffc24d"/><path d="M-16-26l13 7-11 5zM18-26L5-19l11 5z" fill="#fff3c4"/><path d="M-9-6l4 5 5-5 5 5 4-5-2 12H-7z" fill="#4a1206"/>`,
 `<path d="M-38-46q38-20 76 0 4 12-14 16-40 8-62-4-6-6 0-12z" fill="#c9f2e6"/><path d="M0-56q22 0 38 10 4 12-14 16-12 3-24 3z" fill="#8cc9bd"/><path d="M-28-28q30 12 56 0 4 14-10 18-24 6-42-4z" fill="#a9ddd1"/><path d="M-20-8q22 8 40 0 2 12-8 16-18 4-30-4z" fill="#c9f2e6"/><path d="M-12 10q14 6 24 0 0 10-6 14-10 2-16-4z" fill="#8cc9bd"/><path d="M-6 25q8 4 13 0L1 38z" fill="#c9f2e6"/><path d="M-20-48l14 6-13 5zM20-48L6-42l13 5z" fill="#123"/><path d="M-9-20q9 6 18 0-2 9-9 9t-9-9z" fill="#123"/><path d="M-44-24q-8 4-4 10M44-26q8 4 4 10M-34 6q-6 4-2 8M32 4q6 4 2 8" stroke="#e9fffa" stroke-width="3" fill="none"/>`,
 `<path d="M-24 10h20v26h-24zM4 10h20l4 26H4z" fill="#6e4a1c"/><path d="M-30-24l16-12h28l16 12-4 38-22 8-26-8z" fill="#a87a35"/><path d="M4-36h10l16 12-4 38-22 8z" fill="#7d5520"/><path d="M-32-24l-14 8-2 30 12 6 8-18zM32-24l14 8 2 30-12 6-8-18z" fill="#8f6227"/><path d="M-15-38l-2-18 10-10h16l9 11-3 17z" fill="#dba94f"/><path d="M3-66h6l9 11-3 17H3z" fill="#a87a35"/><path d="M-12-54l10 4-9 4zM13-54L3-50l9 4z" fill="#fff6d8"/><path d="M-20-10l10 6-4 10M12-26l-4 10 8 6" stroke="#4d3210" stroke-width="3" fill="none"/><path d="M-30-24l6-8 6 4zM18-31l8-3 2 8z" fill="#6fa04a"/>`];
''')
t=corta(t,'${E.mon?`<g transform="translate(200 176)',"</svg>`}\n",'${E.mon?`<g transform="translate(200 180) scale(${[1.15,1.35,1.55][E.rod/3-1]||1.35})"><ellipse cy="35" rx="34" ry="6" fill="#0006"/><g id="mon" class="lut">${BIXO[E.cri]}<circle id="orbe-mon" cy="-2" r="7" fill="${COR[E.cri]}"/></g></g>`:\'\'}')
t=corta(t,"/* monstro: mesmos","let solta=","/* criatura elemental: mesmos dados e golpes para os dois; os golpes só aparecem na hora. Quem causa mais dano ganha mais ouro */\n")
t=corta(t,"async function caca(mo){","async function rodada()",'''async function caca(mo){if(!E.ordem)E.ordem=[0,1,2,3].map(e=>[Math.random(),e]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);const el=E.cri=E.ordem.pop(),N=M.NOME[el],gs=M.golpes(el,mo);E.mon=mo;E.sel=0;E.vez=-1;E.visto=-1;E.bon=0;E.dados=[0,0,0].map(()=>1+Math.floor(Math.random()*6));E.dele=gs.map(g=>g.m);E.meu=[null,null,null];const p2=M.cacador(E.dados,el,E.ele,mo,riv().n);E.fase='rola';pinta();$('passos').innerHTML=`<li aria-current="step" style="grid-column:1/-1;background:${COR[el]}">${mo.nome} d${ART[el]} ${N}</li>`;colunas();botao();{const[x,y]=ponto('mon');toca('b'+el);parte(el,x,y,10,50);onda(x,y,COR[el],130);treme(1)}
 msg(`<b>Quem causar mais dano ganha ${mo.ouro[0]} de ouro</b>Ela dá três golpes: dois de ${N} e um surpresa, de outro elemento.`);await joga();await new Promise(ok=>{solta=ok});
 E.fase='revela';const T2=[0,0],F=[0,0];for(let i=0;i<3;i++){const{m,f}=gs[i],sur=m!==el;E.vez=i-1;colunas();botao();msg(`<b>Golpe ${i+1}</b>Ela prepara o ataque.`);await T(520);E.vez=i;colunas();botao();{const[x,y]=ponto('mon');toca('b'+m);onda(x,y,COR[m],90);parte(m,x,y,6,26);msg(`<b>${sur?'Surpresa! ':''}Golpe d${ART[m]} ${M.NOME[m]}, força ${f}</b>`)}await T(sur?620:420);
  const a=[['eu',E.meu[i],0],['ele',p2[i],1]].map(([q,e,k])=>({q,e,k,r:M.caca(E.dados[i],e,m,E[q],f)}));
  await Promise.all(a.map(z=>voa(z.e,z.q,1,z.r.dano/2,'mon')));const[x,y]=ponto('mon'),g=$('mon');toca('b'+a[0].e);g.style.filter='brightness(4) saturate(0)';for(const z of a){T2[z.k]+=z.r.dano;M.mostra(E[z.q],z.e,'atk');parte(z.e,x,y,7,24);onda(x,y,COR[z.e],70+z.k*20);numero(x+(z.k?44:-44),y-24,'−'+z.r.dano,COR[z.e])}treme(a[0].r.dano+a[1].r.dano>16);await T(130);g.style.filter='';await T(420);
  const fer=a.filter(z=>z.r.leva);for(const z of a)if(!z.r.leva){const[X,Y]=ponto(z.q);numero(Math.max(70,Math.min(app.clientWidth-70,X)),Y-10,'escapou','#7dffa8',1)}
  if(fer.length){g.style.transform='scale(1.25)';await T(120);g.style.transform='';await Promise.all(fer.map(z=>voa(m,'mon',1,z.r.leva/2,z.q)));toca('b'+m);for(const z of fer){const X=E[z.q],p=Math.min(z.r.leva,X.vida-1);X.vida-=p;F[z.k]+=p;const[A,B]=ponto(z.q);parte(m,A,B,8,30);onda(A,B,COR[m],80);numero(A,B-10,'−'+p,COR[m])}vidas();treme(fer.some(z=>z.r.leva>8))}
  const v=a[0],n=M.NOME;msg(`<b>${v.r.leva===0?`${n[v.e]} venceu ${n[m]}: dano dobrado`:m===(v.e+3)%4?`${n[m]} venceu ${n[v.e]}: ferida dobrada`:'Os dois se acertaram'}</b>Dano até agora: você ${T2[0]}, ele ${T2[1]}.`);await T(900)}
 const pr=M.premio(mo,...T2);E.eu.ouro+=pr[0];E.ele.ouro+=pr[1];const g=$('mon'),[x,y]=ponto('mon');parte(el,x,y,13,70);faisca(x,y,'#ffd663',60,11);toca('ganhou');g.style.cssText='transition:all .6s;transform:translateY(40px) scale(1.3,.1);opacity:0';numero(ponto('eu')[0],ponto('eu')[1],`+${pr[0]} ouro`,'#ffd663',1);numero(ponto('ele')[0],ponto('ele')[1],`+${pr[1]} ouro`,'#ffd663',1);vidas();
 msg(`<b>Você causou ${T2[0]}, ele causou ${T2[1]}</b>Você ganhou ${pr[0]} de ouro e perdeu ${F[0]} de vida. Ele ganhou ${pr[1]} e perdeu ${F[1]}.`);go('Ir ao mercado',true);await escolhe();E.mon=null;pinta()}
''')
t=s(t,"||E.visto===i||E.mon?selo","||E.visto===i?selo")
t=s(t,"${(E.mon||E.visto===i)&&es?","${E.visto===i&&es?")
t=corta(t,"${(k=>`<span>${M.NOME[e]}<small>","</button>`).join('')}</div>`}`}","<span>${M.NOME[e]}<small>vence ${M.NOME[(e+1)%4]}</small></span><b>${es&&E.sel>=0?E.dados[E.sel]+E.bon+M.forca(E.eu,e):''}</b>")
t=s(t,"'Atacar o monstro'","'Atacar a criatura'")
t=s(t,"<strong>Monstros.</strong> Nas rodadas 3, 6 e 9 vem um, igual para os dois. Quem causa mais dano ganha mais ouro.","<strong>Criaturas.</strong> Nas rodadas 3, 6 e 9 vem uma de um elemento, igual para os dois. Quem causa mais dano ganha mais ouro.")
t=s(t,"mais o dos monstros","mais o das criaturas")
open(D+'regras.js','w').write(r);open(D+'index.html','w').write(t)
m=open(S+'mk.js').read()
m=s(m,"el=[rn(4),rn(4),rn(4)],T=[0,0]","el=rn(4),gs=M.golpes(el,mo),T=[0,0]")
m=s(m,"M.caca(v[i],e,el[i],X,mo);","M.caca(v[i],e,gs[i].m,X,gs[i].f);S.f=(S.f||0)+r.leva;S.n=(S.n||0)+1/6;")
m=s(m,"console.log('maior',","console.log('ferida por criatura',(S.f/S.n/2).toFixed(1),'maior',")
open(S+'mk.js','w').write(m)
q=open(S+'mm.js').read()
q=s(q,"includes('monstro')","includes('Criatura')").replace("await p.waitForTimeout(720);await foto('monv')","await p.waitForTimeout(1500);await foto('monv')")
open(S+'mm.js','w').write(q)
print('ok')
