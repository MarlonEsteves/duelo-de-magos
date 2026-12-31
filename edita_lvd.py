import re
D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a);return t.replace(a,b)
r=open(S+'regras_lvd.js').read()
r=s(r,"LVD:0,","LVD:1,");r=s(r,"VIDAL:15","VIDAL:20");r=s(r,"Cada level dá +15 de vida","Cada level dá +20 de vida e +1 em cada dado lançado")
r=s(r,"Math.max(0,3.5+this.forca(O,e)","Math.max(0,3.5+this.dado(O)+this.forca(O,e)")
open(D+'regras.js','w').write(r)
t=open(D+'index.html').read()
t=s(t,"E.dados[E.sel]+E.bon+M.forca(E.eu,e)","E.dados[E.sel]+E.bon+M.dado(E.eu)+M.forca(E.eu,e)")
i=t.index("segurou ${Math.min(df,v+");t=t[:i]+t[i:].replace("Math.min(df,v+","Math.min(df,v+M.dado(E[q])+",1)
t=s(t,">level ${m.level}${",">level ${m.level}${m.level>1?`<em>+${M.dado(m)}</em>`:''}${")
t=s(t,"+${up[0]*M.VIDAL} de vida`","+${up[0]*M.VIDAL} de vida e +${up[0]*M.LVD} em cada dado`")
t=s(t,"Cada level dá +${M.VIDAL} de vida.","Cada level dá +${M.VIDAL} de vida e +${M.LVD} nos dados.")
i=t.index("</style>");t=t[:i]+".lv em{font-style:normal;color:#fff;margin-left:5px}"+t[i:]
open(D+'index.html','w').write(t)
c=open(S+'c1.js','w');c.write('''const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),er=[];
await Promise.all([[360,600,1],[390,700,1],[360,600,5],[390,700,5]].map(async([W,H,R])=>{const p=await(await b.newContext({viewport:{width:W,height:H}})).newPage();p.on('pageerror',e=>er.push(e.message));
await p.route('http://d/**',r=>{const f=r.request().url().endsWith('regras.js')?'regras.js':'index.html';let x=fs.readFileSync('/home/user/duelo/'+f,'utf8');if(f==='index.html')x=x.replace('async function rodada(){E.rod++;',"async function rodada(){E.rod++;if(E.rod==="+'1'+"){E.rod="+R+";for(const X of[E.eu,E.ele]){X.level=4;X.xp=11;X.max=135;X.vida=135;X.ouro=120}E.eu.atk[1]=2;E.prox=[2,1]}");r.fulfill({contentType:f.endsWith('js')?'text/javascript':'text/html;charset=utf-8',body:x})});
await p.goto('http://d/');for(const a of['zero','niveis','valores','comeca'])await p.click(`[data-a=${a}]`);
if(R===5){await p.click('.niv [data-p="0"]');await p.click('.go')}else{await p.waitForSelector('.go:not([disabled])');await p.click('.go');await p.waitForTimeout(500);await p.click('.go')}
await p.waitForSelector('.mag:not([disabled])');const d=await p.evaluate(()=>[E.dados[E.sel],[...document.querySelectorAll('.mag b')].map(x=>x.textContent).join()]).catch(e=>e.message.slice(0,80));
await p.screenshot({path:'c'+R+W+'.png'});const v=await p.evaluate(()=>{const o=[...document.querySelectorAll('.lin')].map(e=>[e.scrollWidth>e.clientWidth,e.getBoundingClientRect().height|0]);return JSON.stringify(o)});
console.log(W,R,JSON.stringify(d),v);if(R===5){for(let i=0;i<3;i++)await p.click('[data-e="1"]');await p.click('.go');await p.waitForFunction(()=>document.querySelector('.fuga')||document.querySelector('.go').textContent==='Ir ao mercado',null,{timeout:25000});await p.screenshot({path:'c6'+W+'.png'});console.log(await p.textContent('#msg'))}}));console.log(er);await b.close()})()''')
