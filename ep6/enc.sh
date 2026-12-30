ffmpeg -v error -y -framerate 30 -i fr/%04d.jpg -i mix.wav -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest mapo_cosquillas.mp4
