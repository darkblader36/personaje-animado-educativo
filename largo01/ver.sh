# bash ../ver.sh t1 t2 ...  -> /tmp/v.jpg (hoja de cuadros)
rm -rf /tmp/v /tmp/v.jpg; node ../../largo01/render.js /tmp/v still "$@" && ffmpeg -v error -y -i /tmp/v/%04d.jpg -vf "scale=${A:-480}:-1,tile=${C:-4}x$(( ($#+${C:-4}-1)/${C:-4} ))" -frames:v 1 /tmp/v.jpg
