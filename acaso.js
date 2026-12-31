// mesma semente e mesmas decisões: o resultado não pode depender de sorteio algum além da procura, igual para todos
const f=require('fs').readFileSync('/home/user/padaria/motor.js','utf8');console.log('usos de rng:',f.match(/rng\([^)]*\)/g),'Math.random:',/Math\.random/.test(f));
