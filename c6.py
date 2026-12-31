from clrun import P
import subprocess,os
for o in['','M.FCAJ.veneno=[15,21,27,34]']:
    r=subprocess.run(['node','dur4.js','1200','.7','1'],env={**os.environ,'NOVA':'1','DET':'1','RG':os.getcwd()+'/c6.js','OP':P+';'+o},capture_output=True,text=True,timeout=40);print(r.stdout[-900:],r.stderr[-200:])
