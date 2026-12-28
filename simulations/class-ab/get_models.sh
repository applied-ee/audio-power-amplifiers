#!/bin/sh
# Download the device models from onsemi. They are copyrighted by their owners,
# so they are kept out of the repository (see .gitignore).
cd "$(dirname "$0")/models" || exit 1
for p in ksc1845 ksa992 mmbta42lt1 mmbta92 mje340 mje15032 mje15033 mjl3281a mjl1302a; do
    curl -sfL --compressed -A "Mozilla/5.0" -o "$p.lib" "https://www.onsemi.com/pub/collateral/$p.lib" &&
        grep -qi "\.model" "$p.lib" && echo "$p ok" || echo "$p FAILED"
done
