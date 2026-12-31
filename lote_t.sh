P=3; run(){ while [ $(jobs -rp | wc -l) -ge ${P} ]; do wait -n; done; bash tt.sh "$@" & }
