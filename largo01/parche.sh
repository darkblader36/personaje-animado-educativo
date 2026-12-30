# bash ../parche.sh seg_ini seg_fin : vuelve a pintar solo ese tramo
a=$(python3 -c "print(int($1*30))"); b=$(python3 -c "print(int($2*30))"); for k in 0 1 2 3; do node ../../largo01/render.js fr $((a+k)) 4 $b & done; wait
