g(){ for ap in "" 1; do NM="$1${ap:+ (aprendiz)}|" C=$2 P="$3" AP=$ap E=controle SEG=17 NOVA=1 RG=$PWD/nov.js timeout 40 node durr.js 3500 1 1 2>&1 | grep -i "error" | head -2; done; }
