import json
import urllib.request
from pathlib import Path
from datetime import datetime, timezone

OUT = Path('/opt/data/obsidian-vault/DeshChinta/research/2026-12-20/evidence')
urls = {
    'bank_s15': 'https://bdlaws.minlaw.gov.bd/act-1717/section-58139.html',
    'bank_s19': 'https://bdlaws.minlaw.gov.bd/act-1717/section-58144.html',
    'bank_s20': 'https://bdlaws.minlaw.gov.bd/act-1717/section-58145.html',
    'bank_s42': 'https://bdlaws.minlaw.gov.bd/act-1717/section-58167.html',
    'bank_s43': 'https://bdlaws.minlaw.gov.bd/act-1717/section-58168.html',
    'bank_s44': 'https://bdlaws.minlaw.gov.bd/act-1717/section-58169.html',
    'deposit_act': 'https://bdlaws.minlaw.gov.bd/act-1703.html',
    'deposit_s21': 'https://bdlaws.minlaw.gov.bd/act-1703/section-57816.html',
}
result = {'checked_at': datetime.now(timezone.utc).isoformat(), 'items': {}}
for key, url in urls.items():
    item = {'url': url}
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=25) as r:
            raw = r.read()
            item.update({'status': r.status, 'bytes': len(raw), 'final_url': r.geturl()})
        (OUT / f'{key}.html').write_bytes(raw)
        item['ok'] = True
    except Exception as exc:
        item.update({'ok': False, 'error': f'{type(exc).__name__}: {exc}'})
    result['items'][key] = item
(OUT / 'bank-sections-fetch.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(result, ensure_ascii=False, indent=2))
