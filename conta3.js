// confere a regra nova por fora, com conta escrita à parte
const M=require('/home/user/duelo/regras.js');let n=0,er=0;const DOM=[.5,.5,.7,.9,1],B0=[0,0,3,5,8];
for(let v=1;v<7;v++)for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(const k of[0,3,9])for(const nv of[1,2,3,4])for(let mt=-1;mt<4;mt++)for(const df of[4,7])for(const cam of[null,'feiticeiro'])for(const oc of[null,'guardiao']){if(mt<0&&df>4)continue;const A=M.mago(),B=M.mago();A.atk[a]=k;A.nv[a]=nv;A.cam=cam;B.cam=oc;if(mt>=0)B.def[mt]=df;
let g=v+k+B0[nv]+(cam?2:0)-(oc?1:0);if(mt===a)g-=df;if(mt>=0&&a===(mt+3)%4)g+=Math.ceil(df*.5);g=Math.max(1,g);const vence=b===(a+1)%4,q=vence?g:Math.ceil(g*DOM[nv]-1e-9),r=M.choque1(v,a,b,A,B).ele;n++;if(r!==q&&er++<6)console.log({v,a,b,k,nv,mt,df,cam,oc},'jogo',r,'conta',q)}
console.log(n,'combinações,',er,'erradas');
{const A=M.mago(),B=M.mago();A.cam='druida';A.vida=5;const r=M.tira(A,30);console.log('segunda chance',A.vida,r,M.tira(A,30),A.vida);M.fimRodada(A);M.tira(A,30);console.log('depois',A.vida)}
