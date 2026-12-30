# uso: parche.sh inicio fin  -> vuelve a dibujar solo esos cuadros en fr/
for k in 0 1 2; do (rm -rf pz$k; L=$(python3 -c "print(*[i/30 for i in range($1+$k,$2,3)])"); node ../render.js film pz$k still $L; j=0; for i in $(seq $(($1+k)) 3 $(($2-1))); do mv pz$k/$(printf %04d $j).jpg fr/$(printf %04d $i).jpg; j=$((j+1)); done; rmdir pz$k) & done; wait
