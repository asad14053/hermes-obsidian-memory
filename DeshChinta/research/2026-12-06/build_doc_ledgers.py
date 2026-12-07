import json
import re
from pathlib import Path

base = Path("/opt/data/obsidian-vault/DeshChinta/research/2026-12-06")
ledger = json.loads((base / "citation-ledger.json").read_text(encoding="utf-8"))
for doc_name, out_name in [
    ("editorial-dossier-draft.md", "dossier-ledger.json"),
    ("script-treatments-draft.md", "treatments-ledger.json"),
    ("editorial-dossier-reviewed.md", "dossier-reviewed-ledger.json"),
    ("script-treatments-reviewed.md", "treatments-reviewed-ledger.json"),
]:
    text = (base / doc_name).read_text(encoding="utf-8").split("## Sources", 1)[0]
    cited = {int(value) for value in re.findall(r"\[(\d+)\]", text)}
    filtered = {"version": ledger.get("version", 1), "sources": [source for source in ledger["sources"] if source["id"] in cited]}
    (base / out_name).write_text(json.dumps(filtered, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(doc_name, sorted(cited), len(filtered["sources"]))
