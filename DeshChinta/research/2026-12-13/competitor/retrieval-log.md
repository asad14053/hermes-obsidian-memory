---
type: competitor-retrieval-log
project: DeshChinta
run: 2026-12-13
competitor: Enayet Chowdhury
---

# Competitor retrieval and content log — 13 December 2026

## Channel metadata

- Target: `https://www.youtube.com/@EnayetChowdhuryOfficial/videos`.
- Initial `web_extract` returned channel identity/navigation plus only one old visible video, so it was rejected as a usable listing.
- Direct `urllib.request` fetch with `Mozilla/5.0` and 25-second timeout succeeded: HTTP 200, 1,422,321 bytes, `og:title` = `Enayet Chowdhury`, `ytInitialData` decoded, `videoRenderer` = 0, `lockupViewModel` = 30 and 30 unique IDs.[281]
- Coverage is the initial videos tab only; continuation pagination was not requested. Displayed relative dates are preserved and not converted into exact dates.
- New latest ID versus the 6 December run: `xf_r0cuEpSo`, title `পলিথিনের ভেতর হলুদ আঠা দিয়ে কেন দেশের এত শিশু নেশা করে?`, displayed `3d ago`.

## Transcript routes and provenance

1. Official helper initially lacked its Python dependency. A direct `uv pip install` was blocked because no virtual environment existed; retrying with `uv run --with youtube-transcript-api` installed the dependency ephemerally and ran the helper.
2. Helper exit was 1 and returned an explicit cloud-IP block. This is not “captions disabled.” No proxy or account cookies were used.
3. Direct watch-page caption metadata returned HTTP 200 but exposed zero public caption tracks; this distinct route was saved as a failed coverage path.
4. The proven watch-page extraction route succeeded earlier in the run and its cached body was preserved at `xf_r0cuEpSo-watch-extract.md`: title, author, upload date `2026-12-10`, 15:54 length and a substantial Bangla transcript. Public oEmbed independently matched the title and author `Enayet Chowdhury`.[209][210]
5. Saved body has 15,166 characters; transcript-only section has 14,299 characters across the capture. It contains no reliable segment timestamps, so no frame-accurate cuts are claimed. Completeness against audio and caption authorship remain unverified.

## Content-level analysis

The recovered text presents the creator’s argument; it is not independent proof of the factual claims inside the video.[209]

### Argument structure

1. **Human cold open:** a distressed child asking for “Dandy,” followed by audience reactions.
2. **Definition and supply chain:** the presenter defines Dendrite/glue inhalation, describes toluene and explains how a lawful industrial product reaches children.
3. **Scale and causal ladder:** price/accessibility, peer use, hunger and trauma are presented as connected drivers.
4. **Harm and policy obstacle:** neurological/health risks, retail-control limits and treatment-capacity constraints.
5. **Comparative solutions:** overseas product-formulation examples, sales restrictions, treatment/counselling and food security.
6. **Payoff:** the presenter argues that changing glue formulation alone cannot solve a problem sustained by hunger and social exclusion.[209]

### Craft lessons for DeshChinta

- Move from one human moment to a system map, not from anecdote directly to blame.
- Recur to one practical question (“how does it reach the child?”) while changing analytical layers.
- Use a causal ladder and end on a policy bundle rather than one villain or one ban.
- Keep the title’s curiosity gap, but show source/date labels and separate data, testimony and inference more visibly than the transcript does.
- Do not copy the presenter’s factual claims, phrasing or vulnerable-child footage. Any DeshChinta treatment on inhalants would need independent source review, medical expertise, child-safeguarding review and image rights.

## Status

- **Competitor metadata:** COMPLETE for the initial tab; PARTIAL for full-channel pagination.
- **Competitor content:** PARTIAL but substantive for the new video; helper IP-blocked, watch-page text recovered, no trustworthy timestamps and no audiovisual validation.
- **Release impact:** craft analysis only; no endorsement of presenter claims and no frame-accurate reel recommendation.
- **Next trigger:** another new video ID, accessible official captions, or production-stage audiovisual review.

## Sources

[209] https://www.youtube.com/watch?v=xf_r0cuEpSo
    > "যতদিন পর্যন্ত একটা বাচ্চার কাছে দুই বেলা খাবারের চেয়ে দুই বেলা ড্যান্ডির দাম সস্তা থাকবে ততদিন ওরা ক্ষুধা ভুলানোর জন্য একটা না একটা রাস্তা খুইজা বাইর করবেই।"
[210] https://www.youtube.com/oembed?url=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3Dxf_r0cuEpSo&format=json
    > ""author_name": "Enayet Chowdhury""
[281] https://www.youtube.com/@EnayetChowdhuryOfficial/videos
    > ""channel_og_title": "Enayet Chowdhury""
