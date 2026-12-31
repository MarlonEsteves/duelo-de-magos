// mapa inteiro numa tela alta: node lon.js f saida
(async()=>{const{b,p}=await require('./baseI.js')(390,4800,{f:0});await p.evaluate(f=>EV(`H={f:${f},vl:${f>8?"['vter','var','vfog','vagu']":'[]'},fl:[],pe:[],nome:'T',j:null};mapa();0`),+process.argv[2]);await p.waitForTimeout(1500);await p.screenshot({path:process.argv[3]});await b.close()})()
