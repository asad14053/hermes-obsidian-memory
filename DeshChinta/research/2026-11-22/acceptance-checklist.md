---
type: acceptance-checklist
project: DeshChinta
run: 2026-11-22
updated_at: 2026-11-22T12:15:46Z
---

# Acceptance checklist — 22 November 2026

| Requirement | State | Evidence / remaining gap |
|---|---|---|
| Dossier fields | COMPLETE | Three topics; all 18 required headings occur exactly three times in `editorial-dossier-reviewed.md`. |
| Source evidence and citations | COMPLETE | Task-local ledger; both reviewed artifacts pass `sources.py verify --evidence`; 14 cited sources carry verbatim evidence. |
| Actual requested-model review | COMPLETE | GPT-5.6 sol via `openai-codex`, session `20261122_121331_ee9eb9`, exit 0, one subscription-included API call, zero reviewer tool calls, substantive 8,295-byte stdout. |
| Review corrections and disposition | COMPLETE | Revised artifacts plus `review-disposition.md`; original drafts and raw review preserved. |
| Competitor metadata | COMPLETE | Correct channel identity; 30 unique initial-tab entries; both renderer forms supported; one new video ID. |
| Competitor content | PARTIAL | Helper was cloud-IP blocked; distinct watch-page route recovered 19,916 transcript characters and content-level analysis. Caption authorship/completeness and exact date remain unverified. |
| Ten total selected reels | COMPLETE | Programmatic check found exactly ten numbered rows: 4 ICJ + 3 measles + 3 banking. |
| Storage verification | COMPLETE | Reviewed dossier, treatments, review, provenance, ledger, evidence, competitor captures, checklist, state and index pointers saved under canonical `DeshChinta`. |
| Final publication/legal/medical/rights review | REQUIRES_HUMAN_REVIEW | Same-day refreshes, ICJ/banking legal review, public-health review, responses, consent/rights and timed narration remain gates. |

## Active gaps

### ICJ official PDF capture
- **State:** BLOCKED_ACCESS
- **last_checked_at:** 2026-11-22T12:15:46Z
- **attempted routes:** official case page; direct PDF extraction; `curl`; requests with browser headers; Wayback/archive.today/Jina/API recovery script; UN News and Bangladesh/Myanmar official responses.
- **concrete missing evidence:** local official judgment/press-release PDF; official case docket and UN rendering were recovered.
- **release impact:** broad holding/remedies can be reported with official docket/UN evidence; operative-clause legal wording must be checked before final narration.
- **next check trigger/date:** next scheduled run or successful direct official PDF access.

### Measles primary daily bulletin and review report
- **State:** PARTIAL
- **last_checked_at:** 2026-11-22T12:15:46Z
- **attempted routes:** DGHS dashboard, current TBS bulletin, WHO DON, WHO EPI-review notice and UNICEF situation report.
- **concrete missing evidence:** direct 22 November DGHS bulletin/line-level data; dashboard returned zero facility reports; final independent EPI review/action plan not recovered.
- **release impact:** date and attribute current totals to DGHS via TBS; no current causal, district or service-capacity claim without refresh.
- **next check trigger/date:** next DGHS bulletin, review publication or immediately before recording.

### Bangladesh Bank circulars
- **State:** BLOCKED_ACCESS
- **last_checked_at:** 2026-11-22T12:15:46Z
- **attempted routes:** official circular URL; direct extraction; requests; archive recovery; TBS, Daily Star and New Age corroboration.
- **concrete missing evidence:** readable BRPD-1 Circular Letter No. 40 and 29 July Circular Letter No. 25, annexes and implementation data.
- **release impact:** banking treatment is HOLD; no clause-level classification, provisioning, underwriting or loss-allocation conclusion.
- **next check trigger/date:** official PDF becomes readable, bank publishes HTML text, or next scheduled run.

### RMG wage-board outcome
- **State:** NOT_YET_DUE
- **last_checked_at:** 2026-11-22T12:15:46Z
- **attempted routes:** current reporting and meeting notices.
- **concrete missing evidence:** 23 November employer proposal and meeting outcome had not occurred at cutoff.
- **release impact:** do not publish a stale proposal-only update as a new outcome.
- **next check trigger/date:** after the scheduled 23 November meeting.

### Competitor transcript authenticity/completeness
- **State:** PARTIAL
- **last_checked_at:** 2026-11-22T12:15:46Z
- **attempted routes:** official helper in isolated venv; channel HTML; oEmbed; exact watch-page extraction.
- **concrete missing evidence:** official caption-track provenance, audio-level completeness and reconciled 17/18 November publication date.
- **release impact:** craft analysis only; no independent factual endorsement or frame-accurate cut.
- **next check trigger/date:** accessible official captions, lawfully supplied media/transcript or production-stage audiovisual review.

### Final release review
- **State:** REQUIRES_HUMAN_REVIEW
- **last_checked_at:** 2026-11-22T12:15:46Z
- **concrete missing evidence:** qualified legal/public-health review, stakeholder responses, rights/consent and timed narration.
- **release impact:** treatments are not recording-ready scripts; nothing was published.
- **next check trigger/date:** production approval for a specific treatment.
