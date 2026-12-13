---
type: project-state
project: "ReelFactory"
status: active
last_updated: 2026-12-12
confidence: high
---

# Reel Factory — Current State

## Current production status — latest ReelFactory record: December 12, 2026

- The active candidate is [[02_Projects/ReelFactory/production-candidates/2026-12-12-gpt-6-3-astra-permission-boundary|OpenAI's 24-hour AI agent and permission boundary]], stored as `source-backed-outline-not-script-locked`. It is a sourced production brief, not a finished script, product test, assignment, or publication.
- Before script lock, refresh OpenAI's product limits and system card, keep every benchmark labelled vendor-run, log one bounded persistent-mode test if access exists, obtain agent-systems review, clear assets, audit uploads, and time the Bangla narration.
- The CHT verified timeline, measles classification/accountability brief, and AI-cryptography migration explainer remain unproduced backlog. None is marked published.
- The standing release rule remains: first-party evaluation results, independently reproduced results, and editorial inference must stay separate. Unchanged per-token pricing is not evidence of unchanged completed-job cost.

## Historical local stack

- Windows.
- Python 3.14.5.
- pip 26.1.2.
- git 2.52.0.
- Node 24.14.0.
- npm 11.9.0.
- Docker 29.7.2.
- FFmpeg with `h264_nvenc` / `hevc_nvenc`.

## LM Studio

- Server historically on port `1234`.
- `qwen3-8b` (~5.03 GB) loaded.
- `text-embedding-nomic-embed-text-v1.5` (~84 MB).
- `/v1/models` and `/v1/chat/completions` tested.

## GPU

- RTX 3060 12 GB GPUs.
- Historically 3 available; motherboard supports 2.
- Observed usage during tests:
  - GPU0 ~6.8 GB
  - GPU1 ~5.5 GB

## Routing code

Historical config used `model`, `base_url`, `temperature`, `/chat/completions`.
Route classes included:
`historical_specific`, `person_specific`, `institution_specific`, `geopolitical_map`, `generic_concept`.

⚠️ VERIFY current code/config paths.
