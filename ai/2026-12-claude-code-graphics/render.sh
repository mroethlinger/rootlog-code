#!/bin/sh
# Usage: ./render.sh flow.en.mmd backup.png   (needs Node.js)
npx -y @mermaid-js/mermaid-cli -i "$1" -o "$2" -t dark -s 3 ${PUPPETEER_CONFIG:+-p "$PUPPETEER_CONFIG"}
