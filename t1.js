const L=['apr','mg1','mago','mg3','ma1','maga','ma3'],Q=[
{capa:'#1e2f6b',cabelo:'#6b3a1e',chapeu:'#2a2b36',botas:'#6b3a1e',cost:'corda',fio:'#ffd663',des:'arabesco',dcor:'tom',b:{s:'leao',c:'#ffd663',f:'#2f6b3a',b:'#b9743f'}},
{capa:'#22202b',cabelo:'#e6e6e6',chapeu:'#22202b',botas:'#2b2b33',cost:'faixa',fio:'#e8862e',des:'chamas',dcor:'#e8862e',b:{s:'dragao',c:'#ff8a3c',f:'#22202b',b:'#8d8f98',o:1}},
{capa:'#1f4f33',cabelo:'#d9a441',chapeu:'#1f4f33',botas:'#4a2f1c',cost:'corda',fio:'#ffd663',des:'galhos',dcor:'#ffd663',b:{s:'cervo',c:'#ffd663',f:'#22301f',b:'#b9743f'}},
{capa:'#7c1f26',cabelo:'#6b2f1a',chapeu:'#22202b',botas:'#2b2b33',cost:'folha',fio:'#ffd663',des:'arabesco',dcor:'#ffd663',b:{s:'grifo',c:'#ffd663',f:'#22202b',g:'#7c1f26',d:2,b:'#e0b04a'}}];
for(const f of['_c','_f'])for(let i=0;i<7;i++){const t=performance.now(),c=await Ate.figura(L[i]+f,Q[i%4]);console.log(L[i]+f,c.width+'x'+c.height,Math.round(performance.now()-t)+'ms');mostra(c,540)}
