#!/bin/sh
# comprueba enlaces externos: código HTTP por URL
cat tools/ext_links.txt | grep -v "wikimedia.org\|creativecommons.org" | xargs -P 12 -I{} sh -c 'c=$(curl -s -o /dev/null -L --max-time 25 -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36" -w "%{http_code}" "{}"); echo "$c {}"' > tools/ext_status.txt
