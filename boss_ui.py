import json,os
S='/tmp/claude-0/s/806285010649/scratchpad/';F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
i=t.rindex("abreMu();\n");t=t[:i]+open(S+'boss.js').read()+t[i:]
r("return{img:n,rig:d.rig,peso:.6,lento:.85,f:FIG[n],lado:q==='ele'?1:-1,manto:-3,esc:1.2*tamG","return{img:n,rig:d.rig,peso:.6,lento:.85,f:FIG[n],lado:q==='ele'?1:-1,manto:-3,esc:1.2*tamG")
r("if(outro){if(mo.rei==='drag')","if(outro){if(mo.boss!=null){const n='bs'+mo.boss,fu=mo.vida<mo.max/2;return{img:n,rig:RIG[n],peso:.5,lento:.7,f:FIG[n],lado:1,manto:-3,esc:BSE[mo.boss]*(fu?1.06:1),id:'mon',cor:fu?'#ff4a3a':COR[mo.el],brilho:fu?.5:0}}if(mo.rei==='drag')")
r("[.777,.68,.86,.33,.19,-.05,.9,1,2]]};","""[.777,.68,.86,.33,.19,-.05,.9,1,2]],
bs0:[[.26,.676,.034,.62,.22,.055,1.05,0,1],[.33,.777,.385,.965,.13,.075,1.2,.8,1],[.426,.763,.568,.951,.14,-.075,1.1,2.1,1],[.534,.676,.743,.857,.14,-.07,1.25,3.3,1],[.723,.256,.804,.748,.2,-.07,1.1,1.2]],
bs1:[[.371,.561,.229,.615,.17,.055,1.2,.5,1],[.371,.71,.03,.927,.26,-.09,1.5,0,2],[.519,.588,.974,.927,.32,.09,1.5,.25,2],[.587,.303,.928,.384,.17,-.09,1.2,1.4]],
bs2:[[.33,.66,.07,.645,.2,.05,1.1,.5,1],[.19,.745,.32,.957,.1,.06,1.4,1.2],[.446,.63,.93,.5,.3,.08,1.2,.25,2],[.75,.33,.85,.4,.08,.05,1.2,1]],
bs3:[[.377,.675,.335,.83,.13,.035,.85,.8,1],[.25,.675,.108,.25,.17,-.045,.85,0,2],[.718,.675,.86,.25,.18,.045,.85,.25,2]]};""")
r("const PESO={m02","const BSE=[1.42,1.42,1.42,1.45];\nconst PESO={m02")
r("figM=mo=>mo.rei","figM=mo=>mo.boss!=null?'bs'+mo.boss:mo.rei");r("nomeMon=mo=>mo.rei","nomeMon=mo=>mo.boss!=null?BOSS.find(b=>b.el===mo.boss).nome:mo.rei")
r("<b>${Math.max(0,mo.vida)} de vida${mo.vida>0","<b>${mo.boss!=null?E.boss.ini>mo.vida?`Você tirou ${nB(E.boss.ini-Math.max(0,mo.vida))}`:`${nB(mo.vida)} de vida`:`${Math.max(0,mo.vida)} de vida`}${mo.vida>0")
r("f=mo.dano+fs[i],sc=(X.pos=i","f=Math.round(mo.dano*(mo.fg?mo.fg[i]:1))+fs[i],sc=(X.pos=i")
r(":M.risco(E.dados[i],e,X,mo,E.solta",":!E.boss&&M.risco(E.dados[i],e,X,mo,E.solta")
r("${m1.rei?'Derrube a defesa do reino'","${m1.boss!=null?m1.vida<m1.max/2?'O boss está em fúria':'Tire o máximo de vida que conseguir':m1.rei?'Derrube a defesa do reino'")
r("Ele revida cada um: ${m1.dano+1} a ${m1.dano+6}.`","${m1.fg?`Ele revida cada um: ${Math.round(m1.dano*Math.min(...m1.fg))+1} a ${Math.round(m1.dano*Math.max(...m1.fg))+6}.`:`Ele revida cada um: ${m1.dano+1} a ${m1.dano+6}.`}`")
r("if(E.inv){E.mon=null;vidas();return false}","if(E.inv||E.boss){E.mon=null;vidas();return false}")
r("async function fimFera(mo){","async function fimFera(mo){if(E.boss){fimBoss();return true}");r("function fimH(g,quem,como){document.querySelector('#sai')?.remove();","function fimH(g,quem,como){document.querySelector('#sai')?.remove();if(E.boss)return fimBoss();")
r("&&!E.tut&&!E.inv&&!PV","&&!E.tut&&!E.inv&&!E.boss&&!PV")
r("if(q==='sim')E.inv?ranking()","if(q==='sim')E.boss?(guardaB(),chefeJ()):E.inv?ranking()")
r("tx=E.inv?'A invasão","tx=E.boss?'O ataque acaba aqui e conta como um dos três de hoje. O dano que você já fez fica valendo.':E.inv?'A invasão")
# o relógio do ataque anda só enquanto a pessoa escolhe
r("return;resta--;relogio();","return;if(E?.boss&&!E.boss.fim){E.boss.s--;pintaRod();if(E.boss.s<=0){fimBoss();return}}resta--;relogio();")
r("n=E.tut?0:E.rod||0,k=n+(au?'a':'');","n=E.tut?0:E.rod||0,k=(E.boss?E.boss.s+'b':n)+(au?'a':'');")
r("<small>${au?'Auto':n?'Rodada':'Menu'}</small><b>${n||''}${SETAB}</b>","<small>${E.boss?'Tempo':au?'Auto':n?'Rodada':'Menu'}</small><b>${E.boss?`${Math.floor(E.boss.s/60)}:${String(E.boss.s%60).padStart(2,'0')}`:n||''}${SETAB}</b>")
# entrada: tela inicial e mapa
r('<button class="leve" data-a="rank">Ranking</button><button class="leve" data-conto="0">','<button class="leve" data-a="rank">Ranking</button><button class="leve lgo" data-a="boss">Boss da semana</button><button class="leve lgo" data-conto="0">')
CR='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M3 2c.3 3 1.600 4.900 3.700 5.900A8 8 0 0 0 5 13c0 2 .8 3.700 2 4.900V21h2.500v-2h1.300v2h2.400v-2h1.300v2H17v-3.100c1.200-1.200 2-2.900 2-4.900a8 8 0 0 0-1.700-5.100C19.400 6.900 20.700 5 21 2c-1.700 2-3.600 2.900-6 3a9 9 0 0 0-6 0C6.600 4.900 4.700 4 3 2zm6 9.200a2 2 0 1 1 0 4 2 2 0 0 1 0-4zm6 0a2 2 0 1 1 0 4 2 2 0 0 1 0-4z"/></svg>'
r("""${abreR()?`<button class="cs" data-a="reino" aria-label="Seu reino">""","""${H.f>=LIC?`<button class="cs bsb${restaB()?' tem':''}" data-a="boss" aria-label="Boss da semana">"""+CR+"""</button>`:''}${abreR()?`<button class="cs" data-a="reino" aria-label="Seu reino">""")
# banco: o dano de cada um, e o dia em que a pessoa jogou por último
r("if(B!==ultL){","const C=JSON.stringify([H.nome,H.f,j.ch.l]);if(Object.keys(j.ch.l).length&&C!==ultB){await db.doc('chefe/'+id).set({nome:H.nome,r:raca==='maga'?1:0,f:H.f,l:j.ch.l});ultB=C}if(B!==ultL){");r("let ultR='',ultL='',","let ultR='',ultL='',ultB='',")
r("r:raca==='maga'?1:0,v:vit(H.v)}","r:raca==='maga'?1:0,v:vit(H.v),u:diaB()}",2)
r("q=JSON.stringify([o,raca])","q=JSON.stringify([o,raca,diaB()])")
r("const o={orderBy(...a)","const o={orderBy(...a)");r("(c==='venda'||c==='saque'?[]","(c==='venda'||c==='saque'||c==='chefe'?[]")
i=t.rindex('</style>');t=t[:i]+'''.lgo{grid-column:span 2}.lado4 .lgo{grid-column:auto}.lado4 .lgo:last-child{grid-column:1/-1}.bossj .corpo{gap:12px;padding-top:0;max-width:none}.bpal{position:relative;width:calc(100% + 40px);max-width:560px;height:min(40vh,330px);background:50% 60%/cover no-repeat;display:grid;place-items:end center;overflow:hidden;border-bottom:4px solid #c99442;flex:none}.bpal::before{content:'';position:absolute;inset:0;background:linear-gradient(#06181ecc,#06181e00 34%)}.bpal h2{position:absolute;top:18px;left:60px;right:60px;margin:0;text-align:center;z-index:2;text-shadow:0 2px 6px #000}.bpal img{position:relative;height:88%;max-width:94%;object-fit:contain;object-position:50% 100%;filter:drop-shadow(0 8px 8px #000a) drop-shadow(0 0 12px var(--c))}.bpal.furia img{filter:drop-shadow(0 8px 8px #000a) drop-shadow(0 0 18px #ff3a2a) saturate(1.2)}.bpal.caiu img{filter:grayscale(.85) brightness(.5)}.binf,.brk{display:grid;gap:10px;width:100%;max-width:440px;justify-items:center;text-align:center}.binf p,.brk p{margin:0}.binf .go{width:100%}.bvd{position:relative;width:100%;height:32px;border-radius:10px;background:#06181e;border:2px solid #ffffff2b;overflow:hidden}.bvd i{position:absolute;inset:0;background:linear-gradient(#ff6a5c,#c92a3e);transform-origin:0 0;transform:scaleX(var(--x,0));transition:transform .5s}.bvd b{position:relative;font:700 23px/31px Teko,sans-serif;text-shadow:0 1px 3px #000}.bt{font-size:15.5px;color:#ffe9a8}.bdc{font-size:15.5px;line-height:1.4}.abas.dois{grid-template-columns:1fr 1fr}.bossj .lista li{cursor:default}.bossj .aviso:empty{display:none}.topo .bsb+.cs{margin-left:8px}.topo .bsb{position:relative;overflow:visible}.topo .bsb.tem::after{content:'';position:absolute;right:-1px;top:-1px;width:14px;height:14px;border-radius:50%;background:#7dffa8;border:2px solid #06181e}.bsb+.bj{margin-left:8px}@media(orientation:landscape) and (max-height:540px){#app .pe:has(.cred){gap:7px!important;padding:10px 16px!important}#app .pe:has(.cred) h1{font-size:40px;white-space:nowrap}.pe .lado4{gap:7px}.pe .lado4 .leve{min-height:42px;font-size:19px;padding-block:3px 0}.pe .cred{font-size:11px;margin:0}.bossj .corpo{display:grid;grid-template-columns:minmax(0,46%) minmax(0,1fr);gap:12px 18px;padding:0 16px 16px 0;align-items:start}.bpal{width:100%;height:100vh;grid-row:1/span 2;position:sticky;top:0;border-bottom:0;border-right:4px solid #c99442}.binf{padding-top:14px;justify-self:center}.brk{justify-self:center}}'''+t[i:]
r("VERP=28","VERP=29");open(F,'w').write(t)
G='/home/user/duelo/regras.js';t=open(G).read()
r("cr:m('cr',{v:0,d:0,a:0,g:0,b:0})}}","cr:m('cr',{v:0,d:0,a:0,g:0,b:0}),ch:{l:{},dia:0,nd:0,...(o.ch&&o.ch.l?o.ch:{})}}}")
r("if(mo.def&&r.dano)r.dano=Math.max(1,r.dano-mo.def);","if(mo.def&&r.dano)r.dano=Math.max(1,r.dano-mo.def);if(mo.fk&&X.arma===mo.fk&&r.dano)r.dano=Math.round(r.dano*1.25);")
open(G,'w').write(t)
