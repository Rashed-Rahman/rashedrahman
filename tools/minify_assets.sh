#!/bin/sh
# Edit tools/assets/site.css and tools/assets/site.js, then run this to write the minified /site.css and /site.js.
# Needs: npm i -g csso-cli terser
set -e
cd "$(dirname "$0")/.."
csso tools/assets/site.css -o site.css
terser tools/assets/site.js -c -m -o site.js
echo "site.css $(wc -c < site.css) bytes, site.js $(wc -c < site.js) bytes"
