rm -rf st2; node ../render.js film st2 still "$@" && ffmpeg -v error -y -i st2/%04d.jpg -vf scale=360:-1,tile=8x$(( ($#+7)/8 )) -frames:v 1 st2.jpg
