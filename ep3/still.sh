rm -rf st; node ../render.js film st still "$@" && ffmpeg -v error -y -i st/%04d.jpg -vf scale=360:-1,tile=8x$(( ($#+7)/8 )) -frames:v 1 st.jpg
