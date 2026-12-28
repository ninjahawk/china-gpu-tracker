import sys,re,html
s=open(sys.argv[1],'rb').read()
m=re.search(rb'charset=["\']?([\w-]+)',s[:3000]); enc=(m.group(1).decode() if m else 'utf-8')
if enc.lower() in('gb2312','gbk'): enc='gb18030'
try: s=s.decode(enc,'replace')
except LookupError: s=s.decode('utf-8','replace')
s=re.sub(r'(?is)<(script|style|svg|head)\b.*?</\1>',' ',s)
s=re.sub(r'(?i)</(p|div|tr|li|h\d|table)>|<br[^>]*>','\n',s); s=re.sub(r'(?i)</t[dh]>',' | ',s)
s=html.unescape(re.sub(r'<[^>]+>','',s)); s=re.sub(r'[ \t\xa0]+',' ',s); print(re.sub(r'(\s*\n)+','\n',s))
