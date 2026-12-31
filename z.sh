CB="M.CAMR={3:'druida',7:'guardiao',11:'feiticeiro',15:'arcanista',19:'feiticeiro'};const rj=M.rivalJ;M.rivalJ=function(p,...r){const o=this.NVF[p];this.NVF[p]+=(MA[p]||0);const X=rj.call(this,p,...r);this.NVF[p]=o;return X};"
sed "s/const NR={1:0,3:.05,5:.25,7:.45/const NR={1:0,3:$2,5:.25,7:$3/" jorc.js > jz_$1.js; P="$CB$4" timeout 45 node jz_$1.js 120 .7 > z_$1.txt 2>&1
