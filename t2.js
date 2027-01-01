const L=['apr','mg1','mago','mg3','ma1','maga','ma3'],V={capa:'#1f6b6a',cabelo:'#c9a24a',chapeu:'#2a2b36',botas:'#6b3a1e',cost:'faixa',fio:'#ffd663',b:{s:'lobo',c:'#e9eef2',f:'#1f3f8f',g:'#22202b',d:1,b:'#c9ced6'}};
for(const fo of['ponta','ondas'])for(const f of['_c','_f'])for(let i=0;i<7;i++)mostra(await Ate.figura(L[i]+f,{...V,forma:fo}),540)
