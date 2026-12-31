// redemoinho em fitas: node tufao.js → fv_tufao.png (12 quadros, 4 colunas, 256x320). simetria de 3: o laço fecha em um terço de volta
const fs=require('fs'),{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('console',m=>console.log(m.text()));const r=await p.evaluate(()=>{
let sd=7;const R=(a,b)=>{sd=(sd*16807)%2147483647;return a+(sd/2147483647)*(b-a)};const W=256,H=320,n=12,o=document.createElement('canvas');o.width=W*4;o.height=H*3;const X=o.getContext('2d'),TT=6.28318,ps=.27;
// raio do funil pela altura (0 pé, 1 boca)
const raio=h=>4+30*Math.pow(h,.85)+82*Math.pow(Math.max(0,(h-.60)/.40),2.1),alt=h=>H-12-h*(H-62);
const F=[];const add=(f)=>{for(let s=0;s<3;s++)F.push({...f,f:f.f+s*TT/3})};
for(let i=0;i<13;i++){const h=R(.0,.72);add({h,L:R(.18,.34),f:R(0,TT),w:R(5,11),r:R(.86,1.05),l:R(.55,1),c:0,tw:R(11,14)})}
for(let i=0;i<22;i++){add({h:R(0,.86),L:R(.10,.26),f:R(0,TT),w:R(1,2.6),r:R(.92,1.22),l:R(.8,1),c:1,tw:R(11,15)})}
// boca: anéis largos quase deitados
for(let i=0;i<30;i++){const q=R(.70,1);add({anel:1,h:q,L:R(1.1,2.3),f:R(0,TT),w:R(2,8)*(.5+q*.5),r:R(.80,1.08),l:R(.5,1),c:R(0,1)>.5?1:0,dy:R(-5,5)})}
for(let i=0;i<7;i++)add({anel:1,h:1,L:R(.7,1.5),f:R(0,TT),w:R(1,2.6),r:R(1.08,1.24),l:R(.6,.9),c:1,dy:R(-8,8)});
const G=Array.from({length:14},()=>({h:R(.05,.95),f:R(0,TT),r:R(1.15,1.6),w:R(1,2.6)}));
const mix=(a,b,k)=>a.map((v,i)=>v+(b[i]-v)*k),cor=l=>{const A=[24,84,92],B=[104,176,178],C=[206,242,238],D=[255,255,255];return l<.35?mix(A,B,l/.35):l<.7?mix(B,C,(l-.35)/.35):mix(C,D,(l-.7)/.3)};
for(let q=0;q<n;q++){const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');g.lineCap='round';const t=q/n,gi=t*TT/3,S=[];
 const eixo=h=>W/2+Math.sin(h*4.6+t*TT)*7*h*(1.25-h);
 for(const f of F){const N=26;let a=null;for(let i=0;i<=N;i++){const k=i/N,h=f.anel?f.h:f.h+f.L*k,an=f.anel?f.f+gi+f.L*k:f.f+gi+f.tw*(f.h*0+f.L*k)+f.h*12.5;if(h>1)break;const r=raio(h)*f.r,x=eixo(h)+Math.cos(an)*r,z=Math.sin(an),y=alt(h)+z*r*ps+(f.dy||0),w=f.w*Math.sin(Math.PI*Math.min(.98,Math.max(.03,k)))**.7*(f.anel?1:.45+.9*h);
  if(a){const li=f.l*(z>0?.50+.42*z:.16+.30*(1+z))+(-Math.cos(an))*.20;S.push({z:(z+a.z)/2,x0:a.x,y0:a.y,x1:x,y1:y,w:Math.max(.5,w),c:cor(Math.max(0,Math.min(1,li))),a:(f.c?.95:.80)*(z>0?1:.62)})}a={x,y,z}}}
 // miolo translúcido, para ter corpo
 g.save();const m=g.createLinearGradient(0,H,0,30);m.addColorStop(0,'rgba(96,168,172,.66)');m.addColorStop(.6,'rgba(70,142,148,.62)');m.addColorStop(1,'rgba(38,100,108,.62)');g.fillStyle=m;g.beginPath();for(let i=0;i<=40;i++){const h=i/40;g.lineTo(eixo(h)-raio(h)*.9,alt(h))}for(let i=40;i>=0;i--){const h=i/40;g.lineTo(eixo(h)+raio(h)*.9,alt(h))}g.fill();g.beginPath();g.ellipse(eixo(1),alt(1),raio(1)*.95,raio(1)*.95*ps,0,0,7);g.fill();g.restore();
 S.sort((a,b)=>a.z-b.z);for(const s of S){g.globalAlpha=s.a;g.strokeStyle=`rgb(${s.c.map(v=>v|0)})`;g.lineWidth=s.w;g.beginPath();g.moveTo(s.x0,s.y0);g.lineTo(s.x1,s.y1);g.stroke()}
 g.globalAlpha=1;for(const s of G)for(let j=0;j<3;j++){const an=s.f+gi+j*TT/3,r=raio(s.h)*s.r+6,x=eixo(s.h)+Math.cos(an)*r,y=alt(s.h)+Math.sin(an)*r*ps;g.fillStyle='rgba(225,248,245,.9)';g.beginPath();g.arc(x,y,s.w*.6,0,7);g.fill()}
 X.drawImage(c,q%4*W,(q/4|0)*H)}return o.toDataURL()});fs.writeFileSync('fv_tufao.png',Buffer.from(r.split(',')[1],'base64'));await b.close()})()
