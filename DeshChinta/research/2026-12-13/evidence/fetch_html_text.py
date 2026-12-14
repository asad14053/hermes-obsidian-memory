import argparse
import html
import re
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts=[]
        self.skip=0
    def handle_starttag(self, tag, attrs):
        if tag in {"script","style","svg","noscript"}: self.skip += 1
        elif tag in {"p","div","section","article","h1","h2","h3","h4","li","br","tr","td","th"}: self.parts.append("\n")
    def handle_endtag(self, tag):
        if tag in {"script","style","svg","noscript"} and self.skip: self.skip -= 1
        elif tag in {"p","div","section","article","h1","h2","h3","h4","li","tr"}: self.parts.append("\n")
    def handle_data(self, data):
        if not self.skip: self.parts.append(data)

ap=argparse.ArgumentParser()
ap.add_argument("url")
ap.add_argument("out")
args=ap.parse_args()
req=urllib.request.Request(args.url,headers={"User-Agent":"Mozilla/5.0"})
with urllib.request.urlopen(req,timeout=25) as r:
    raw=r.read(); ctype=r.headers.get_content_charset(); final=r.geturl(); status=r.status
text=raw.decode(ctype or "utf-8",errors="replace")
p=TextExtractor(); p.feed(text)
clean=html.unescape("".join(p.parts))
clean=re.sub(r"[ \t]+"," ",clean)
clean=re.sub(r"\n\s*\n+","\n\n",clean).strip()+"\n"
out=Path(args.out); out.write_text(clean,encoding="utf-8")
out.with_suffix(out.suffix+".html").write_bytes(raw)
print({"status":status,"final_url":final,"bytes":len(raw),"text_chars":len(clean),"out":str(out),"start":clean[:300]})
