#!/bin/sh
# Rendert eine Status-HTML (1080x1920) zu JPG. Aufruf: vorlage/render.sh vorlage/status.html ausgabe.jpg
set -e
google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --window-size=1080,1920 \
  --virtual-time-budget=8000 --screenshot=/tmp/_status.png "file://$(realpath "$1")" >/dev/null 2>&1
python3 -c "from PIL import Image; Image.open('/tmp/_status.png').convert('RGB').save('$2', quality=88)"
