cd /tmp/claude-0/s/806285010649/scratchpad/arte
while kill -0 25013 2>/dev/null; do sleep 3; done
ve/bin/python corta.py apr_c apr_f > corta2.log 2>&1; echo pronto1 >> corta2.log
ve/bin/python lote.py l26.json > l26.log 2>&1
ve/bin/python corta.py mg1_c ma1_c mg1_f ma1_f mg3_c ma3_c mg3_f ma3_f >> corta2.log 2>&1; echo pronto2 >> corta2.log
