#!/bin/sh
# -w : white balance from camera, may be missing
# -z : set timestamp as of raw-data, may be missing
# -c : stdout	; ppm
# -e : get thumbnail only
# -i -v : metainfo

# -a : auto-whitebalance
# -q 3: best quality

dcraw -c -a -q 3 "$1" | cjpeg -q 90 -progressive -optimize >"$1".jpg
#jhead
#maf j2j JEXT=ppm

