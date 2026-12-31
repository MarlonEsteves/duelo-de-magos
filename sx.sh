# sx.sh arquivo OP...: mede xamã em 4 processos
. ./g.sh; : > an_out.jsonl; rm -f pel_out.jsonl pel_ct.jsonl
P="$1;eval(require('fs').readFileSync('pel.js','utf8'))"
for i in 1 2 3; do OP="$P" g n$i cam:xama 24 & done; (export CT=1 PO=pel_ct.jsonl; OP="$P" g counter cam:xama 24) & wait
python3 lr.py | cut -c1-40; python3 lp.py | grep an; echo sempre no elemento que ganha; python3 lp.py pel_ct.jsonl | grep an
