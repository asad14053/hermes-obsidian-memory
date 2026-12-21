---
type: competitor-retrieval-log
project: DeshChinta
run: 2026-12-20
channel: https://www.youtube.com/@EnayetChowdhuryOfficial/videos
status: partial-content-recovered
---

# Competitor retrieval and content log — 20 December 2026

## Channel metadata

- `web_extract` returned a usable first-tab listing with 30 videos; this was not merely a channel title/error body.
- Direct `urllib.request` fetch with `Mozilla/5.0` and 25-second timeout succeeded: HTTP 200, 1,375,299 bytes, channel `Enayet Chowdhury`, `ytInitialData` decoded.
- Parser supported both `videoRenderer` and `lockupViewModel`; current capture contained 30 `lockupViewModel` entries and zero old renderers.
- Coverage: **initial videos tab only; no continuation pagination**. No complete channel-stream cutoff is claimed.
- Latest ID: `Us5dxhXc6j8`, title **“জামায়াতে ইসলামী কেন এখনো একাত্তরের জন্য ক্ষমা চায় নাই?”**; channel tab displayed `5d ago` and 130K views.[81]
- A verified watch-page search capture displayed publication date `2026-12-14`, duration `28:04`, and 130,514 views at retrieval; oEmbed matched title and author `Enayet Chowdhury`.[79][80]
- New since prior state: exactly one ID, `Us5dxhXc6j8`.

## Transcript/content routes

1. **Official helper:** first attempt found the dependency absent; a task-local virtual environment was created and `youtube-transcript-api==1.2.6` installed. The supported helper then returned a cloud-IP block, exit 1. No proxy/cookies/account access was used.
2. **Direct watch-page caption metadata:** HTTP 200 HTML was saved, `ytInitialPlayerResponse` decoded, but it exposed zero public caption tracks and bot-gated player metadata. This is not evidence that captions are disabled for all users.
3. **Proven watch-page/web route:** one initial extraction exposed title, author and exact date but mainly comments; a later attempt failed at the extractor. It did not yield a coherent transcript body.
4. **Exact-watch-URL search route:** a public search result exposed a substantial but partial transcript excerpt, beginning at `0:00`; the exact-date/title metadata and excerpt were saved. It is not an official creator-caption file and completeness against audio is unknown.[79]
5. **oEmbed:** HTTP 200; title/author identity matched.[80]
6. **Browser route:** unavailable because the configured real-profile browser is not a supported Chromium default. This is a tooling gap, not proof that the page is inaccessible to users.

## Limited content analysis

The partial excerpt opens with a direct unresolved question about why Jamaat-e-Islami has not officially apologised for its 1971 role, then introduces Barrister Abdur Razzak and a posthumously published book as the narrative spine.[79]
It voices the party’s reported internal objections—including fear of Indian dominance, resistance to breaking Pakistan and the belief that Awami League would not accept an apology—before shifting the accountability audience from a political rival to the voting public.[79]

### Craft observations

- **Question-first framing:** the title and first line are essentially the same question, reducing cognitive setup.
- **Named-insider device:** a long party association and book give the story a human/paper-trail spine.
- **Counterargument before verdict:** objections are stated before the presenter’s accountability payoff.
- **Audience relocation:** the moral question is reframed from “will a rival accept?” to “what is owed to citizens?”
- **Comment polarity is not evidence:** visible comments show strong disagreement and praise, but are not a representative sentiment sample.

### Limits

- Only partial transcript text was recovered; there is one trustworthy `0:00` anchor in that capture, not a complete timestamp map.
- No audiovisual viewing, frame-level validation or full-episode argument audit occurred.
- All historical and political claims remain the presenter’s claims until independently checked; competitor content is not evidence for this week’s dossier topics.
- Content-level review is therefore **PARTIAL**, not complete.

## Follow-up gap record

- **State:** PARTIAL
- **last_checked_at:** 2026-12-20T12:17:25Z
- **attempted routes:** channel web extraction; direct channel HTML; both renderer parsers; official helper after dependency install; direct watch HTML caption metadata; watch-page extraction; exact-URL search transcript; oEmbed; browser attempt.
- **missing evidence:** continuation-page coverage; official/creator caption track; complete timestamped transcript; audio-level completeness; frame-accurate visuals.
- **release impact:** use only high-level craft observations; no claim about the complete argument or exact clip boundary.
- **next trigger:** a new video ID, accessible public caption track, or production-stage audiovisual review.

## Sources

[79] https://www.youtube.com/watch?v=Us5dxhXc6j8
    > "লেখকের মতে জামায়াত এখানে একটা ক্রিটিক্যাল পয়েন্ট বারবার মিস করে গেছে, সেইটা হচ্ছে ক্ষমা চাইতেছেন আপনি জনগণের কাছে যারা জামায়াতকে ভোট দিছে, যাদের ভোটে জামায়াত এতগুলা আসন পাইছে, সরকারের অংশ হইছে।"
[80] https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=Us5dxhXc6j8&format=json
    > ""author_name": "Enayet Chowdhury""
[81] https://www.youtube.com/@EnayetChowdhuryOfficial/videos
    > "জামায়াতে ইসলামী কেন এখনো একাত্তরের জন্য ক্ষমা চায় নাই?"
