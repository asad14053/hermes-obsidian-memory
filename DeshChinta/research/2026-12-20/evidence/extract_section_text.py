import html
import re
from pathlib import Path

BASE = Path('/opt/data/obsidian-vault/DeshChinta/research/2026-12-20/evidence')
for name in ['wildlife_s18','bank_s15','bank_s19','bank_s20','bank_s42','bank_s43','bank_s44','deposit_s21']:
    raw=(BASE/f'{name}.html').read_bytes()
    if raw.count(b'\x00') > len(raw)//10:
        text=raw.decode('utf-16-be',errors='replace')
    else:
        text=raw.decode('utf-8',errors='replace')
    m=re.search(r'<div[^>]+id="sec-dec"[^>]*>(.*?)</div>',text,flags=re.I|re.S)
    if not m:
        raise RuntimeError(f'section body missing: {name}')
    body=re.sub(r'<br\s*/?>','\n',m.group(1),flags=re.I)
    body=re.sub(r'</p\s*>','\n',body,flags=re.I)
    body=re.sub(r'<[^>]+>','',body)
    body=html.unescape(body)
    body='\n'.join(re.sub(r'\s+',' ',x).strip() for x in body.splitlines() if x.strip())
    (BASE/f'{name}.txt').write_text(body+'\n',encoding='utf-8')
    print(name,len(body))
