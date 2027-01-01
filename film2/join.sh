#!/bin/bash
# join.sh SHOT FIRST LAST GLOW EXPOSURE : in-betweens, lens finish, one video, added to the film-out branch
set -e; S=$1; cd "$(dirname "$0")/.."
ls frames/*.png | wc -l; ENDS=1 python film2/between.py frames mid $2 $3 4; mkdir -p fin; ls mid/*.png | xargs -P4 -I{} sh -c "python film2/finish.py {} fin/\$(basename {}) $4 $5"
ffmpeg -loglevel error -y -r 60 -i fin/%04d.png -c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart $S.mp4; ls -la $S.mp4
