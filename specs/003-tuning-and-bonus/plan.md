# Implementation Plan: Pipeline Tuning, Advanced Bonus & Demo Release

**Branch**: `003-tuning-and-bonus` | **Date**: 2026-12-12 | **Spec**: [spec.md](./spec.md)  
**Owner**: Nguyễn Văn Lâm (`2A202604115` — Trưởng nhóm)

## Summary

Start immediately at CP2 by implementing an isolated advanced Bonus feature in `src/voice_agent/` + `tests/` (recommended: Option C — Pipecat latency observer recording `UserStoppedSpeakingFrame` to `BotStartedSpeakingFrame` into `logs/transcript-*.jsonl` plus `voice-agent latency` summary command). Once Sync 1 (`001` + `002`) lands on `main`, run ≥ 3 controlled tuning experiments in gitignored `.env` across ≥ 5 consistent spoken questions, log measured numbers into `specs/003-tuning-and-bonus/tuning-results.md`, record the 1–2 minute demo video, update `report/README.md`, and drive final `submission-check` + CI verification.

## Technical Context

**Language/Version**: Python 3.12 (`>=3.11,<3.15`)  
**Primary Dependencies**: `pipecat-ai[openai,anthropic,deepgram,cartesia,runner,silero,webrtc]`, `pytest`, `ruff`  
**Storage**: Local gitignored `.env` + `logs/transcript-*.jsonl` + `specs/003-tuning-and-bonus/tuning-results.md` + `report/README.md`  
**Testing**: `ruff check .`, `pytest -q`, `voice-agent check --online`, `voice-agent submission-check`  
**Target Platform**: Windows PowerShell local runner + Chrome/Edge WebRTC + GitHub Actions CI  
**Project Type**: Pipeline engineering, tuning, Bonus feature & release coordination track  
**Performance Goals**: Measurable latency reduction or trade-off clarity across ≥ 3 configurations; all unit & safety tests green  
**Constraints**: Do not break existing `test_pipeline.py` or `test_release_safety.py`; never commit `.env`, API keys, or audio/video files; never edit `knowledge/faq.md`, `eval/questions.json`, `ARCHITECTURE.md`, or `docs/EVALUATION.md` directly  
**Scale/Scope**: 1 Bonus module + unit tests, Baseline + 3 tuning runs (≥ 5 spoken questions each), 1 demo video (1–2 min)

## Constitution Check

- **Principle II (Single-Writer Ownership):** Exclusive owner of `src/voice_agent/*`, `tests/*`, `specs/003-tuning-and-bonus/tuning-results.md`, and `report/README.md`.
- **Principle IV (Real Measurements):** Every tuning row and Bonus before/after metric is measured from real voice sessions and transcripts.
- **Principle V (Secret Safety):** `.env` stays local; Google Drive link in `report/README.md` verified in incognito; zero secrets in repo.

## Project Structure

### Documentation (this feature)

```text
specs/003-tuning-and-bonus/
├── spec.md
├── plan.md
├── tuning-results.md     # Raw CP4 tuning table + Bonus before/after metrics (handoff to Track 002)
├── checklists/
│   └── requirements.md
└── tasks.md
```

### Exclusive Owned Files (repository root)

```text
src/voice_agent/          # Bonus implementation (e.g., latency.py + hook in bot.py & cli.py)
tests/                    # Unit tests for Bonus feature (e.g., test_latency.py)
report/
└── README.md             # Public Google Drive video URL + consolidated AI usage declaration
```

**Structure Decision**: Keeping Bonus changes in a new dedicated module (`src/voice_agent/latency.py` + `tests/test_latency.py`) with minimal wiring in `bot.py`/`cli.py` preserves all existing test contracts and isolates code changes strictly to Track `003`.

## Complexity Tracking

No constitution violations; no extra abstraction layers needed.
