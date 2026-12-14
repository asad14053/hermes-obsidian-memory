import json
import re
from pathlib import Path

base = Path("/opt/data/obsidian-vault/DeshChinta/research/2026-12-13")
ledger = json.loads((base / "citation-ledger.json").read_text(encoding="utf-8"))
pairs = [
    ("editorial-dossier-draft.md", "dossier-ledger.json"),
    ("script-treatments-draft.md", "treatments-ledger.json"),
    ("competitor/retrieval-log.md", "competitor/retrieval-ledger.json"),
    ("editorial-dossier-reviewed.md", "dossier-reviewed-ledger.json"),
    ("script-treatments-reviewed.md", "treatments-reviewed-ledger.json"),
    ("review-disposition.md", "review-disposition-ledger.json"),
]
for doc_name, out_name in pairs:
    doc = base / doc_name
    if not doc.exists():
        continue
    text = doc.read_text(encoding="utf-8").split("## Sources", 1)[0]
    cited = {int(value) for value in re.findall(r"\[(\d+)\]", text)}
    filtered = {
        "version": ledger.get("version", 1),
        "sources": [source for source in ledger["sources"] if source["id"] in cited],
    }
    out = base / out_name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(filtered, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(doc_name, sorted(cited), len(filtered["sources"]))
