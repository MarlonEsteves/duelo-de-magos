// partida solo inteira com robô, para ver se o PVP não mexeu no resto
const s=require('fs').readFileSync('pv.js','utf8');const i=s.indexOf('const ph=async');eval(s.slice(0,i).replace("process.argv[4]","0").replace('[await cx.newPage(),await cx.newPage()]','[await cx.newPage()]')+require('fs').readFileSync('solof_corpo.js','utf8'))
