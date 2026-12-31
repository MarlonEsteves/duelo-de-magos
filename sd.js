const misto=s=>{let h=1779033703;for(let i=0;i<s.length;i++){h=Math.imul(h^s.charCodeAt(i),3432918353);h=h<<13|h>>>19}return h>>>0};
const so=(s,rod,k)=>{let a=misto(`${s}|${rod}||${k}`);a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
for(const [n,f] of [['numero',()=>Math.floor(Math.random()*1e9)],['32',()=>Math.random()*4294967296>>>0],['texto',()=>Math.random().toString(36).slice(2)]]){let c=0;for(let i=0;i<100000;i++)c+=so(f(),9,'qual')<.5;console.log(n,'celestial',(c/1000).toFixed(1)+'%')}
