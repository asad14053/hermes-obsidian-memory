import json
import re
import sqlite3
import subprocess
from datetime import datetime, timezone
from pathlib import Path

BASE = Path("/opt/data/obsidian-vault/DeshChinta/research/2026-12-13")
ROOT = Path("/opt/data/obsidian-vault/DeshChinta")
SOURCES = "/opt/data/skills/research/grounded-citations/scripts/sources.py"
required = [
    "editorial-dossier-draft.md",
    "editorial-dossier-reviewed.md",
    "script-treatments-draft.md",
    "script-treatments-reviewed.md",
    "review-input.txt",
    "review-stdout.txt",
    "review-stderr.txt",
    "review-exit-code.txt",
    "gpt-5.6-sol-review.md",
    "review-provenance.json",
    "review-disposition.md",
    "acceptance-checklist.md",
    "citation-ledger.json",
    "dossier-reviewed-ledger.json",
    "treatments-reviewed-ledger.json",
    "competitor/channel-metadata.json",
    "competitor/channel-html-capture.html",
    "competitor/retrieval-log.md",
    "competitor/xf_r0cuEpSo-watch-extract.md",
    "competitor/xf_r0cuEpSo-oembed.json",
    "competitor/xf_r0cuEpSo-helper-exit.txt",
    "competitor/xf_r0cuEpSo-caption-retrieval.json",
    "evidence/manifest.json",
]
files = {
    name: {
        "exists": (BASE / name).exists(),
        "bytes": (BASE / name).stat().st_size if (BASE / name).exists() else 0,
    }
    for name in required
}

dossier = (BASE / "editorial-dossier-reviewed.md").read_text(encoding="utf-8")
treatments = (BASE / "script-treatments-reviewed.md").read_text(encoding="utf-8")
fields = [
    "TOPIC", "WHAT HAPPENED", "WHAT IS CONFIRMED", "WHAT IS ALLEGED", "WHAT IS DISPUTED",
    "WHAT REMAINS UNKNOWN", "WHY IT MATTERS", "LEGAL / POLICY CONTEXT", "HISTORICAL CONTEXT",
    "PRIMARY SOURCES", "RELIABLE SECONDARY SOURCES", "QUESTIONS THAT REMAIN", "POSSIBLE VIDEO THESIS",
    "HOOK", "PUBLIC INTEREST", "VIRAL POTENTIAL", "EVIDENCE QUALITY", "ACTION",
]
field_counts = {field: len(re.findall(rf"^### {re.escape(field)}$", dossier, flags=re.M)) for field in fields}
reel_rows = re.findall(r"^\|\s*(\d+)\s*\|\s*(Ganges|NHRC|UP polls)\s*\|", treatments, flags=re.M)
reel_numbers = [int(number) for number, _ in reel_rows]
distribution = {key: sum(1 for _, parent in reel_rows if parent == key) for key in ["Ganges", "NHRC", "UP polls"]}

def verify(doc: Path, ledger: Path) -> dict:
    proc = subprocess.run(
        ["python3", SOURCES, "--ledger", str(ledger), "verify", str(doc), "--strict", "--evidence"],
        text=True,
        capture_output=True,
    )
    return {"exit_code": proc.returncode, "stdout": proc.stdout.strip(), "stderr": proc.stderr.strip()}

citation_verify = {
    "dossier": verify(BASE / "editorial-dossier-reviewed.md", BASE / "dossier-reviewed-ledger.json"),
    "treatments": verify(BASE / "script-treatments-reviewed.md", BASE / "treatments-reviewed-ledger.json"),
    "review_disposition": verify(BASE / "review-disposition.md", BASE / "review-disposition-ledger.json"),
    "competitor_log": verify(BASE / "competitor/retrieval-log.md", BASE / "competitor/retrieval-ledger.json"),
}
review_text = (BASE / "review-stdout.txt").read_text(encoding="utf-8")
review_words = len(review_text.split())
review_exit = (BASE / "review-exit-code.txt").read_text(encoding="utf-8").strip()
provenance = json.loads((BASE / "review-provenance.json").read_text(encoding="utf-8"))
conn = sqlite3.connect("/opt/data/state.db")
row = conn.execute(
    "SELECT id, model, billing_provider, billing_base_url, billing_mode, api_call_count, tool_call_count, "
    "input_tokens, output_tokens, reasoning_tokens, estimated_cost_usd, cost_status, end_reason FROM sessions WHERE id=?",
    (provenance["session_id"],),
).fetchone()
conn.close()
runtime = None if row is None else dict(zip(
    ["id", "model", "billing_provider", "billing_base_url", "billing_mode", "api_call_count", "tool_call_count",
     "input_tokens", "output_tokens", "reasoning_tokens", "estimated_cost_usd", "cost_status", "end_reason"],
    row,
))
competitor = json.loads((BASE / "competitor/channel-metadata.json").read_text(encoding="utf-8"))
prior = json.loads((ROOT / "research/2026-12-06/competitor/channel-metadata.json").read_text(encoding="utf-8"))
new_ids = sorted({video["video_id"] for video in competitor["videos"]} - {video["video_id"] for video in prior["videos"]})
watch_text = (BASE / "competitor/xf_r0cuEpSo-watch-extract.md").read_text(encoding="utf-8")
transcript = watch_text.split("## Transcript", 1)[1] if "## Transcript" in watch_text else ""
state = json.loads((ROOT / "watch-state.json").read_text(encoding="utf-8"))
index = (ROOT / "index.md").read_text(encoding="utf-8")
ledger = json.loads((BASE / "citation-ledger.json").read_text(encoding="utf-8"))
quoted = sum(bool(source.get("quotes")) for source in ledger["sources"])
checklist = (BASE / "acceptance-checklist.md").read_text(encoding="utf-8")
checks = {
    "all_required_files_exist": all(item["exists"] and item["bytes"] > 0 for item in files.values()),
    "dossier_topics_three": dossier.count("## Topic ") == 3,
    "all_field_counts_three": all(value == 3 for value in field_counts.values()),
    "treatments_three": len(re.findall(r"^## Treatment \d", treatments, flags=re.M)) == 3,
    "selected_reels_ten": len(reel_rows) == 10 and reel_numbers == list(range(1, 11)),
    "reel_distribution": distribution == {"Ganges": 4, "NHRC": 3, "UP polls": 3},
    "all_citation_verifications_zero": all(item["exit_code"] == 0 for item in citation_verify.values()),
    "review_exit_zero": review_exit == "0",
    "review_substantive": len(review_text.strip()) > 1000,
    "review_within_1200_words": review_words <= 1200,
    "runtime_session_found": runtime is not None,
    "runtime_model_matches": runtime is not None and runtime["model"] == "gpt-5.6-sol" and runtime["billing_provider"] == "openai-codex" and runtime["tool_call_count"] == 0 and runtime["api_call_count"] == 1,
    "runtime_subscription_included": runtime is not None and runtime["billing_mode"] == "subscription_included" and runtime["estimated_cost_usd"] == 0.0,
    "competitor_identity_and_count": competitor.get("channel_og_title") == "Enayet Chowdhury" and competitor.get("unique_count") == 30,
    "competitor_new_id_exact": new_ids == ["xf_r0cuEpSo"] and competitor["videos"][0]["video_id"] == "xf_r0cuEpSo",
    "competitor_transcript_substantive": len(transcript) == 14299,
    "state_current_paths": state.get("artifacts", {}).get("current_dossier") == str(BASE / "editorial-dossier-reviewed.md") and state.get("current_evaluation", {}).get("session_id") == provenance["session_id"],
    "state_global_cutoff_not_overclaimed": state.get("last_successful_global_cutoff") is None,
    "state_run_history_current": any(item.get("review_session") == provenance["session_id"] for item in state.get("run_history", [])),
    "index_updated": "2026-12-13/editorial-dossier-reviewed" in index and provenance["session_id"] in index,
    "checklist_states_present": all(label in checklist for label in ["COMPLETE", "PARTIAL", "NOT_FOUND_PUBLICLY", "NOT_YET_DUE", "REQUIRES_HUMAN_REVIEW"]),
    "quoted_sources_at_least_cited_max": quoted >= 16,
}
result = {
    "verified_at": datetime.now(timezone.utc).isoformat(),
    "files": files,
    "field_counts": field_counts,
    "citation_verify": citation_verify,
    "review": {"exit_code": review_exit, "stdout_bytes": (BASE / "review-stdout.txt").stat().st_size, "word_count": review_words, "within_1200": review_words <= 1200},
    "runtime_session": runtime,
    "competitor": {"unique_count": competitor.get("unique_count"), "latest_id": competitor["videos"][0]["video_id"], "new_ids": new_ids, "coverage": competitor.get("coverage"), "transcript_characters": len(transcript)},
    "state": {"last_run_completed_at": state.get("last_run_completed_at"), "run_status": state.get("run_status"), "global_cutoff": state.get("last_successful_global_cutoff"), "current_dossier": state.get("artifacts", {}).get("current_dossier"), "current_review_session": state.get("current_evaluation", {}).get("session_id")},
    "quoted_sources": quoted,
    "checks": checks,
    "complete": all(checks.values()),
}
(BASE / "final-verification.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"complete": result["complete"], "failed": [name for name, ok in checks.items() if not ok], "review_words": review_words, "reels": len(reel_rows), "distribution": distribution, "quoted_sources": quoted, "runtime": runtime}, ensure_ascii=False, indent=2))
raise SystemExit(0 if result["complete"] else 1)
