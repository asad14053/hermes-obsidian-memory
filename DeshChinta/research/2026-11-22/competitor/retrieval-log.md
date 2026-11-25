# Competitor retrieval and content log — 22 November 2026

- Channel: https://www.youtube.com/@EnayetChowdhuryOfficial/videos
- Initial `web_extract` exposed channel identity/navigation plus only a stale tail entry; it was rejected as an adequate current listing.
- Direct HTML via `urllib.request`, `Mozilla/5.0` and a 25-second timeout validated the OpenGraph channel name `Enayet Chowdhury`, decoded `ytInitialData`, supported both `videoRenderer` and `lockupViewModel`, and recovered 30 unique initial-tab entries.
- Coverage is initial tab only; no continuation pages were requested. Relative dates are preserved.
- One entry is newer than prior latest ID `CCMnvND2FHg`:
  - `KFykmXJB8Vo` — “GTA 6 নিয়ে এত হাইপ যে কারণে” — displayed `250K`, `4d ago` at the 22 November capture.
- Public oEmbed validated the title and author `Enayet Chowdhury`.
- The official transcript helper was installed in an isolated venv and retried; YouTube returned a cloud-IP block. No cookies, account login, untrusted proxy or paid service was used.
- The distinct exact-watch-page fallback with `hl=bn` recovered 19,916 transcript-section characters, beginning at `0:00` and reaching the closing sign-off. Extractor-provided anchors also include `8:57` and `16:57`.
- Two public watch extractors disagreed on 17 versus 18 November. Because oEmbed supplies no date and channel metadata was relative, no exact publication date is asserted.
- Caption authorship and completeness against audio remain unverified; no audiovisual or frame-accurate review occurred.

## Actual content observations

- The opening compares a rumoured GTA 6 budget with the Burj Khalifa, then pivots quickly into Bangladeshi childhood nostalgia around Vice City and San Andreas.
- The middle uses a chronological franchise history, jokes, sales records, a failed remaster, a hacking episode and delays; the last act explicitly numbers reasons for the game’s hype.
- The ending localises an $80 game price by comparing it with Bangladesh’s garment minimum wage and asks whether viewers own a PS5.
- These are observations from the retrieved transcript, not independent verification of the presenter’s figures, causal claims or sources.

## DeshChinta differentiation

Use the craft principle—concrete scale, local memory, recurring audience question—but move the civic thesis earlier, show source/date cards, label rumours and avoid causal transitions that are not demonstrated.

## Saved artifacts

- `channel-html-capture.html`
- `channel-metadata.json`
- `KFykmXJB8Vo-helper.txt`
- `KFykmXJB8Vo-oembed.json`
- `KFykmXJB8Vo-watch-extract.md`
