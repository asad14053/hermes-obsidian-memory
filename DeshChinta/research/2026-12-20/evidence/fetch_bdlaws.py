import html
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path
from datetime import datetime, timezone

OUT = Path('/opt/data/obsidian-vault/DeshChinta/research/2026-12-20/evidence')
URLS = {
    'bank_act': 'https://bdlaws.minlaw.gov.bd/act-1717.html',
    'wildlife_s18': 'https://bdlaws.minlaw.gov.bd/act-1715/section-58061.html',
}
result = {'checked_at': datetime.now(timezone.utc).isoformat(), 'items': {}}
for key, url in URLS.items():
    item = {'url': url}
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=25) as r:
            raw = r.read()
            item.update({'status': r.status, 'bytes': len(raw), 'final_url': r.geturl()})
        (OUT / f'{key}.html').write_bytes(raw)
        text = raw.decode('utf-8', errors='replace')
        clean = re.sub(r'<script\b[^>]*>.*?</script>', ' ', text, flags=re.I|re.S)
        clean = re.sub(r'<style\b[^>]*>.*?</style>', ' ', clean, flags=re.I|re.S)
        clean = re.sub(r'<[^>]+>', '\n', clean)
        clean = html.unescape(clean)
        clean = re.sub(r'\r', '', clean)
        clean = re.sub(r'\n[ \t]*\n+', '\n', clean)
        clean = '\n'.join(line.strip() for line in clean.splitlines() if line.strip())
        (OUT / f'{key}.txt').write_text(clean, encoding='utf-8')
        item['text_chars'] = len(clean)
        if key == 'bank_act':
            links=[]
            for href, label in re.findall(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', text, flags=re.I|re.S):
                label_clean = html.unescape(re.sub(r'<[^>]+>', ' ', label))
                label_clean = re.sub(r'\s+', ' ', label_clean).strip()
                if any(label_clean.startswith(f'{n}।') for n in (15,19,20,39,40,41,42,43,44,45,46,47,48)):
                    links.append({'label': label_clean, 'url': urllib.parse.urljoin(url, href)})
            item['selected_section_links'] = links
        item['ok'] = True
    except Exception as exc:
        item.update({'ok': False, 'error': f'{type(exc).__name__}: {exc}'})
    result['items'][key] = item
(OUT / 'bdlaws-fetch.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(result, ensure_ascii=False, indent=2))
