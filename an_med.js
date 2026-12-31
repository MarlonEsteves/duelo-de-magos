// o que acontece dentro do corpo do animal: node an_med.js segundos classeForçada armaForçada
const M=require(process.env.RJ||'/home/user/duelo/regras.js');console.log(Object.keys(M).filter(k=>/partida|joga|simula|rodada|duelo/i.test(k)).join());
