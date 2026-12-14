import json
from pathlib import Path

root = Path("/opt/data/obsidian-vault/DeshChinta")
base = root / "research/2026-12-13"
path = root / "watch-state.json"
state = json.loads(path.read_text(encoding="utf-8"))
now = "2026-12-13T12:23:00+00:00"
state["last_run_completed_at"] = now
state["run_status"] = "complete_with_external_evidence_gaps"
state["last_successful_global_cutoff"] = None
state["global_cutoff_note"] = (
    "No complete source-stream cutoff established; relevance-ranked multilingual search is not exhaustive. "
    "Ganges successor/interim instruments, NHRC written court/appointment records and UP circular clause-level OCR remain partial; per-event cutoffs only."
)
state["next_scan_overlap_days"] = 7

for event in state.get("events", []):
    event["reported_this_run"] = False

new_events = [
    {
        "id": "bd-2026-12-12-ganges-treaty-term-end-no-renewal",
        "event_date": "2026-12-12",
        "latest_report_date": "2026-12-13",
        "category": ["international relations", "public policy", "economy", "environment"],
        "source_ids": [138, 139, 211, 226, 233, 241, 249],
        "source_ledger": str(base / "citation-ledger.json"),
        "decision": "MAKE treaty-expiry and operating-rule explainer after same-day diplomatic/legal refresh",
        "evidence": "HIGH for treaty text and public positions; MEDIUM for current bargaining and interim operating basis",
        "public_interest": 10,
        "reported_this_run": True,
        "update": "Thirty-year treaty endpoint reached without a publicly recovered signed successor; 11/12 December legal clock and any interim arrangement remain unresolved."
    },
    {
        "id": "bd-2026-12-08-nhrc-section19-hc-rule-backlog",
        "event_date": "2026-12-08",
        "latest_report_date": "2026-12-12",
        "category": ["law", "governance", "institutions", "civil rights"],
        "source_ids": [12, 17, 35, 155],
        "source_ledger": str(base / "citation-ledger.json"),
        "decision": "MAKE statute-plus-backlog explainer after court and appointment refresh",
        "evidence": "HIGH for statute and reported High Court rule; MEDIUM-HIGH for operational backlog",
        "public_interest": 10,
        "reported_this_run": True
    },
    {
        "id": "bd-2026-12-10-up-election-phase1-schedule",
        "event_date": "2026-12-10",
        "latest_report_date": "2026-12-10",
        "category": ["elections", "governance", "institutions", "civil rights"],
        "source_ids": [53, 73, 113, 158, 164],
        "source_ledger": str(base / "citation-ledger.json"),
        "decision": "MAKE voter-rulebook explainer after visual circular audit and EC eligibility refresh",
        "evidence": "HIGH for schedule; MEDIUM for eligibility/security implementation",
        "public_interest": 9,
        "reported_this_run": True,
        "update": "Formal first-phase schedule covers 1,035 UPs in 127 upazilas across 63 districts with voting on 21 January."
    }
]
by_id = {event["id"]: event for event in state.get("events", [])}
for event in new_events:
    if event["id"] in by_id:
        by_id[event["id"]].update(event)
    else:
        state.setdefault("events", []).append(event)

coverage = state.setdefault("source_coverage", {})
coverage.update({
    "Ganges_Treaty_12Dec2026": {
        "status": "PARTIAL",
        "checked_at": now,
        "event_cutoff": "2026-12-13",
        "complete_stream_cutoff": None,
        "attempted_routes": ["Bangladesh JRC official page and treaty PDF", "India MEA briefing and parliamentary answer", "Bangladesh minister interviews", "The Daily Star", "The Hindu/PTI", "Bangladesh/India ministry domain search"],
        "missing": "Authenticated signed successor/interim protocol, current joint-flow operating order, full negotiating texts and official legal position on the exact expiry clock.",
        "release_impact": "Bounded treaty-process explainer only; no claim that water stopped, a new obligation was breached or arbitration began.",
        "next_trigger": "Any signed instrument, JRC meeting/output, January dry-season operating notice or same-day pre-publication refresh."
    },
    "NHRC_Section19_8Dec2026": {
        "status": "PARTIAL",
        "checked_at": now,
        "event_cutoff": "2026-12-12",
        "complete_stream_cutoff": None,
        "attempted_routes": ["Official Laws of Bangladesh section 19", "Supreme Court domain search", "The Daily Star court report", "Dhaka Tribune backlog report", "bdnews24 law-minister statement", "NHRC roster and complaint pages"],
        "missing": "High Court written order/docket, government affidavit, authenticated live complaint export, appointment shortlist and gazette.",
        "release_impact": "Report a rule, not invalidation; do not assign case categories to the 1,596 backlog or say vacancy alone caused every delay.",
        "next_trigger": "Written order, government response, commissioner appointment, official complaint dashboard or publication-day refresh."
    },
    "UP_Election_Phase1_10Dec2026": {
        "status": "PARTIAL",
        "checked_at": now,
        "event_cutoff": "2026-12-10",
        "complete_stream_cutoff": None,
        "attempted_routes": ["EC Union Parishad page", "EC Circular No. 63 PDF", "BSS briefing", "Prothom Alo", "TBS party/EC dialogue reports"],
        "missing": "Human visual/OCR audit of circular and annex; binding eligibility interpretation; final security/observer orders; candidate, appeal and result records.",
        "release_impact": "Calendar explainer only after circular audit; no candidate disqualification, influence or security outcome stated as fact.",
        "next_trigger": "Before 24 December nomination deadline, after scrutiny/appeals, or when EC issues eligibility/security orders.",
        "future_process_state": "NOT_YET_DUE"
    },
    "competitor": {
        "status": "PARTIAL_NEW_CONTENT_RECOVERED",
        "unique_entries": 30,
        "pagination": "first_tab_only_no_continuation_requested",
        "exact_latest_upload_date_verified": True,
        "latest_video_id": "xf_r0cuEpSo",
        "new_video_since_prior_run": True,
        "new_video_ids": ["xf_r0cuEpSo"],
        "helper_status": "BLOCKED_ACCESS cloud-IP block after dependency-enabled retry",
        "watch_page_status": "substantial 14,299-character transcript section recovered; no trustworthy timestamps or audiovisual validation",
        "current_retrieval_log": str(base / "competitor/retrieval-log.md"),
        "checked_at": now,
        "complete_stream_cutoff": None
    }
})

state["deduplication"] = (
    "Selected one treaty endpoint/renewal event, one NHRC statute-plus-capacity event and one material update from UP roadmap to formal first-phase schedule. "
    "Measles and CHT remain continuing files; no outcome was invented for pending protocol or captive negotiations."
)
artifacts = state.setdefault("artifacts", {})
artifacts.update({
    "current_dossier": str(base / "editorial-dossier-reviewed.md"),
    "current_script_treatments": str(base / "script-treatments-reviewed.md"),
    "current_review": str(base / "gpt-5.6-sol-review.md"),
    "current_review_provenance": str(base / "review-provenance.json"),
    "current_acceptance_checklist": str(base / "acceptance-checklist.md"),
    "current_ledger": str(base / "citation-ledger.json"),
    "current_evidence_dir": str(base / "evidence"),
    "current_competitor_metadata": str(base / "competitor/channel-metadata.json"),
    "current_competitor_content": str(base / "competitor/retrieval-log.md")
})
state["current_evaluation"] = {
    "status": "COMPLETE",
    "requested": "gpt-5.6-sol",
    "actual_model_verified": "gpt-5.6-sol",
    "provider": "openai-codex",
    "session_id": "20261213_121758_d58ab3",
    "exit_code": 0,
    "api_call_count": 1,
    "tool_call_count": 0,
    "billing_mode": "subscription_included",
    "estimated_cost_usd": 0.0,
    "review_artifact": str(base / "gpt-5.6-sol-review.md"),
    "reviewed_dossier": str(base / "editorial-dossier-reviewed.md"),
    "reviewed_revision": str(base / "script-treatments-reviewed.md"),
    "reviewed_at": now,
    "scope": "Independent desk review of supplied documents; no fresh source authentication or qualified legal/hydrology review"
}
state["acceptance_checklist_current"] = {
    "dossier_fields": {"status": "COMPLETE", "topics": 3, "required_field_counts": 18},
    "source_evidence_citations": {"status": "COMPLETE", "dossier_verify_exit": 0, "treatments_verify_exit": 0, "evidence_gate": True, "cited_sources_with_quotes": 16},
    "requested_evaluation": {"status": "COMPLETE", "session_id": "20261213_121758_d58ab3", "verified_model": "gpt-5.6-sol", "exit_code": 0},
    "competitor_metadata": {"status": "COMPLETE", "unique_entries": 30, "coverage": "initial tab only", "new_entries": 1},
    "competitor_full_channel": {"status": "PARTIAL", "missing": "continuation-page coverage"},
    "competitor_content": {"status": "PARTIAL", "new_content_retrieved": True, "transcript_characters": 14299, "missing": "official helper access, trustworthy timestamps and audiovisual validation"},
    "ten_total_selected_reels": {"status": "COMPLETE", "total": 10, "distribution": {"ganges": 4, "nhrc": 3, "up_elections": 3}},
    "storage_verification": {"status": "COMPLETE", "artifact": str(base / "acceptance-checklist.md")},
    "final_release_review": {"status": "REQUIRES_HUMAN_REVIEW", "missing": "same-day status refreshes, qualified water/constitutional/election-law and hydrology review, responses, rights clearance and timed narration"},
    "ganges_successor_and_operations": {"status": "PARTIAL", "missing": "signed successor/interim instrument and current operating basis", "release_impact": "bounded process framing only"},
    "nhrc_order_appointments_backlog": {"status": "PARTIAL", "missing": "written order, appointments and official complaint export", "release_impact": "rule/backlog framing only"},
    "up_circular_and_future_outcomes": {"status": "PARTIAL", "missing": "visual circular audit and written eligibility/security rules", "future_outcomes": "NOT_YET_DUE", "release_impact": "calendar/rulebook framing only"}
}
run = {
    "completed_at": now,
    "status": "complete_with_external_evidence_gaps",
    "topics": [event["id"] for event in new_events],
    "dossier": str(base / "editorial-dossier-reviewed.md"),
    "treatments": str(base / "script-treatments-reviewed.md"),
    "review_session": "20261213_121758_d58ab3"
}
history = state.setdefault("run_history", [])
if not any(item.get("completed_at", "").startswith("2026-12-13") for item in history):
    history.append(run)
else:
    for item in history:
        if item.get("completed_at", "").startswith("2026-12-13"):
            item.update(run)

path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"last_run_completed_at": state["last_run_completed_at"], "events": len(state["events"]), "history": len(history), "current_review_session": state["current_evaluation"]["session_id"]}, ensure_ascii=False))
