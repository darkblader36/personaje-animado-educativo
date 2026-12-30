# bash unir.sh  (desde largo01) une las 5 partes: video sin recomprimir y audio continuo
T=$(mktemp -d); for i in 1 2 3 4 5; do echo "file '$PWD/../entrega/largo01_parte$i.mp4'">>$T/v; echo "file '$PWD/p$i/mix.wav'">>$T/a; done
ffmpeg -v error -y -f concat -safe 0 -i $T/v -f concat -safe 0 -i $T/a -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart ../entrega/largo01_completo.mp4
