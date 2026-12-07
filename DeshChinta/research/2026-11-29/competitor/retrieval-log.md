---
type: competitor-retrieval-log
project: DeshChinta
run: 2026-11-29
channel: https://www.youtube.com/@EnayetChowdhuryOfficial/videos
---

# Competitor retrieval and content log — 29 November 2026

## Channel retrieval

1. `web_extract` was attempted first. The body contained a 401 error/navigation shell and no usable video listing, so it was rejected as a listing.
2. Direct `urllib.request` retrieval used `User-Agent: Mozilla/5.0` and a 25-second timeout.
3. HTTP status was 200; final capture size was 1,394,339 bytes; `og:title` validated the channel as **Enayet Chowdhury**.
4. `ytInitialData` was decoded with `JSONDecoder.raw_decode`. The traversal supported both `videoRenderer` and `lockupViewModel`; this capture contained 30 lockup renderers and zero old video renderers.
5. Parser debugging found the current title field as `metadata.lockupMetadataViewModel.title.content`; the corrected parser returned 30 unique IDs.

Artifacts:
- `channel-html-capture.html`
- `channel-metadata.json`
- `fetch_channel.py`

## Incremental result

- Latest ID: `KFykmXJB8Vo`
- Title: `GTA 6 নিয়ে এত হাইপ যে কারণে`
- Displayed metadata at capture: `291K`, `11d ago`
- Prior latest ID from 22 November: `KFykmXJB8Vo`
- **New competitor IDs this run: 0**

Displayed relative dates were preserved; no exact publication date was inferred. Coverage is the initial videos tab only; continuation pagination was not requested, so no complete stream cutoff is claimed.

## Content status

No new video required transcript analysis. The previously recovered watch-page transcript and content-level craft analysis for `KFykmXJB8Vo` remain current. The official helper was not repeated for an unchanged video after the prior cloud-IP block; this is `NOT_YET_DUE`, not a new access failure. Metadata was not used to infer any new video argument.

## Coverage state

- Metadata: `COMPLETE` for the initial tab; `PARTIAL` for the full channel because pagination was not covered.
- New competitor content: `NOT_YET_DUE` because no new video ID appeared.
- Existing latest-video transcript provenance/completeness: remains `PARTIAL` from the 22 November run.
- Next trigger: a new video ID, accessible official captions, or a production-stage audiovisual review.
