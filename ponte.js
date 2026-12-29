/* Ponte do PVP fora do Claude: liga os celulares direto um no outro (WebRTC, biblioteca PeerJS).
   Entrega ao jogo a mesma "sala" que ele já usa: join, presence, peers, connected, leave.
   Quem chega primeiro com o código vira o centro da sala; quem chega depois se liga nele. Se o centro cair, outro assume. */
(()=>{
const PRE='duelo-de-magos-',VIDA=12000,opc=()=>({debug:0,...(window.PONTE||{})}),esp=ms=>new Promise(r=>setTimeout(r,ms)),falha=c=>Object.assign(new Error(c),{code:c});
function abre(id){return new Promise((ok,ruim)=>{const p=id?new Peer(id,opc()):new Peer(opc());let f=false;const fim=(e)=>{if(f)return;f=true;clearTimeout(t);if(e){p.destroy();ruim(e)}else ok(p)},t=setTimeout(()=>fim(falha('upstream_error')),12000);p.on('open',()=>fim());p.on('error',e=>fim(Object.assign(falha(e.type==='unavailable-id'?'ocupado':'upstream_error'),{tipo:e.type})))})}
function sala(nome){
 const eu={peer:Math.random().toString(36).slice(2,12),sameTab:true,isMe:true,kind:'viewer',guest:false,by:null,presence:{}},gente=new Map(),fios=new Set();
 let P=null,centro=false,vivo=true,ligando=null;
 const manda=(m,menos)=>{for(const c of fios)if(c!==menos&&c.open)try{c.send(m)}catch(e){}},minha=()=>({t:'p',id:eu.peer,p:eu.presence});
 const larga=c=>{if(!fios.delete(c))return;try{c.close()}catch(e){}for(const[k,g]of gente)if(g.fio===c){gente.delete(k);if(centro)manda({t:'f',id:k})}};
 const prende=c=>{c.visto=Date.now();fios.add(c);
  c.on('data',m=>{c.visto=Date.now();if(!m||typeof m!=='object')return;if(m.t==='p'&&typeof m.id==='string'&&m.id!==eu.peer&&m.p&&typeof m.p==='object'){gente.set(m.id.slice(0,24),{fio:c,d:{peer:m.id.slice(0,24),sameTab:false,isMe:false,kind:'viewer',guest:true,by:null,presence:m.p}});if(centro)manda(m,c)}else if(m.t==='f'){if(gente.get(m.id)?.fio===c)gente.delete(m.id);if(centro)manda(m,c)}});
  c.on('close',()=>larga(c));c.on('error',()=>larga(c));
  c.send(minha());if(centro)for(const[,g]of gente)if(g.fio!==c)c.send({t:'p',id:g.d.peer,p:g.d.presence})};
 const solta=()=>{for(const c of[...fios])larga(c);if(P){const p=P;P=null;p.destroy()}};
 // tenta ser o centro; se já existe um, liga nele
 async function liga(){solta();let p;try{p=await abre(PRE+nome);if(!vivo)return p.destroy();centro=true;P=p;p.on('connection',c=>{const o=()=>{if(P===p&&vivo&&fios.size<8)prende(c);else c.close()};c.open?o():c.on('open',o)});p.on('error',()=>{});return}catch(e){if(e.code!=='ocupado')throw e}
  p=await abre();if(!vivo)return p.destroy();centro=false;P=p;await new Promise((ok,ruim)=>{const c=p.connect(PRE+nome,{reliable:true,serialization:'json'}),t=setTimeout(()=>ruim(falha('upstream_error')),12000);c.on('open',()=>{clearTimeout(t);prende(c);ok()});c.on('error',()=>{clearTimeout(t);ruim(falha('upstream_error'))});p.on('error',()=>{clearTimeout(t);ruim(falha('upstream_error'))})}).catch(e=>{solta();throw e})}
 const religa=()=>ligando||(ligando=liga().finally(()=>{ligando=null}));
 // de tempos em tempos: sinal de vida, corta quem sumiu e refaz a ligação perdida
 const ronda=async()=>{while(vivo){await esp(2500);if(!vivo)return;const ag=Date.now();manda({t:'k'});for(const c of[...fios])if(ag-c.visto>VIDA||!c.open)larga(c);if(ligando)continue;
  if(centro&&P&&!P.destroyed){if(P.disconnected&&!fios.size)religa().catch(()=>{});else if(P.disconnected)try{P.reconnect()}catch(e){}}else if(!fios.size)religa().catch(()=>{})}};
 return{async entra(){for(let k=0;;k++)try{await religa();break}catch(e){if(k>=2||!vivo){vivo=false;solta();throw e}await esp(700)}ronda();return{name:nome,
   presence:async p=>{const n={...eu.presence};for(const k in p)if(p[k]===null)delete n[k];else n[k]=JSON.parse(JSON.stringify(p[k]));eu.presence=n;manda(minha())},
   peers:()=>[eu,...[...gente.values()].map(g=>g.d)],connected:()=>centro?!!P&&(!P.disconnected||fios.size>0):fios.size>0,
   leave:async()=>{if(!vivo)return;vivo=false;manda({t:'f',id:eu.peer});await esp(250);solta()}}}}}
window.claude={use:async n=>n==='room'&&window.Peer&&window.RTCPeerConnection?{join:s=>sala(s).entra()}:null};
})();
