---
type: acceptance-checklist
project: DeshChinta
run: 2026-12-13
updated_at: 2026-12-13T12:23:00Z
---

# Acceptance checklist — 13 December 2026

| Requirement | State | Evidence / remaining gap |
|---|---|---|
| Dossier fields | COMPLETE | Three topics; all 18 required headings are present for each topic in `editorial-dossier-reviewed.md`. |
| Source evidence and citations | COMPLETE | Task-local discovery ledger plus document-specific ledgers; reviewed dossier, treatments, review disposition and competitor log pass `sources.py verify --strict --evidence`; every cited source has attached literal evidence. |
| Actual requested-model review | COMPLETE | GPT-5.6 sol via `openai-codex`, session `20261213_121758_d58ab3`, exit 0, one subscription-included API call, zero reviewer tools, 1,032-word substantive stdout. |
| Review corrections and disposition | COMPLETE | Revised artifacts plus `review-disposition.md`; original drafts and raw input/stdout/stderr/exit are preserved. |
| Competitor metadata | COMPLETE | Correct channel identity; 30 unique initial-tab entries; both renderer forms supported; one new ID (`xf_r0cuEpSo`). |
| Competitor full-channel coverage | PARTIAL | Initial tab only; continuation pagination was not covered, so no complete stream cutoff exists. |
| Competitor content | PARTIAL | New watch-page body includes 14,299 transcript characters and oEmbed title/author match; official helper was cloud-IP blocked, direct caption metadata had zero tracks, timestamps/audio-level completeness remain unavailable. |
| Ten total selected reels | COMPLETE | Exactly ten rows: 4 Ganges + 3 NHRC + 3 UP elections. |
| Storage verification | COMPLETE | Dossier, treatments, review/provenance, ledgers, evidence, competitor captures/log, checklist, state and index pointers are stored under canonical `DeshChinta`. |
| Final publication/specialist/rights review | REQUIRES_HUMAN_REVIEW | Same-day status checks, qualified water/hydrology/constitutional/election-law review, meaningful responses, rights clearance and timed narration remain gates. |

## Active gaps

### Ganges successor instrument and dry-season operating basis
- **State:** PARTIAL
- **signed successor/interim search state:** NOT_FOUND_PUBLICLY in this bounded run; this does not prove that no instrument exists.
- **last_checked_at:** 2026-12-13T12:23:00Z
- **attempted routes:** Bangladesh JRC page and treaty PDF; India MEA briefing and parliamentary answer; Bangladesh minister interviews; India/Bangladesh ministry-domain searches; The Daily Star; The Hindu/PTI.
- **concrete missing evidence:** authenticated signed successor or interim protocol; current joint-flow operating order; full negotiating texts; official legal position on the 11/12 December endpoint; current joint measurement/publication plan.
- **release impact:** bounded process explainer only; do not claim water stopped, a new obligation was breached, or arbitration began.
- **next check trigger/date:** any signed instrument/JRC output; January dry-season notice; same day as recording/upload.

### NHRC court order, appointments and complaint inventory
- **State:** PARTIAL
- **written-order/appointment-record search state:** NOT_FOUND_PUBLICLY in this bounded run; publication or indexing may occur later.
- **last_checked_at:** 2026-12-13T12:23:00Z
- **attempted routes:** official Laws of Bangladesh section 19; Supreme Court-domain search; The Daily Star; Dhaka Tribune; bdnews24; NHRC roster and complaint pages.
- **concrete missing evidence:** High Court written order/docket and government affidavit; authenticated live complaint export/case categories; appointment shortlist and gazette.
- **release impact:** say the court issued a rule asking for explanation, not that section 19 was invalidated; do not infer the case mix or that vacancy alone caused every delay.
- **next check trigger/date:** court filing/response; commissioner appointment; official complaint dashboard; publication-day refresh.

### UP circular, eligibility and election outcomes
- **State:** PARTIAL
- **last_checked_at:** 2026-12-13T12:23:00Z
- **attempted routes:** EC UP page; Circular No. 63 PDF; corrected phase annex; BSS EC briefing; Prothom Alo; TBS party/EC dialogue reports.
- **concrete missing evidence:** human visual/OCR audit of the circular and annex; binding written eligibility test for people linked to a party whose activities have been banned; final security/observer orders.
- **release impact:** publish the calendar only after visual audit; no candidate disqualification, influence finding or security outcome as fact.
- **next check trigger/date:** before 24 December nomination deadline; after scrutiny/appeals; any EC eligibility/security order.
- **future candidate/result records:** NOT_YET_DUE.

### Competitor pagination and transcript completeness
- **State:** PARTIAL
- **last_checked_at:** 2026-12-13T12:23:00Z
- **attempted routes:** channel `web_extract`; direct HTML with UA/timeout; both renderer parsers; helper with dependency-enabled retry; direct watch-page caption metadata; proven watch-page extraction; oEmbed validation.
- **concrete missing evidence:** continuation-page coverage; helper-accessible caption track; trustworthy segment timestamps; audio-level transcript validation.
- **release impact:** content/craft analysis only; presenter claims are not independently verified and no frame-accurate cut is recommended.
- **next check trigger/date:** new video ID, accessible official captions or production-stage audiovisual review.

### Continuing files not selected
- **Measles signed age-expansion/NITAG protocol:** PARTIAL; latest count alone did not create a new thesis. Next trigger: signed protocol, independent review or material classification revision.
- **CHT captive negotiation outcome:** NOT_YET_DUE. Next trigger: verified release/rescue/casualty change or official investigation; do not treat the absence of an outcome as retrieval failure.
- **ADB/ADP economic candidates:** PARTIAL. Next trigger: Bangladesh-specific ADB tables and authenticated Planning Commission/ERD revision papers.

### Final release review
- **State:** REQUIRES_HUMAN_REVIEW
- **last_checked_at:** 2026-12-13T12:23:00Z
- **concrete missing evidence:** qualified international-water-law/hydrology, constitutional/human-rights-law and election-law review; current official responses; visual rights; final timed narration.
- **release impact:** treatments are not recording-ready scripts; nothing was published or sent externally.
- **next check trigger/date:** production approval for a specific treatment.
