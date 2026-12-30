# bash ../render.sh  (desde pN): cuadros en fr/ con 4 procesos
n=$(python3 -c "import json;print(round(json.load(open('dur.json'))*30))"); rm -rf fr; mkdir fr
for k in 0 1 2 3; do node ../../largo01/render.js fr $k 4 $n & done; wait; ls fr | wc -l; echo "esperados $n"
