# Feature Specification: Pipeline Tuning, Advanced Bonus & Demo Release

**Feature Branch**: `003-tuning-and-bonus`  
**Owner**: Nguyễn Văn Lâm (`2A202604115` — Trưởng nhóm)  
**Created**: 2026-12-12  
**Status**: Ready for Planning  
**Input**: User description: "CP4, Bài nâng cao (Bonus +10đ), quay video demo 1–2 phút và hoàn thiện report/README.md + kiểm tra submission-check/CI cho cả nhóm."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Implement & Test Advanced Bonus Feature Independently (Priority: P1)

As the Engineering & Release lead, I want to implement at least one advanced enhancement (recommended: automated turn-latency measurement in transcripts plus summary reporting) with dedicated automated tests right from the start of the lab, without blocking or conflicting with the Knowledge Base and Evaluation tracks.

**Why this priority**: Earns up to +10 bonus points, directly speeds up CP4 latency measurement, and stays 100% isolated inside code/test files owned exclusively by Track `003`.

**Independent Test**: Run unit tests and linting on the new module independently against sample/mock transcripts without needing the final domain KB.

**Acceptance Scenarios**:

1. **Given** the starter voice pipeline, **When** the advanced feature is implemented with unit tests, **Then** existing pipeline behavior remains intact and all unit/lint checks pass.
2. **Given** a recorded session transcript, **When** running the latency summary command (if Option C selected), **Then** average and p90 response latencies are computed accurately from real frame timestamps.

---

### User Story 2 - Systematic Voice Parameter Tuning (CP4) (Priority: P1)

As a voice systems engineer, I want to benchmark at least 3 distinct configurations against the baseline (changing one variable at a time across ≥ 5 identical spoken questions) and record real latency, interruption frequency, and answer accuracy, so the team selects an optimal configuration with clear trade-off justification.

**Why this priority**: Worth 20/100 rubric points (`Tuning có số liệu`); directly improves end-to-end voice responsiveness for the demo and final evaluation.

**Independent Test**: Review `tuning-results.md` to confirm baseline + ≥ 3 real parameter runs with measured latencies, interruption counts, correctness counts, and final chosen parameter values.

**Acceptance Scenarios**:

1. **Given** the merged domain knowledge base, **When** running baseline plus ≥ 3 tuning experiments locally, **Then** every experiment asks the same ≥ 5 spoken questions and captures real TTFB/turn latency.
2. **Given** the measured comparison table, **When** selecting the winning configuration, **Then** the rationale clearly explains the trade-off between response speed, interruptions, and answer quality.

---

### User Story 3 - Demo Video, AI Usage Report & Release Gate (Priority: P1)

As the team leader, I want a verified 1–2 minute screen+audio demo video covering all three required scenarios, an accurate AI usage declaration, and passing automated submission/CI checks so all 3 team members can safely submit the repository link on LMS.

**Why this priority**: Demo video alone is 25/100 points and submission/CI checks protect 15/100 Repo Quality points across all 3 members.

**Independent Test**: Open the Google Drive link in an incognito browser to confirm playback of all 3 scenarios, verify AI usage table completeness, and verify local/CI checks report ready for submission.

**Acceptance Scenarios**:

1. **Given** the finalized tuning configuration, **When** recording the 1–2 minute demo video, **Then** it shows: (1) a grounded correct answer, (2) a polite out-of-scope refusal, and (3) a barge-in interruption.
2. **Given** all branches are merged to `main`, **When** running the pre-submission and CI checks, **Then** every check passes with zero secret leaks and zero tracked `.env` or media files.

### Edge Cases

- What happens if local tuning edits `.env`? Since `.env` is gitignored, local tuning never creates Git conflicts; only non-secret final defaults are shared for `.env.example` or documented in `tuning-results.md`.
- What happens if Track `003` modifies `ARCHITECTURE.md` directly while Track `002` is editing it? Merge conflict occurs. Track `003` therefore writes raw results to `specs/003-tuning-and-bonus/tuning-results.md` for clean handoff.
- What happens if the Google Drive link is restricted or formatted wrong? Automated checks fail or 0/25 points are awarded for demo.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Track `003` MUST implement at least one advanced feature from `docs/advanced/README.md` (default recommendation: Option C automated latency observer + CLI report; alternative: Option A/B/D) accompanied by passing unit tests and before/after comparison data.
- **FR-002**: Track `003` MUST test baseline + ≥ 3 parameter configurations (e.g., `VAD_STOP_SECS`, `LLM_MODEL`, `LLM_MAX_TOKENS`, `TTS_VOICE`/`TTS_SPEED`, `ALLOW_INTERRUPTIONS`) using ≥ 5 consistent spoken questions per config.
- **FR-003**: Real measured tuning numbers and chosen configuration trade-offs MUST be recorded in `specs/003-tuning-and-bonus/tuning-results.md` without fabricating values.
- **FR-004**: A 1–2 minute demo video (screen + voice audio) showing correct grounded answer, out-of-scope refusal, and barge-in interruption MUST be uploaded to Google Drive with public view permission and linked in `report/README.md`.
- **FR-005**: `report/README.md` MUST declare all AI tools used across all 3 team members (including Spec Kit / AI coding assistants) and which parts they assisted with.
- **FR-006**: Track `003` MUST coordinate final sequential `TEAM.md` updates and verify green CI + `voice-agent submission-check`.

### Key Entities

- **Tuning Experiment Run**: A `(config_diff, avg_latency_s, interruptions_count, correct_ratio, notes)` record from real spoken tests.
- **Latency Observer / Bonus Artifact**: Isolated source code and unit test addition delivering measurable improvement.
- **Submission Report**: `report/README.md` binding team identity, Google Drive demo link, and AI usage disclosure.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Bonus feature passes all unit tests and code quality checks without breaking existing tests.
- **SC-002**: Tuning table contains Baseline + ≥ 3 real configurations tested on ≥ 5 identical spoken questions each.
- **SC-003**: Google Drive video link validates under automated regex check and plays cleanly in an incognito browser session.
- **SC-004**: Final merged `main` passes `ruff check .`, `pytest -q`, `voice-agent submission-check`, and GitHub Actions CI.

## Assumptions

- Track `003` can start Bonus coding/testing immediately at t=30m independently of domain KB authoring.
- Real CP4 tuning runs begin as soon as Sync 1 (`001` + `002`) merges to `main`.
- Video/audio files are NEVER committed to Git (only the Google Drive share URL goes into `report/README.md`).
