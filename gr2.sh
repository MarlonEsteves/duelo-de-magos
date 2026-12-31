# gr.sh "P HF AT" ... : 4 por vez
i=0; for c in "$@"; do set -- $c; (P=$1 HF=$2 AT=$3 T=g${R}$1_$2_$3_ bash cle.sh 3500 >g${R}$1_$2_$3.o 2>&1; echo "cobre $1 vida $2 ataque $3: $(grep -o 'necromante [0-9]*%([0-9]*)' g${R}$1_$2_$3.o) $(grep -h ESP g${R}$1_$2_$3_1.t)")& i=$((i+1)); [ $((i%4)) = 0 ] && wait; done; wait
