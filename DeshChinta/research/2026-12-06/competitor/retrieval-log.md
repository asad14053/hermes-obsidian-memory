---
type: competitor-retrieval-log
project: DeshChinta
run: 2026-12-06
channel: https://www.youtube.com/@EnayetChowdhuryOfficial/videos
---

# Competitor retrieval and content log — 6 December 2026

## Channel retrieval

1. `web_extract` was attempted first and returned a usable videos-tab body with channel identity and video entries; it was not treated as an error/navigation shell.
2. A direct `urllib.request` capture was also saved for durable metadata verification, using `User-Agent: Mozilla/5.0` and a 25-second timeout.
3. Direct fetch: HTTP 200; 1,406,541 bytes; final URL unchanged; `og:title` = **Enayet Chowdhury**.
4. `ytInitialData` was decoded with `JSONDecoder.raw_decode`. Traversal supported both `videoRenderer` and `lockupViewModel`; this capture contained 30 lockup renderers and zero old video renderers.
5. Thirty unique IDs were retained. Displayed relative ages were preserved rather than converted to exact dates.

Artifacts:
- `channel-html-capture.html`
- `channel-metadata.json`
- `fetch_channel.py`
- `../evidence/15-youtube-channel.md`

## Incremental result

- Latest ID: `KFykmXJB8Vo`
- Title: `GTA 6 নিয়ে এত হাইপ যে কারণে`
- Displayed metadata: `297K`, `2w ago`
- Prior latest ID from 29 November: `KFykmXJB8Vo`
- **New competitor IDs this run: 0**

Coverage is the initial videos tab only. No continuation page was requested, so no complete publication-stream cutoff is claimed.[17]

## Content status

No new video required transcript analysis. The official helper and distinct watch-page fallback were therefore `NOT_YET_DUE`, not failed. The prior content-level analysis for `KFykmXJB8Vo` remains the latest available, with its existing authorship/completeness caveats. Metadata was not used to infer a video argument.

## Coverage state

- Metadata: `COMPLETE` for the initial tab; `PARTIAL` for the full channel because continuation pagination was not covered.
- New competitor content: `NOT_YET_DUE` because no new video ID appeared.
- Existing latest-video transcript provenance/completeness: historical `PARTIAL` from the 22 November run.
- Next trigger: new video ID, accessible official captions, or production-stage audiovisual review.

## Sources

[17] https://www.youtube.com/@EnayetChowdhuryOfficial/videos
    > ""channel_og_title": "Enayet Chowdhury", "ytInitialData_found": true, "ytInitialData_characters": 471824, "renderer_counts": { "videoRenderer": 0, "lockupViewModel": 30 }, "unique_count": 30"
