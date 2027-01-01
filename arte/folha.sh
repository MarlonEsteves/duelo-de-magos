# folha.sh tempos colunas : quadros soltos lado a lado
rm -rf qt; mkdir qt; L=$(python3 -c "import sys;print(','.join(f'{(round(float(x)*60)+.5)/60:.4f}' for x in '$1'.split(',')))")
sed "s#qf/#qt/#g" filme4.py > filme4t.py
for i in 0 1 2 3;do ve/bin/python filme4t.py $i 4 $L & done; wait
ffmpeg -v error -y -pattern_type glob -i 'qt/*.jpg' -vf "scale=480:-1,tile=$2" -frames:v 1 ../rasc.png
