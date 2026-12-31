# pinta em lotes; no fim de cada um fecha o pintor (memória) e recorta
import json,subprocess as s,os
T={x['o'][:-4]:x for x in json.load(open('l4.json'))}
LO=[['mago1k'],['maga_ck','maga_fk','caj0'],['i_feiticeiro','i_druida','i_guardiao','i_arcanista'],['mago2k','mago3k','i_e0','i_e1','i_e2','i_e3'],['i_peca','i_selo','i_mina','i_p1','i_p2','i_primo','i_trans','i_refl','i_escudo'],['cajmercenario','cajveneno','cajperfurante','cajcacador','cajcritico'],['fundo1','fundo2','m00','m10','m20','m30'],['m01','m11','m21','m31'],['m02','m12','m22','m32']]
for i,l in enumerate(LO):
    json.dump([T[n] for n in l],open('lt.json','w'))
    s.run(['ve/bin/python','lote.py','lt.json'],stdout=open('lt.log','w'),stderr=s.STDOUT)
    ok=[n for n in l if os.path.exists(n+'.png')];ic=[n for n in ok if n.startswith(('i_','fundo'))];ct=[n[:-1] if n.endswith('k') else n for n in ok if n not in ic]
    if ic:s.run(['python3','icones.py',*ic])
    if ct:s.run(['ve/bin/python','corta.py',*ct])
    print('LOTE',i,ok,flush=True)
