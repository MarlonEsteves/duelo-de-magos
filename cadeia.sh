while kill -0 29596 2>/dev/null; do sleep 2; done
cd arte; ve/bin/python corta.py mago18 mago19 mago20 mago21 mago22 mago23 mago24
ve/bin/python corta.py ins_dru ins_gua ins_fei ins_arc ins_pir ins_tem ins_cle
cd ..; for n in dru gua fei arc pir tem cle; do mv /home/user/duelo/arte/ins_$n.webp corte/$n.webp; mv /home/user/duelo/arte/ins_${n}m.webp corte/; done
python3 arte12.py r; python3 ensaio.py; echo CORTADO
