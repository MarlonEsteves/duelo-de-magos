cd /tmp/claude-0/s/806285010649/scratchpad
for lote in "2:m10:98:0 1:m02:102:0 0:m20:86:1" "3:m32:112:2 1:m01:92:1 1:m11:98:0" "2:m21:98:2 0:m31:88:1 1:m00:92:0" "1:m12:98:1 2:m22:102:0 1:m30:92:2"; do for a in $lote; do IFS=: read c m n l <<<$a; LU=$l CG=$c timeout 110 node film.js $m $n & done; wait; done; echo FIM
