# conferência das telas antes de qualquer atualização: bash vigia.sh 1 a 5 (cinco partes, cada uma em cerca de 1 minuto) e depois bash vigia.sh fim
cd /tmp/claude-0/s/806285010649/scratchpad; mkdir -p t46/b t46/a; O=/home/user/duelo; H=$(cat $O/index.html $O/regras.js $O/cena.js | sha256sum | cut -c1-64)
A='capa() mapa() perfil() ranking() cidadeJ() escolaJ() biblioJ() classeJ() bolsaJ() setsJ() cacasJ() criasJ() muralJ() lojaJ() chefeJ() reinoJ() bichoJ() reinosQ()'
case $1 in
1) (timeout 56 node vmenu.js 360x640 28 t46/b/g1 $A)& (timeout 56 node vmenu.js 390x780 28 t46/b/g2 $A)& (timeout 56 node vmenu.js 430x932 28 t46/b/g3 $A)& (timeout 56 node vmenu.js 360x640 7 t46/b/g4 'capa()' 'mapa()' 'classeJ()' 'reinosQ()' @ajustes 'livre()' @pvp 'ranking()' 'cacasJ()' 'criasJ()' 'bolsaJ()'; timeout 20 node vmenu.js 360x640 0 t46/b/g5 'capa()' 'mapa()')& wait;;
2) (timeout 56 node flu.js 360x640 25 r 44 xama)& (timeout 56 node flu.js 390x780 35 q 44 piromante)& (timeout 56 node flu.js 430x932 41 t 44 clerigo)& (timeout 56 node flu.js 360x740 5 v 44)& wait;;
3) (timeout 70 node so.js 390x780 celestial u)& (timeout 70 node so.js 360x640 abissal w)& (timeout 56 node flu.js 390x664 29 k 44 necromante)& (CL=bruxo timeout 60 node sobre.js 360x640 31 42)& wait;;
4) (F=0 S=58 timeout 62 node lic3.js 0 360x640|grep -v COB)& (F=1 S=50 timeout 56 node lic3.js 1 360x640|grep -v COB)& (S=50 timeout 56 node lic3.js 5 390x780|grep -v COB)& (F=1 S=50 timeout 56 node lic3.js 1 390x664|grep -v COB)& wait;;
5) (timeout 60 node esc2.js 360x640 x||echo FALHA extras)& (timeout 60 node esc2.js 390x780 1||echo FALHA prova1)& (timeout 60 node esc2.js 360x640 12||echo FALHA prova12)& wait;;
fim) n=0;for i in 1 2 3 4 5;do f=vigia_$i.txt;[ "$(head -1 $f 2>/dev/null)" = "$H" ]||{ echo "falta a parte $i nesta versão";n=1;};grep -E "DEFEITO|FALHA|ERRO|sobrepostos [1-9]" $f&&n=1;grep -q telas $f||n=1;done;[ $n = 0 ]&&echo $H>vigia.ok&&echo "LIMPO: $(cat vigia_?.txt|grep -oE 'telas [0-9]+'|awk '{s+=$2}END{print s}') telas conferidas"||{ echo "NÃO PASSOU";exit 1;};exit;;
esac 2>&1 | { echo $H; cat; } > vigia_$1.txt; grep -v "^\[" vigia_$1.txt | tail -n +2
