---
type: acceptance-checklist
project: DeshChinta
run: 2026-11-15
updated_at: 2026-11-15T12:19:23Z
---

# Acceptance checklist — 15 November 2026

| Requirement | State | Evidence / remaining gap |
|---|---|---|
| Dossier fields | COMPLETE | Three selected topics; all 18 required headings occur exactly three times in `editorial-dossier-reviewed.md`. |
| Source evidence and citations | COMPLETE | Task-local discovery ledger plus document-specific ledgers; both reviewed artifacts pass `sources.py verify --strict --evidence`. |
| Actual requested-model review | COMPLETE | GPT-5.6 sol via `openai-codex`, session `20261115_121533_e3e369`, exit 0, one API call, no tools, substantive 8,460-byte stdout. |
| Review corrections and disposition | COMPLETE | Revised artifacts and `review-disposition.md`; original drafts and raw review preserved. |
| Competitor metadata | COMPLETE | Validated channel identity; 30 unique initial-tab entries; both renderer forms supported; three new video IDs. |
| Competitor content | PARTIAL | Exact watch pages yielded 12,373–22,455 transcript-section characters for all three new videos and content-level analysis; authorship/completeness against audio remain unverified. |
| Ten total selected reels | COMPLETE | Programmatic check found exactly ten numbered rows: 4 wage + 3 UP + 3 LNG. |
| Storage and index verification | COMPLETE | Dated dossier, treatments, review, ledgers, evidence, competitor captures, state and index links saved under canonical `DeshChinta`. |
| Final publication/legal/rights review | REQUIRES_HUMAN_REVIEW | Same-day updates, PDF visual checks, case-specific legal review, rights/consent, affected-party responses and timed final narration remain gates. |

## Active evidence gaps

### Wage-board notifications, minutes and live outcome
- **State:** PARTIAL
- **last_checked_at:** 2026-11-15T12:19:23Z
- **attempted routes:** Labour Ministry notice listing and detail page; two official PDFs downloaded; TBS, Financial Express and HRW; direct PDF text extraction.
- **concrete missing evidence:** image-only notification text needs human/OCR visual audit; 16 November outcome, employer submission, minutes, recommendation and final gazette are not yet due/available at this cutoff.
- **release impact:** no settled board composition, legal sequence, employer position or final wage claim; violence coverage stays narrow and attributed.
- **next check trigger/date:** after the scheduled 16 November board meeting, or earlier if the Ministry/Board posts machine-readable documents.

### Union Parishad SRO 404 and final phase list
- **State:** PARTIAL
- **last_checked_at:** 2026-11-15T12:19:23Z
- **attempted routes:** EC official category and law pages; Government Press index; SRO PDF download; Prothom Alo and Daily Star; direct HTML; browser escalation.
- **concrete missing evidence:** image-only SRO 404 requires visual/OCR audit; final first-phase UP list, candidate forms and nomination calendar are not recovered.
- **release impact:** no clause-specific claim and no promise that a viewer’s UP is in phase one; use only schedule and reform-gap framing.
- **next check trigger/date:** EC publication of the first-phase list/forms or a successful readable capture of SRO 404.

### Third FSRU evaluation and contract
- **State:** NOT_FOUND_PUBLICLY
- **last_checked_at:** 2026-11-15T12:19:23Z
- **attempted routes:** Finance/Cabinet/PID domain searches; Reuters, bdnews24 and Daily Star; Petrobangla pages; general and document-specific search.
- **concrete missing evidence:** direct Finance Ministry statement URL, CCGP memo, feasibility study, comparison matrix, negotiation report, lower proposals, technical-experience assessment, environmental/community records and executed contract.
- **release impact:** approval and reported fee comparison can be explained; corruption, copying, illegality and definitive value-for-money claims are blocked.
- **next check trigger/date:** publication of procurement/contract records, environmental approval, or an official/CNEE response; check again next scheduled run.

### Political-violence primary records
- **State:** NOT_FOUND_PUBLICLY
- **last_checked_at:** 2026-11-15T12:19:23Z
- **attempted routes:** BBC, UPI, local reporting, Bangladesh Police/PID searches and direct article extraction.
- **concrete missing evidence:** consolidated police incident log, case documents, authenticated continuous footage, medical/death records and party responses for each event.
- **release impact:** not selected as a standalone topic; no collective responsibility claim.
- **next check trigger/date:** official incident/case publications or next scheduled run.

### Competitor transcript authenticity/completeness
- **State:** PARTIAL
- **last_checked_at:** 2026-11-15T12:19:23Z
- **attempted routes:** official helper; direct watch HTML/caption metadata; public oEmbed; exact watch-page extraction.
- **concrete missing evidence:** official caption-track provenance and audio-level completeness check.
- **release impact:** content-level editorial analysis is usable with caveats; no quote is presented as independently verified fact and no frame-accurate cut is claimed.
- **next check trigger/date:** accessible official captions, lawfully supplied media/transcript or a production-stage audiovisual review.

### Final release review
- **State:** REQUIRES_HUMAN_REVIEW
- **last_checked_at:** 2026-11-15T12:19:23Z
- **concrete missing evidence:** qualified legal/technical review where applicable, response decisions, footage/document rights, privacy/consent and final timed narration.
- **release impact:** treatments are not recording-ready scripts and nothing was published.
- **next check trigger/date:** production approval for a specific treatment.
