---
type: errors-fixes
project: "ReelFactory"
status: active
last_updated: 2026-11-14
confidence: high
---

# Reel Factory — Errors and Fixes

## Agent-memory and credential safety

- **Pitfall:** Treating an agent permission approval as only an execution decision. Persistent allow rules, transcripts, shared settings, and command logs can retain literal credentials.
- **Fix:** never place secrets in shell commands or notes; keep local permission files out of repositories, scan current files and git history, and rotate exposed credentials before cleanup. Deleting a file does not revoke a credential.
- **Evidence boundary:** this safeguard comes from a November 8 third-party research report plus vendor documentation; it is a reusable control, not evidence of a ReelFactory leak.

## Bengali TTS

- A test produced repetitive/nonsensical syllables.
- ✅ LESSON: validate TTS independently before batch enabling.
- ✅ DECISION: maintain no-audio fallback.

## Code/config stability

- Historical snippets became malformed during iterative editing.
- ✅ LESSON: keep config/orchestrator in version control and syntax-test before batch jobs.

## GPU constraint

- Three GPUs may exist physically, but motherboard supports only two simultaneously.
