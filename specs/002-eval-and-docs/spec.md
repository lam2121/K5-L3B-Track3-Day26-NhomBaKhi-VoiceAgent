# Feature Specification: Evaluation Suite, Architecture & Voice E2E Report

**Feature Branch**: `002-eval-and-docs`  
**Owner**: Nguyễn Trọng Khiêm (`2A202604109`)  
**Created**: 2026-12-12  
**Status**: Ready for Planning  
**Input**: User description: "CP3 & CP5 — Xây dựng bộ đánh giá ≥ 15 câu (≥ 3 ngoài phạm vi, đạt ≥ 80%), hoàn thiện ARCHITECTURE.md và đánh giá giọng nói E2E trong docs/EVALUATION.md từ transcript thật."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Offline Retrieval Benchmark & Out-of-Scope Coverage (Priority: P1)

As a QA & Evaluation lead, I want an automated benchmark of at least 15 realistic Vietnamese questions (including synonyms, unaccented text, conversational phrasing, and at least 3 out-of-scope questions), so we objectively verify grounding accuracy ≥ 80% before live voice testing.

**Why this priority**: Mandatory gate for CP3, CI verification, and 25/100 Grounding rubric points.

**Independent Test**: Run offline evaluation against the frozen heading contract and knowledge base and verify ≥ 80% accuracy with ≥ 15 cases (≥ 3 out-of-scope).

**Acceptance Scenarios**:

1. **Given** the locked heading contract from Track `001`, **When** authoring the evaluation suite, **Then** every in-scope expected answer matches an exact heading in the contract and paraphrases the question naturally instead of copying headings verbatim.
2. **Given** ≥ 3 clearly unrelated out-of-scope questions, **When** evaluated, **Then** they expect `null` (not found) so hallucination/false-positive retrieval is caught.

---

### User Story 2 - Complete System Architecture Record (Priority: P2)

As a grader or future maintainer, I want a complete, accurate architecture record documenting the voice pipeline, chosen component configuration, grounding safeguards, tuning experiment results, failure policies, and reproducibility details with zero remaining `TODO` placeholders.

**Why this priority**: Worth 15/100 rubric points (`ARCHITECTURE.md` + `EVALUATION.md`) and required by automated submission checks.

**Independent Test**: Scan `ARCHITECTURE.md` to confirm zero `TODO` items remain outside backticks and all sections accurately match the team's final pipeline and Track `003`'s measured tuning results.

**Acceptance Scenarios**:

1. **Given** the team's chosen domain and pipeline, **When** Sections 1, 2, 3, 5, and 6 are drafted concurrently during CP2–CP3, **Then** they stay free of merge conflicts with Track `001` and Track `003`.
2. **Given** Track `003` completes tuning experiments and hands off measured results, **When** Section 4 is integrated, **Then** the table includes baseline plus ≥ 3 real tuning configurations and a reasoned conclusion.

---

### User Story 3 - Live End-to-End Voice Evaluation & Error Analysis (Priority: P1)

As a team preparing final submission, I want every evaluation question spoken live through the browser voice interface using the finalized configuration, with STT transcriptions, bot responses, grounding verdicts, real latency, and top-3 root-cause error analyses recorded from actual session logs.

**Why this priority**: Mandatory CP5 deliverable; proves end-to-end voice grounding and error diagnosis across STT, retrieval, prompt, and TTS.

**Independent Test**: Confirm `docs/EVALUATION.md` has zero `TODO` placeholders, covers all evaluation questions, matches real session transcript logs, and summarizes accurate metrics.

**Acceptance Scenarios**:

1. **Given** the merged knowledge base and locked tuning config, **When** speaking all ≥ 15 questions into the voice UI, **Then** session logs capture real user STT and assistant responses.
2. **Given** the captured logs and offline eval output, **When** compiling `docs/EVALUATION.md`, **Then** every row reflects real observed behavior and identifies at least 3 concrete issues/observations across STT, retrieval, prompt, or TTS.

### Edge Cases

- What happens if an evaluation question copies the exact heading words? It fails the CP3 requirement to test natural phrasing (synonyms, colloquialisms, unaccented text).
- What happens if `eval/questions.json` is merged to `main` before `knowledge/faq.md` has matching headings? CI rejects the PR because of strict heading equality checks.
- What happens if personal information appears in spoken session logs? Must be scrubbed before quoting excerpts in `docs/EVALUATION.md`.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The evaluation dataset MUST include at least 15 questions (recommended 16–20), with at least 3 out-of-scope questions expecting `null`.
- **FR-002**: In-scope questions MUST avoid copying heading strings verbatim, testing Vietnamese synonyms, casual spoken phrasing, and unaccented variations.
- **FR-003**: Every non-null `expect` value MUST match a locked heading from `specs/001-knowledge-domain/contracts/headings.md` verbatim.
- **FR-004**: `ARCHITECTURE.md` MUST document overview, selected component table, grounding/safety rules, failure policies, reproducibility environment, and the ≥ 3-config tuning table from Track `003` with zero `TODO` left.
- **FR-005**: `docs/EVALUATION.md` MUST contain offline eval output, a full spoken-voice results table sourced from real session transcript logs, summary metrics, and 3 concrete error analyses with zero `TODO` left.
- **FR-006**: If Bonus work from Track `003` adds capabilities or metrics, `ARCHITECTURE.md` and `docs/EVALUATION.md` MUST include the before/after impact accurately.

### Key Entities

- **Evaluation Case**: A `(question, expect)` test item targeting either one exact KB heading or `null` (out-of-scope).
- **Architecture Record**: Living system blueprint and decision log (`ARCHITECTURE.md`).
- **Voice Evaluation Report**: End-to-end spoken benchmark log and error diagnosis (`docs/EVALUATION.md`).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Offline retrieval accuracy reaches ≥ 80% on `eval/questions.json` (≥ 15 cases, ≥ 3 out-of-scope).
- **SC-002**: `ARCHITECTURE.md` and `docs/EVALUATION.md` both contain 0 remaining `TODO` placeholders.
- **SC-003**: 100% of spoken evaluation table entries trace back to real transcript sessions without fabricated metrics.
- **SC-004**: Zero Git conflicts with Track `001` and Track `003`.

## Assumptions

- Track `002` waits for Track `001`'s `headings.md` contract before locking `expect` strings, while drafting `ARCHITECTURE.md` Sections 1, 3, and 5 immediately.
- Track `002` owns writing Section 4 into `ARCHITECTURE.md` once Track `003` delivers verified numbers in `specs/003-tuning-and-bonus/tuning-results.md`.
