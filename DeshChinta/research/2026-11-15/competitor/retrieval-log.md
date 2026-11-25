# Competitor retrieval and content log — 15 November 2026

- Channel: https://www.youtube.com/@EnayetChowdhuryOfficial/videos
- Initial `web_extract` returned only channel/navigation text and was rejected as an unusable listing.
- Direct HTML via `urllib.request`, `Mozilla/5.0` and a 25-second timeout validated the OpenGraph channel name `Enayet Chowdhury`, decoded `ytInitialData`, supported `videoRenderer` and `lockupViewModel`, and recovered 30 unique initial-tab entries.
- Coverage is initial tab only; no continuation pages were requested. Relative dates remain as displayed.
- Three entries are newer than the prior latest ID `YSNoS0UqGPg`:
  1. `CCMnvND2FHg` — “এফ ওয়ান গাড়ির রেস কেন এত জনপ্রিয়?” — displayed `24K`, `5h ago`; exact watch page says 14 November 2026.
  2. `xnsf6YLiJ4o` — “ককটেলের রাজনীতি, দাম দেয় সাধারণ মানুষ?” — displayed `58K`, `2d ago`; exact watch page says 13 November 2026.
  3. `nAt6UYAwBCU` — “সবচেয়ে বেশি মারামারি ব্রাহ্মণবাড়িয়ায়, মিডিয়ার গল্প নাকি বাস্তব সত্য?” — displayed `124K`, `6d ago`; exact watch page says 8 November 2026.
- The official transcript helper failed for all three with YouTube cloud-IP blocking. Direct watch HTML returned `ytInitialPlayerResponse` but no parsable `captionTracks`. No cookies, account authentication, untrusted proxy or paid service was used.
- Public oEmbed metadata validated each title and `Enayet Chowdhury` as author.
- The proven exact-watch-page extractor recovered substantial timestamped transcript bodies:
  - F1: 22,455 transcript-section characters; starts at 0:00 and reaches the closing sign-off near 25:44.
  - Cocktail politics: 12,373 transcript-section characters; starts at 0:00 and reaches the closing sign-off near 13:35.
  - Brahmanbaria: 20,809 transcript-section characters; starts at 0:00 and reaches the closing sign-off near 22:32.
- These bodies support content-level craft analysis, but caption authorship and completeness against audio remain unverified; timestamps are extractor-provided, not frame-checked.
- Actual content observations:
  - Cocktail politics uses a civilian-victim opening, cross-era repetition and the thesis that party names change while civilians pay.
  - Brahmanbaria uses a custom newspaper dataset, ACLED comparison and historical myth testing.
  - F1 uses numerical wonder, human limits, engineering, rivalry, scandal and economics in an escalating long-form sequence.
- Saved artifacts: `channel-metadata.json`, HTML capture, oEmbed/watch captures, helper log, three watch extracts and `watch-extract-manifest.json`.
