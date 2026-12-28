#!/bin/bash
# get.sh <url> [name]  fetch politely, log it, store text extract. Prints path of the text.
cd "$(dirname "$0")/.." || exit 1
u=$1; n=${2:-$(echo -n "$u"|sha1sum|cut -c1-12)}; f=raw/$n
c=$(curl -sSL --compressed --max-time 60 --max-filesize 40000000 -A "Mozilla/5.0 (X11; Linux x86_64) research" -o "$f" -w '%{http_code}' "$u" 2>raw/err)
h=$(sha256sum "$f" 2>/dev/null|cut -c1-16)
echo "$(date '+%F %T')	$c	$h	$n	$u" >> SOURCES-OPENED.log
t=$(file -b --mime-type "$f" 2>/dev/null)
case $t in application/pdf) pdftotext -layout "$f" extracts/$n.txt;; text/html|application/xhtml*) python3 -I src/h2t.py "$f" > extracts/$n.txt;; *) cp "$f" extracts/$n.txt;; esac
echo "$c $t $(wc -c <extracts/$n.txt) extracts/$n.txt"; sleep 1
