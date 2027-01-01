for i in 0 1 2 3;do BOLA=1 ve/bin/python filme4.py $i 4 & done; wait
L=$(python3 -c "print(','.join(f'{(k+.5)/60:.5f}' for a,b in((70,190),(265,368),(397,488),(535,655)) for k in range(a,b)))")
for i in 0 1 2 3;do BOLA=0 ve/bin/python filme4c.py $i 4 $L & done; wait
cp -n qf/*.jpg qc/; echo pronto
