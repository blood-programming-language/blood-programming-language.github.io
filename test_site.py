from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import re,xml.etree.ElementTree as ET
root=Path(__file__).parent
class Page(HTMLParser):
 def __init__(self):super().__init__();self.h1=0;self.refs=[];self.canon=[];self.title=0
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='h1':self.h1+=1
  if tag=='title':self.title+=1
  if tag=='link' and d.get('rel')=='canonical':self.canon.append(d['href'])
  for key in ['href','src']:
   val=d.get(key,'')
   if val.startswith('/') and not val.startswith('//'):self.refs.append(urlsplit(val).path)
paths=list(root.glob('*.html'))
assert len(paths)==27, len(paths)
seen=set()
for p in paths:
 a=Page();a.feed(p.read_text());assert a.h1==a.title==len(a.canon)==1,p
 assert a.canon[0] not in seen,p;seen.add(a.canon[0])
 for ref in a.refs:
  target=root/ref.lstrip('/')
  if ref.endswith('/'):target/= 'index.html'
  assert target.is_file(),(p,ref)
sitemap=ET.parse(root/'sitemap.xml')
assert set(x.text for x in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc'))==seen
print(f'{len(paths)} pages: unique canonical, one H1, local links, sitemap verified')
