---
description: "Task list for Track 002 (Nguyễn Trọng Khiêm — 2A202604109)"
---

# Tasks: Evaluation Suite, Architecture & Voice E2E Report

**Input**: Design documents from `/specs/002-eval-and-docs/`  
**Owner**: Nguyễn Trọng Khiêm (`2A202604109`)  
**Prerequisites**: [plan.md](./plan.md), [spec.md](./spec.md), `specs/001-knowledge-domain/contracts/headings.md`

## Evidence · 12 December 2026

- Sync 1 landed through PRs #1 and #2 instead of the planned integration branch. The 17 non-null expectations in `64df40f` match the locked FAQ headings. All 21 retrieval cases passed on Docker, including four out-of-scope cases. These results were measured locally.
- CP4 comes from `7db0070`. [PR #3](https://github.com/lam2121/K5-L3B-Track3-Day26-NhomBaKhi-VoiceAgent/pull/3) added the observer and OpenRouter STT support to `main` at `741bd38`.
- Setup used the project's Docker environment in place of a local virtual environment. The Docker runtime overrides the local VAD settings for CP5. This run uses [the spoken script](cp5.md), the final VAD settings and OpenRouter transcription on the demo machine. The Deepgram tuning measurements are reported separately.
- Session `06e64329` captured 21 spoken questions. Audio started on 18 turns. Cartesia reported `quota_exceeded` during question 18 and produced no audio for questions 19–21. See [the report](../../docs/EVALUATION.md) for the scoring and latency denominators.
- Local Docker checks passed with Ruff, 70 pytest cases and all seven submission checks.
- [PR #4](https://github.com/lam2121/K5-L3B-Track3-Day26-NhomBaKhi-VoiceAgent/pull/4) merged at `499316e`. Synced local `main` to that commit after both PRs landed.
- Session `d08b88b7` repeated all 21 questions after the Cartesia key change. Audio started on 20 turns. Question 13 produced no audio. All four out-of-scope questions received spoken refusals. The report compares both sessions separately.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Maps to User Story (`[US1]`, `[US2]`, `[US3]`)

## Phase 1: Setup (Shared CP1 Baseline)

- [X] T001 Pull latest `main`, create local `.venv`, run `python -m pip install -e ".[dev]"`, copy `.env.example` to `.env`, and verify `voice-agent check --online` and `voice-agent run` in `E:\Projects\Lab26Vinuni\K5-L3B-Track3-Day26-NhomBaKhi-VoiceAgent`
- [X] T002 Checkout feature branch `002-eval-and-docs` and set `$env:SPECIFY_FEATURE_DIRECTORY = "specs/002-eval-and-docs"`

---

## Phase 2: User Story 2 (Part A) - Draft Architecture Sections Independent of Tuning (Priority: P2)

**Goal**: Fill non-tuning sections of `ARCHITECTURE.md` immediately while waiting 15 minutes for Track `001`'s heading contract.

**Independent Test**: Verify Sections 1, 3, and 5 of `ARCHITECTURE.md` have zero `TODO`s and accurately match `src/voice_agent/` behavior.

- [X] T003 [P] [US2] Complete Section 1 (System overview & chosen domain scope), Section 3 (Grounding & safety rules from `prompts.py`/`tools.py`), Section 5 (Failure policy), and Section 6 (Python/Pipecat environment) in `ARCHITECTURE.md`

---

## Phase 3: User Story 1 - Offline Retrieval Benchmark & Out-of-Scope Coverage (Priority: P1) 🎯 MVP

**Goal**: Build ≥ 15 realistic Vietnamese evaluation cases (≥ 3 `"expect": null`) matching Track `001`'s locked headings.

**Independent Test**: Verify `eval/questions.json` parses cleanly and achieves ≥ 80% accuracy on `voice-agent eval` once integrated with `knowledge/faq.md`.

- [X] T004 [US1] Pull locked `specs/001-knowledge-domain/contracts/headings.md` from Track `001`
- [X] T005 [US1] Author ≥ 12 paraphrased/unaccented/colloquial in-scope questions + ≥ 3 out-of-scope (`"expect": null`) questions in `eval/questions.json`
- [X] T006 [US1] Cross-check every non-null `"expect"` in `eval/questions.json` matches an exact heading in `specs/001-knowledge-domain/contracts/headings.md`
- [X] T007 [US1] Coordinate Sync 1 merge of `001-knowledge-domain` + `002-eval-and-docs` via `integration/cp2-cp3`, verify `ruff check . && pytest -q` and `voice-agent eval` ≥ 80%, and merge into `main` (if any question fails retrieval, report keyword suggestion to Track `001` without editing `knowledge/faq.md`)

**Checkpoint**: Sync 1 green on `main` — both `knowledge/faq.md` and `eval/questions.json` pass CI together.

---

## Phase 4: User Story 2 (Part B) - Integrate CP4 Tuning & Bonus Architecture (Priority: P2)

**Goal**: Integrate Track `003`'s verified tuning measurements into `ARCHITECTURE.md` Section 2 & Section 4.

**Independent Test**: `ARCHITECTURE.md` has zero `TODO` tokens outside backticks (`count_todos == 0`).

- [X] T008 [US2] Pull `main` after Track `003` merges `specs/003-tuning-and-bonus/tuning-results.md` and Bonus module
- [X] T009 [US2] Fill `ARCHITECTURE.md` Section 2 (final chosen providers/params) and Section 4 (Baseline + ≥ 3 real tuning configs + trade-off conclusion + Bonus architecture note if applicable)

---

## Phase 5: User Story 3 - Live End-to-End Voice Evaluation & Error Analysis (Priority: P1)

**Goal**: Speak all ≥ 15 questions in `eval/questions.json` against the finalized configuration and compile `docs/EVALUATION.md` from real `logs/transcript-*.jsonl`.

**Independent Test**: `docs/EVALUATION.md` has 0 `TODO` tokens and reflects real session transcripts and offline `voice-agent eval` output.

- [X] T010 [US3] Update local `.env` to finalized CP4 tuning config and paste final `voice-agent eval` output into Section 1 of `docs/EVALUATION.md`
- [X] T011 [US3] Run `voice-agent run`, speak all ≥ 15 questions from `eval/questions.json` via `http://localhost:7860/client`, and collect real transcripts from `logs/transcript-*.jsonl` (scrubbing any PII)
- [X] T012 [US3] Populate Section 2 (all voice results), Section 3 (summary metrics & real average latency), Section 4 (top 3 error analyses across STT/retrieval/prompt/TTS), and Bonus before/after numbers in `docs/EVALUATION.md`

---

## Phase 6: Polish & Sequential Roster Update

- [X] T013 Run `ruff check . && pytest -q` and open final PR from `002-eval-and-docs` to `main`
- [X] T014 Pull latest `main` and fill `## NguyenTrongKhiem-2A202604109` sequentially in `TEAM.md`

## Dependencies & Execution Order

- **T003** starts immediately at t=30m (no dependency on Track `001`).
- **T005–T006** start immediately once Track `001` publishes `contracts/headings.md`.
- **T007** MUST merge together with Track `001` via `integration/cp2-cp3` so CI stays green.
- **T009–T012** run after Track `003` completes CP4 tuning (`tuning-results.md`), ensuring `ARCHITECTURE.md` and `docs/EVALUATION.md` never collide with Track `003`.
