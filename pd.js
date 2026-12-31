const M0=require('/home/user/duelo/regras.js'),M=M0.jornada?M0:M0.Magos||M0;
for(const [a,n] of [['vampiro',1],['doma',1],['doma',15]])for(let i=0;i<3;i++){let s=0;for(let k=0;k<20000;k++){const X={arma:a,nl:n};if(Math.random()<M.chD(X,i))s++}console.log(a,n,i,(s/20000).toFixed(3))}
