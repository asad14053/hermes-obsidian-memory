---
type: acceptance-checklist
project: DeshChinta
run: 2026-11-29
updated_at: 2026-11-29T12:16:48Z
---

# Acceptance checklist — 29 November 2026

| Requirement | State | Evidence / remaining gap |
|---|---|---|
| Dossier fields | COMPLETE | Three topics; all 18 required headings are present for each topic in `editorial-dossier-reviewed.md`. |
| Source evidence and citations | COMPLETE | Task-local ledger; reviewed dossier and treatments pass `sources.py verify --evidence`; cited sources carry attached verbatim evidence. |
| Actual requested-model review | COMPLETE | GPT-5.6 sol via `openai-codex`, session `20261129_121336_401d42`, exit 0, one subscription-included API call, zero reviewer tools, substantive 8,938-byte stdout. |
| Review corrections and disposition | COMPLETE | Reviewed artifacts plus `review-disposition.md`; original drafts and raw review/input/stdout/stderr preserved. |
| Competitor metadata | COMPLETE | Correct channel identity; 30 unique initial-tab entries; both renderer forms supported; zero new IDs. |
| Competitor content | NOT_YET_DUE | No new video ID; prior latest-video content analysis remains current. Existing transcript authorship/completeness limits remain historical `PARTIAL`. |
| Ten total selected reels | COMPLETE | Exactly ten rows: 4 cyber + 3 wage + 3 tariff. |
| Storage verification | COMPLETE | Dossier, treatments, review, provenance, ledger, evidence, competitor captures/log, checklist, state and index pointers saved under canonical `DeshChinta`. |
| Final publication/legal/trade/rights review | REQUIRES_HUMAN_REVIEW | Same-day status refreshes, qualified legal/trade review, meaningful responses, rights clearance and timed narration remain gates. |

## Active gaps

### Cyber official text and post-consultation status
- **State:** PARTIAL
- **last_checked_at:** 2026-11-29T12:16:48Z
- **attempted routes:** ICT Division PDF direct download; web extraction; local PDF extraction; Amnesty; Daily Star; direct browser attempt.
- **concrete missing evidence:** safely machine-readable/visually audited official Bangla clauses and any post-consultation final draft or bill.
- **coverage anomaly:** one extractor response paired the official PDF URL with Amnesty content and another paired the Amnesty URL with the draft body; these captures were quarantined. The direct 805,901-byte official PDF was preserved.
- **release impact:** no clause-level graphic or definitive claim without visual Bangla legal review; identify the dated draft and secondary reporting.
- **next check trigger/date:** post-consultation text, bill publication, or next scheduled run.

### RMG wage Gazette and implementation
- **State:** PARTIAL
- **last_checked_at:** 2026-11-29T12:16:48Z
- **attempted routes:** Labour Ministry/Wage Board attributed reporting; TBS; Prothom Alo; Daily Star; official Gazette search; Labour Act section 140.
- **concrete missing evidence:** draft/final Gazette, pay-component table, objection record, first revised payrolls and verified incident/case records.
- **release impact:** process explainer is supportable; do not describe Tk17,000 as cash-in-hand or legally operative without the Gazette.
- **next check trigger/date:** draft/final Gazette, objection decision, or first revised payroll.

### USTR final action and Bangladesh submission
- **State:** NOT_YET_DUE
- **last_checked_at:** 2026-11-29T12:16:48Z
- **attempted routes:** USTR press release; Bangladesh-specific Federal Register pre-publication notice; full USTR Bangladesh report; Bangladesh government response reporting; CBP importer guidance.
- **concrete missing evidence:** final tariff action/rate/effective date, final exemptions, Bangladesh docket submission and measured economic incidence.
- **release impact:** describe only a determination and proposed action; preserve `up to`, `net of existing Section 301`, and product-level uncertainty.
- **next check trigger/date:** Bangladesh submission, 5 January comment deadline, 25 January hearing, or final action.

### Competitor full-channel and transcript completeness
- **State:** PARTIAL
- **last_checked_at:** 2026-11-29T12:16:48Z
- **attempted routes:** channel extraction; direct HTML with UA/timeout; both renderer parsers; prior helper/oEmbed/watch-page fallback for the unchanged latest video.
- **concrete missing evidence:** continuation-page coverage and audio-level validation of the prior watch-page transcript.
- **release impact:** no new content-level competitor claim this run; prior craft analysis only, no factual endorsement or frame-accurate cut.
- **next check trigger/date:** new video ID, accessible official captions or production-stage audiovisual review.

### Final release review
- **State:** REQUIRES_HUMAN_REVIEW
- **last_checked_at:** 2026-11-29T12:16:48Z
- **concrete missing evidence:** qualified cyber/constitutional, labour and trade review; source responses; visual rights; final timed narration.
- **release impact:** treatments are not recording-ready scripts; nothing was published.
- **next check trigger/date:** production approval for a specific treatment.
