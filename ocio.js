// parado: um quadro a cada DT ms, só a cena do monstro
const fs=require('fs');let s=fs.readFileSync(__dirname+'/film.js','utf8').replace(/VA\(m\);return t/,'return t').replace("DT=40","DT=+(process.env.DT||240)").replace(/fl_\$\{m\}/g,'oc_${m}').replace("'fl_'+m","'oc_'+m");require('vm').runInThisContext('(function(require,process,__dirname){'+s+'})')(require,process,__dirname);
