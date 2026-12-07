import urllib.request
from pathlib import Path
from pypdf import PdfReader

base = Path('/opt/data/obsidian-vault/DeshChinta/research/2026-11-29/evidence')
items = {
    '05-ustr-frn-full': 'https://ustr.gov/sites/default/files/files/Press/Releases/2026/Bangladesh%20FRN.pdf',
    '06-ustr-report-full': 'https://ustr.gov/sites/default/files/files/Press/Releases/2026/Bangladesh%20Report.pdf',
}
for slug, url in items.items():
    pdf = base / f'{slug}.pdf'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=45) as r:
        body = r.read()
    pdf.write_bytes(body)
    reader = PdfReader(str(pdf))
    text = '\n\n'.join((page.extract_text() or '') for page in reader.pages)
    (base / f'{slug}.txt').write_text(text, encoding='utf-8')
    print(slug, len(body), len(reader.pages), len(text))
