#!/bin/bash
# Official Blender 4.3.2 (has OIDN built in) + Intel OIDN 2.3.3 CLI + python libs. Cached in ~/tools.
set -e; T=~/tools; mkdir -p $T
[ -x $T/blender/blender ] || { curl -sL https://download.blender.org/release/Blender4.3/blender-4.3.2-linux-x64.tar.xz | tar -xJ -C $T && mv $T/blender-4.3.2-linux-x64 $T/blender; }
[ -x $T/oidn/bin/oidnDenoise ] || { curl -sL https://github.com/RenderKit/oidn/releases/download/v2.3.3/oidn-2.3.3.x86_64.linux.tar.gz | tar -xz -C $T && mv $T/oidn-2.3.3.x86_64.linux $T/oidn; }
pip install -q numpy pillow OpenEXR
sudo apt-get -qq update && sudo apt-get -qq install -y ffmpeg fonts-urw-base35 >/dev/null
echo "$T/blender" >> $GITHUB_PATH; nproc; $T/blender/blender --version | head -1
