---
description: "Task list for Track 003 (Nguyễn Văn Lâm — 2A202604115, Trưởng nhóm)"
---

# Tasks: Pipeline Tuning, Advanced Bonus & Demo Release

**Input**: Design documents from `/specs/003-tuning-and-bonus/`  
**Owner**: Nguyễn Văn Lâm (`2A202604115` — Trưởng nhóm)  
**Prerequisites**: [plan.md](./plan.md), [spec.md](./spec.md), [tuning-results.md](./tuning-results.md)

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Maps to User Story (`[US1]`, `[US2]`, `[US3]`)

## Phase 1: Setup (Shared Infrastructure & Spec Kit Lead)

- [ ] T001 Confirm `.specify/`, `.agents/skills/`, `.specify/memory/constitution.md`, `TEAM.md`, and `specs/001..003/` are committed on `main` and pushed to `origin/main`
- [ ] T002 Create local `.venv`, run `python -m pip install -e ".[dev]"`, copy `.env.example` to `.env`, verify `voice-agent check --online`, then checkout branch `003-tuning-and-bonus` with `$env:SPECIFY_FEATURE_DIRECTORY = "specs/003-tuning-and-bonus"`

---

## Phase 2: User Story 1 - Implement & Test Advanced Bonus Feature (Priority: P1) 🎯 Independent Early Start

**Goal**: Implement one advanced feature from `docs/advanced/README.md` (default: Option C automated latency observer + `voice-agent latency` CLI) in isolated modules with passing unit tests while Track `001` & `002` build KB/Eval.

**Independent Test**: `ruff check . && pytest -q` passes with new tests covering the Bonus functionality without altering existing pipeline tests.

- [ ] T003 [P] [US1] Write unit tests for the chosen Bonus feature (e.g., frame-timestamp latency calculation & p90 summary) in `tests/test_latency.py` (or `tests/test_extra_tools.py` if Option B)
- [ ] T004 [US1] Implement isolated Bonus logic in `src/voice_agent/latency.py` (or `src/voice_agent/extra_tools.py` / embedding cache in `knowledge.py`)
- [ ] T005 [US1] Wire Bonus hook into `src/voice_agent/bot.py` and/or subcommand into `src/voice_agent/cli.py`, preserving all existing tests in `tests/test_pipeline.py` and `tests/test_cli_robustness.py`
- [ ] T006 [US1] Verify `ruff check . && pytest -q` passes completely on `003-tuning-and-bonus`

**Checkpoint**: Bonus implementation and tests verified independently while waiting for Sync 1 (`001` + `002`).

---

## Phase 3: User Story 2 - Systematic Voice Parameter Tuning (CP4) (Priority: P1)

**Goal**: Run baseline + ≥ 3 real parameter experiments against the merged domain KB and record measured latencies & trade-offs.

**Independent Test**: `specs/003-tuning-and-bonus/tuning-results.md` contains Baseline + ≥ 3 real runs (≥ 5 spoken questions each) and clear chosen defaults.

- [ ] T007 [US2] Rebase/pull `main` after Sync 1 (`001` + `002`) merges `knowledge/faq.md` and `eval/questions.json`
- [ ] T008 [US2] Define 5 fixed test questions (4 in-scope + 1 out-of-scope) and run Baseline (`.env.example` defaults) via `voice-agent run`, recording TTFB/turn latency and interruptions in `specs/003-tuning-and-bonus/tuning-results.md`
- [ ] T009 [US2] Run ≥ 3 single-factor tuning experiments in local gitignored `.env` (e.g., `VAD_STOP_SECS`, `LLM_MAX_TOKENS`/`LLM_MODEL`, `TTS_SPEED`/`KB_MIN_SCORE`), recording real measurements in `specs/003-tuning-and-bonus/tuning-results.md`
- [ ] T010 [US2] Record before/after Bonus measurements in `specs/003-tuning-and-bonus/tuning-results.md` and share final winning non-secret `.env` parameters with Track `001` & `002`

**Checkpoint**: Merge `003-tuning-and-bonus` (Bonus code/tests + `tuning-results.md`) to `main` so Track `002` integrates Section 4 and runs CP5 voice eval.

---

## Phase 4: User Story 3 - Demo Video, AI Disclosure & Release Gate (Priority: P1)

**Goal**: Record compliant demo video, complete `report/README.md`, coordinate `TEAM.md`, and pass all automated + CI submission checks.

**Independent Test**: `voice-agent submission-check` prints `Sẵn sàng nộp bài.` and GitHub Actions CI passes green on `main`.

- [ ] T011 [US3] Using finalized config on `main`, record 1–2 minute screen+audio demo video covering: (1) grounded correct answer, (2) polite out-of-scope refusal, and (3) barge-in interruption
- [ ] T012 [US3] Upload video to Google Drive (`Anyone with the link can view`), verify playback in an incognito browser tab, and add link + team details + consolidated AI usage table (including GitHub Spec Kit) into `report/README.md`
- [ ] T013 [US3] Verify `.env`, API keys, and media files are NOT tracked (`git status`, `pytest tests/test_release_safety.py -q`)
- [ ] T014 [US3] Update `## NguyenVanLam-2A202604115` sequentially in `TEAM.md`, run `ruff check . && pytest -q && voice-agent submission-check`, and confirm green GitHub Actions CI on `main`
- [ ] T015 [US3] Confirm all 3 members (`Nguyễn Văn Lâm`, `Nguyễn Duy Hưng`, `Nguyễn Trọng Khiêm`) individually submit `https://github.com/lam2121/K5-L3B-Track3-Day26-NhomBaKhi-VoiceAgent` on LMS before 23:59 GMT+7

## Dependencies & Execution Order

- **T003–T006** start immediately at t=30m in parallel with Track `001` & `002` (zero file overlap).
- **T007–T010** wait for Sync 1 (`001` + `002`) so CP4 tuning runs against the real domain KB.
- **T011–T014** complete CP5 release deliverables without ever modifying `ARCHITECTURE.md` or `docs/EVALUATION.md`.
