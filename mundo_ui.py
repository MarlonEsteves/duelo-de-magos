F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:100]);t=t.replace(a,b)
r("if(!db||!us)return;const id=await us.id();if(!id)return;","if(!db||!us)return contaLocal();const id=await us.id();if(!id)return contaLocal();")
r("CONTA={id,db};","CONTA={id,db:bdM(db)};")
r("recI=true;const{db,id}=CONTA,ge=GER;let mudou=false;try{","recI=true;await avancaM();const{db,id}=CONTA,ge=GER;let mudou=false;try{")
r("if(app.querySelector('.reinoj'))reinoJ(1)","if(app.querySelector('.reinoj [data-a=\"bicho\"]'))reinoJ(1)")
r(" let ds;try{ds=(await CONTA.db.collection('rank')"," await avancaM();if(!ok())return;let ds;try{ds=(await CONTA.db.collection('rank')")
r("li.querySelector('b').textContent=x.nome;L.append(li)});","li.querySelector('b').textContent=x.nome;if(ehSim(x.id))li.querySelector('b').insertAdjacentHTML('beforeend','<u class=\"simt\">simulado</u>');L.append(li)});")
r("app.querySelector('h2').textContent=x.nome;\n","app.querySelector('h2').textContent=x.nome;if(ehSim(x.id)){const s=MU.s[x.id],q=document.createElement('p');q.className='simu';q.innerHTML='<u class=\"simt\">simulado</u> ';q.append(`${cap(s.u[0])}, ${haM(s.u[1])}.`);app.querySelector('h2').after(q)}\n")
i=t.rindex("capa();\nwindow.claude?.hot");t=t[:i]+open('/tmp/claude-0/s/806285010649/scratchpad/mundo.js').read()+"abreMu();\n"+t[i:]
i=t.rindex('</style>');t=t[:i]+'''.simt{text-decoration:none;font:600 12px/1 Barlow,sans-serif;color:#cfe0dc;background:#ffffff1f;border-radius:6px;padding:2px 6px 3px;margin-left:6px;vertical-align:2px;white-space:nowrap}.simu{margin:-4px 0 10px;text-align:center;font-size:15px}.simu .simt{margin:0 4px 0 0}'''+t[i:]
r("VERP=27","VERP=28");open(F,'w').write(t)
