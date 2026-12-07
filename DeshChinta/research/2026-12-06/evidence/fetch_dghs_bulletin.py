import re
import urllib.request
from pathlib import Path

url = "https://measles.dghs.gov.bd/bulletin"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=25) as response:
    body = response.read()
text = body.decode("utf-8", errors="replace")
out = Path("/opt/data/obsidian-vault/DeshChinta/research/2026-12-06/evidence/11-dghs-measles-bulletin.html")
out.write_bytes(body)
print({"bytes": len(body), "contains_1422": "১৪২২" in text or "1422" in text, "contains_273286": "২৭৩২৮৬" in text or "273286" in text})
for needle in ["১৪২২", "1422", "২৭৩২৮৬", "273286", "__NEXT_DATA__"]:
    pos = text.find(needle)
    if pos >= 0:
        print(needle, text[max(0, pos-300):pos+500])
