n=$1; shift; timeout 85 "$@" > tt_$n.txt 2>&1; echo "== $n ($?)"; grep -i "erro\|desigu" tt_$n.txt | head -4 | cut -c1-300; tail -2 tt_$n.txt | cut -c1-330
