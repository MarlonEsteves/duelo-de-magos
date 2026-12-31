(async()=>{const{b,p,X}=await require('./base2.js')(900,500,{f:15});
const V={atual:'',semcanto:'.f{border-radius:0}',semtransf:'.f i{transform:none}',clip:'.f{overflow:hidden}',int:'.f{border-radius:8px;outline:1px solid #0b1420}',costas:'.f{backface-visibility:hidden}'};
await p.evaluate(()=>{window.Q=EV('[1,2,3,4,5,6].map(v=>`<div class="cena" style="display:inline-block;margin:6px">${cubo(v)}</div>`).join("")')});
for(const[k,c]of Object.entries(V)){await p.evaluate(([k,c])=>{document.body.innerHTML='<style>'+c+'</style><div style="background:#1b5a50;padding:10px;width:560px">'+Q+'</div>'},[k,c]);await p.waitForTimeout(250);await p.screenshot({path:`dt_${k}.png`,clip:{x:0,y:0,width:570,height:100}})}
await b.close()})()
