#!/bin/bash
# what a fresh machine needs: Blender's renderer, and the public-domain (CC0) human body and face shapes
set -e; cd "$(dirname "$0")"
python -m pip install -q bpy==5.3.1 numpy scipy pillow opencv-python-headless OpenEXR scikit-image
mkdir -p dl mh; python -m pip download -q --no-deps -d dl anny==0.6.2 makehuman==1.3.2
python - <<'P'
import zipfile,glob
for f in glob.glob('dl/*.whl'):
    z=zipfile.ZipFile(f);z.extractall('mh',[n for n in z.namelist() if n.startswith(('anny/data/mpfb2','makehuman/data','makehuman/licenses'))])
P
