import json
import urllib.request
from pathlib import Path

base_url = "https://measles.dghs.gov.bd"
endpoints = {
    "temporal": "/api/reports/bulletin-temporal?outbreakId=measles-2026&to=2026-12-06",
    "daily": "/api/reports/summary?outbreakId=measles-2026&date=2026-12-06",
    "cumulative": "/api/reports/summary?outbreakId=measles-2026&to=2026-12-06",
    "district": "/api/reports/summary?outbreakId=measles-2026&date=2026-12-06&groupBy=district",
}
out_dir = Path("/opt/data/obsidian-vault/DeshChinta/research/2026-12-06/evidence")
summary = {}
for name, endpoint in endpoints.items():
    req = urllib.request.Request(base_url + endpoint, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=25) as response:
        body = response.read()
    data = json.loads(body)
    (out_dir / f"11-dghs-{name}.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    summary[name] = {"bytes": len(body), "keys": list(data) if isinstance(data, dict) else None}
print(json.dumps(summary, ensure_ascii=False, indent=2))
