import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

url='https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=Us5dxhXc6j8&format=json'
out=Path('/opt/data/obsidian-vault/DeshChinta/research/2026-12-20/competitor/Us5dxhXc6j8-oembed.json')
result={'checked_at':datetime.now(timezone.utc).isoformat(),'url':url}
try:
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req,timeout=25) as r:
        raw=r.read(); result.update({'status':r.status,'bytes':len(raw),'final_url':r.geturl(),'data':json.loads(raw.decode('utf-8')),'ok':True})
except Exception as exc:
    result.update({'ok':False,'error':f'{type(exc).__name__}: {exc}'})
out.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
