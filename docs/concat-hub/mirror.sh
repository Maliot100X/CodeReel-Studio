#!/bin/bash
# Mirror Concat Hub developer docs (https://concatapp.com/docs) as HTML + plain text.
cd "$(dirname "$0")"
curl -sL https://concatapp.com/docs -o index.html
grep -o 'href="/docs[^"#]*"' index.html | sed 's/href="//;s/"$//' | sort -u > pages.txt
mkdir -p html txt
while read p; do n=$(echo "$p" | sed 's#^/docs/*##;s#/#__#g'); n=${n:-index}
  curl -sL "https://concatapp.com$p" -o "html/$n.html"
  python3 - "html/$n.html" "txt/$n.txt" <<'PY'
import sys,re,html
s=open(sys.argv[1],encoding='utf-8',errors='ignore').read()
s=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>','',s)
m=re.search(r'(?s)<main.*?</main>',s); s=m.group(0) if m else s
s=re.sub(r'<(br|/p|/h\d|/li|/tr|/pre|/div)[^>]*>','\n',s); s=re.sub(r'<[^>]+>','',s)
s=html.unescape(s); s=re.sub(r'\n\s*\n+','\n\n',s)
open(sys.argv[2],'w').write(s.strip()+'\n')
PY
done < pages.txt
echo "pages: $(wc -l < pages.txt)"
