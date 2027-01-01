// uso: node at_teste.js modo saida   (abre uma página só com o ateliê)
const{chromium}=require('playwright'),fs=require('fs'),http=require('http'),P='/home/user/duelo';
(async()=>{const s=http.createServer((q,r)=>{const f=P+decodeURIComponent(q.url.split('?')[0]);if(q.url==='/t')return r.end('<body style="margin:0;background:#5f5f5f"><script>'+fs.readFileSync('atelie_dados.js')+fs.readFileSync('atelie.js')+'</script>');fs.readFile(f,(e,d)=>{r.statusCode=e?404:200;r.end(d)})}).listen(0);
const b=await chromium.launch(),p=await b.newPage({viewport:{width:2200,height:1100}});p.on('pageerror',e=>console.log('ERRO',e.message));p.on('console',m=>console.log(m.text()));await p.goto(`http://localhost:${s.address().port}/t`);
await p.evaluate(async cod=>{const mostra=(c,h)=>{c.style.cssText='height:'+h+'px;vertical-align:top;margin:2px';document.body.append(c)};await(new Function('mostra','Ate','return(async()=>{'+cod+'})()'))(mostra,Ate)},fs.readFileSync(process.argv[2],'utf8'));
await p.screenshot({path:process.argv[3],fullPage:true});await b.close();s.close()})();
