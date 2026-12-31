const M0=require('/home/user/duelo/regras.js'),M=M0.jornada?M0:M0.Magos||M0;
for(let q=0;q<6;q++){const g={c:'fera',el:1,f:0,v:0,a:0,d:0,q},j=M.jornada({cr:{v:99,a:99,d:99,g:99,b:99},rac:999,moedas:9999,dom:[g]}),x=j.dom[0];const mx=M.maxG(x);let n=0;while(n<60){n++;const k=M.cheiaG(x)?1:0;if(M.nutre(j,x,'v',k,1,()=>.01)===null)break}
console.log(M.CLG[q],'nivel',M.nvG(x)+1,'forma',x.f,'vida',M.vidaG(x),'previsto',mx.nv+1,mx.vida,mx.dano+6,'q',x.q,'preço',M.precoG(x))}
