// cada cajado do jogador contra cada rival da história: node lug.js N lugar|x n_jogador
const fs=require('fs'),R='/home/user/duelo/regras.js',M=require(R);let s=fs.readFileSync('dur4.js','utf8');const a=s.indexOf('const N=+process.argv[2]');s=s.slice(0,a);
const N=+process.argv[2],K=process.argv[3]==='x'?null:+process.argv[3],nj=+(process.argv[4]||.7),NR=[0,.05,.25,.45,.6,1,.7,1,.85,1];
s=s.replace("trc(\"if(M.temMonstro(rod)){\"","trc('A.hv=[];B.hv=[];','A.hv=[];B.hv=[];PREP(A,B);');trc('v:[d(),d(),d()],gs','v:[dd(),dd(),dd()],gs');trc(\"if(M.temMonstro(rod)){\"").replace("'cai',s)","'cai','PREP','dd',s.replace('=>d()+(A.bon','=>M.rolaD()+(A.bon'))").replace("dragao,cai)","dragao,cai,PREP,dd)");
const PREP=(A,B)=>{M.lugar={};if(K!=null&&K%2===0)for(const X of[A,B])X.vida=X.max=M.VAL||200;M.poeLugar(K,A,B)},dd=()=>1+Math.floor(Math.random()*6);
if(process.env.L)Object.assign(M.LUGAR[K],JSON.parse(process.env.L));const mt=M.montaSo;M.montaSo=function(X,O,r){return X.ia?.so?!X.arma&&this.jun(X,X.ia.so)>=this.PECAS&&this.monta(X,X.ia.so):mt.call(this,X,O,r)};
process.argv[2]='0';process.argv[4]='1';process.env.NOVA='1';const luta=new Function('require','process','PREP','dd',s+';return m.exports')(require,process,PREP,dd);
const nr=process.env.NR?+process.env.NR:K==null?nj:NR[K],b=nr>.9?M.IAD:M.IA0,o=[];let rm=0;for(const c of M.CAJADOS){const x=luta(N,{...M.IA0,so:c},nj,b,nr);o.push([c,x[0]]);rm+=x[1]/8}
o.sort((p,q)=>q[1]-p[1]);console.log('lugar',K,'rodadas',rm.toFixed(1),'|',o.map(x=>x[0]+' '+x[1].toFixed(0)).join(', '),(process.uptime()|0)+'s')
