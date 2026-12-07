---
type: acceptance-checklist
project: DeshChinta
run: 2026-12-06
updated_at: 2026-12-06T12:15:31Z
---

# Acceptance checklist — 6 December 2026

| Requirement | State | Evidence / remaining gap |
|---|---|---|
| Dossier fields | COMPLETE | Three topics; all 18 required headings are present for each topic in `editorial-dossier-reviewed.md`. |
| Source evidence and citations | COMPLETE | Task-local discovery ledger plus document-specific ledgers; reviewed dossier and treatments pass `sources.py verify --strict --evidence`; every cited source has attached literal evidence. |
| Actual requested-model review | COMPLETE | GPT-5.6 sol via `openai-codex`, session `20261206_121255_f29412`, exit 0, one subscription-included API call, zero reviewer tools, 1,055-word substantive stdout. |
| Review corrections and disposition | COMPLETE | Reviewed artifacts plus `review-disposition.md`; original drafts and raw review/input/stdout/stderr/exit preserved. |
| Competitor metadata | COMPLETE | Correct channel identity; 30 unique initial-tab entries; both renderer forms supported; zero new IDs. |
| Competitor full-channel coverage | PARTIAL | Initial tab only; continuation pagination was not covered, so no complete stream cutoff exists. |
| Competitor content | NOT_YET_DUE | No new video ID; prior latest-video content analysis remains current. Existing transcript authorship/completeness limits remain historical `PARTIAL`. |
| Ten total selected reels | COMPLETE | Exactly ten rows: 4 magistracy + 3 CHT + 3 measles. |
| Storage verification | COMPLETE | Dossier, treatments, review, provenance, ledgers, evidence, competitor captures/log, checklist, state and index pointers are stored under canonical `DeshChinta`. |
| Final publication/legal/medical/conflict/rights review | REQUIRES_HUMAN_REVIEW | Same-day status refreshes, qualified reviews, meaningful responses, rights clearance and timed narration remain gates. |

## Active gaps

### Cabinet notification and High Court written order
- **State:** PARTIAL
- **last_checked_at:** 2026-12-06T12:15:31Z
- **attempted routes:** Cabinet Division notices/search; Government Press/gazette search; Supreme Court domain search; bdnews24, Prothom Alo and TIB contemporaneous reporting; official Constitution and CrPC text.
- **concrete missing evidence:** authenticated signed 30 November notification with memo number; High Court written stay/rule; government affidavits; appeal or modified order; evidence of any exercise of the power before stay.
- **release impact:** process explainer only; do not call the notification finally illegal, permanently cancelled or actually used against a named person.
- **next check trigger/date:** same day as recording/upload; any court listing, appeal, written order or Cabinet publication.

### CHT attack, attribution and captive status
- **State:** PARTIAL
- **last_checked_at:** 2026-12-06T12:15:31Z
- **attempted routes:** ISPR/BGB domain search; attributed official statements in The Daily Star, BSS and Prothom Alo; mortuary reporting; current rescue/negotiation coverage; CHT Accord context scan.
- **concrete missing evidence:** complete BGB/ISPR releases; FIR/GD, inquest, autopsy and ballistic files; independent eyewitness record; current independently verified proof-of-life/location; command chain; evidence behind foreign-support allegations.
- **release impact:** report deaths/status and preliminary KNF attribution with timestamps; no foreign-actor naming, culpability finding, operational detail or graphic/captive imagery.
- **next check trigger/date:** same-hour check before recording and upload; rescue/release/casualty update; official investigation or publicly releasable forensic evidence.

### Measles policy, audit and current totals
- **State:** PARTIAL
- **last_checked_at:** 2026-12-06T12:15:31Z
- **attempted routes:** live DGHS bulletin page and public JSON APIs; DGHS press-release search and national guideline; BSS same-day report; TBS adviser/expert reporting; WHO regional bulletin.
- **concrete missing evidence:** final independent EPI review/action plan; NITAG recommendation; signed age-expansion or pre-pregnancy protocol; procurement/cold-chain/workforce audit; district denominator and duplicate-dose correction; cause-specific death reviews.
- **release impact:** dated classification/accountability explainer only; keep confirmed and suspected/measles-like deaths separate; no individual pregnancy or vaccination advice.
- **next check trigger/date:** publication-day bulletin refresh; NITAG/protocol publication; independent review release; material revision to case/death classification.

### Competitor pagination and transcript completeness
- **State:** PARTIAL
- **last_checked_at:** 2026-12-06T12:15:31Z
- **attempted routes:** usable channel `web_extract`; direct HTML with UA/timeout; both renderer parsers; comparison against prior latest ID.
- **concrete missing evidence:** continuation-page coverage and audio-level validation of the prior watch-page transcript.
- **release impact:** no new content-level competitor claim; prior craft analysis only, no factual endorsement or frame-accurate cut.
- **next check trigger/date:** new video ID, accessible official captions or production-stage audiovisual review.

### Final release review
- **State:** REQUIRES_HUMAN_REVIEW
- **last_checked_at:** 2026-12-06T12:15:31Z
- **concrete missing evidence:** qualified constitutional/criminal-law, conflict-sensitive and paediatric/epidemiology review; source responses; visual rights; final timed narration.
- **release impact:** treatments are not recording-ready scripts; nothing was published or sent externally.
- **next check trigger/date:** production approval for a specific treatment.
