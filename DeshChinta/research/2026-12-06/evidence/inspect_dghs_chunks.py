import re
import urllib.request
from pathlib import Path

base = Path("/opt/data/obsidian-vault/DeshChinta/research/2026-12-06/evidence")
text = (base / "11-dghs-measles-bulletin.html").read_text(encoding="utf-8", errors="replace")
srcs = re.findall(r'<script[^>]+src="([^"]+)"', text)
print("scripts", len(srcs))
for i, src in enumerate(srcs):
    url = "https://measles.dghs.gov.bd" + src if src.startswith("/") else src
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=25) as response:
            body = response.read()
        chunk = body.decode("utf-8", errors="replace")
        (base / f"dghs-chunk-{i:02d}.js").write_bytes(body)
        hits = sorted(set(re.findall(r'["\']((?:/api/|https?://)[^"\']+)', chunk)))
        if hits or "bulletin" in chunk.lower() or "measles" in chunk.lower():
            print(i, src, len(body), hits[:20])
    except Exception as exc:
        print("ERR", i, src, type(exc).__name__, str(exc))
