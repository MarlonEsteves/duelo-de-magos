g(){ NM="$1 " E=$2 SEG=${3:-20} NOVA=1 RG=$PWD/an.js OP="$OP" timeout 60 node durr.js 9000 1 1 2>&1 | grep -i "err\|throw" ; }
# contra aprendiz: o outro lado nunca tem classe
ap(){ OP="const pc=M.podeCam;M.podeCam=function(X){return X.tr?pc.call(this,X):false}" g ap cam:$1 18; }
