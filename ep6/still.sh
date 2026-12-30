D=${OUT:-st}; rm -rf $D; node ../render.js film $D still "$@" && ffmpeg -v error -y -i $D/%04d.jpg -vf scale=360:-1,tile=8x$(( ($#+7)/8 )) -frames:v 1 $D.jpg
