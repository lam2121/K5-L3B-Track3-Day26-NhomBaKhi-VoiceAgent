---
description: "Task list for Track 001 (Nguyễn Duy Hưng — 2A202604110)"
---

# Tasks: Domain Knowledge Base & Agent Persona

**Input**: Design documents from `/specs/001-knowledge-domain/`  
**Owner**: Nguyễn Duy Hưng (`2A202604110`)  
**Prerequisites**: [plan.md](./plan.md), [spec.md](./spec.md), [headings.md](./contracts/headings.md)

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Maps to User Story (`[US1]`, `[US2]`, `[US3]`)

## Phase 1: Setup (Shared CP1 Baseline)

- [ ] T001 Pull latest `main`, create local `.venv`, run `python -m pip install -e ".[dev]"`, copy `.env.example` to `.env`, and verify `voice-agent check --online` and `voice-agent run` in `E:\Projects\Lab26Vinuni\K5-L3B-Track3-Day26-NhomBaKhi-VoiceAgent`
- [ ] T002 Checkout feature branch `001-knowledge-domain` and set `$env:SPECIFY_FEATURE_DIRECTORY = "specs/001-knowledge-domain"`

---

## Phase 2: Foundational (Team Domain Agreement)

- [ ] T003 Agree with Nguyễn Trọng Khiêm and Nguyễn Văn Lâm on the single Vietnamese domain and scope boundaries (10 min sync)

**Checkpoint**: Domain selected — heading contract authoring begins immediately.

---

## Phase 3: User Story 1 - Lock Canonical Question Headings Contract (Priority: P1) 🎯 MVP

**Goal**: Publish ≥ 15 unambiguous `## Heading` entries early so Track `002` can build `eval/questions.json` in parallel.

**Independent Test**: Verify `specs/001-knowledge-domain/contracts/headings.md` contains ≥ 15 unique headings with distinct keywords and zero duplicates.

- [ ] T004 [US1] Draft 16–20 distinct Vietnamese FAQ question headings and mark **Status: LOCKED** in `specs/001-knowledge-domain/contracts/headings.md`
- [ ] T005 [US1] Push `specs/001-knowledge-domain/contracts/headings.md` (or share via PR/fast-forward to `main`) within first 15 minutes of CP2 so Track `002` unblocks

**Checkpoint**: Headings locked; Track `002` can author `eval/questions.json` while Track `001` writes full answers.

---

## Phase 4: User Story 2 - Author Grounded Voice-Friendly Knowledge Base (Priority: P1)

**Goal**: Write ≥ 15 accurate, spoken-friendly answers in `knowledge/faq.md` matching the locked headings.

**Independent Test**: Run `pytest tests/test_knowledge.py -q` and `voice-agent ask "<query>"` for representative topics.

- [ ] T006 [US2] Replace starter entries with ≥ 15 domain `## Heading` entries (matching `specs/001-knowledge-domain/contracts/headings.md` character-for-character) and plain-text Vietnamese answers in `knowledge/faq.md`
- [ ] T007 [US2] Verify no Markdown formatting (`*`, `-` bullets, tables) inside answers and enrich synonyms inside answers where helpful in `knowledge/faq.md`
- [ ] T008 [US2] Run `pytest tests/test_knowledge.py -q` and test ≥ 10 queries via `voice-agent ask "<câu hỏi>"` to verify ranking against `knowledge/faq.md`

**Checkpoint**: `knowledge/faq.md` passes all parsing and retrieval smoke checks.

---

## Phase 5: User Story 3 - Align Agent Persona, Greeting & Domain Overview (Priority: P2)

**Goal**: Configure domain-specific non-secret identity defaults without embedding facts in persona.

**Independent Test**: Run `voice-agent check` and verify `AGENT_NAME`, `AGENT_GREETING`, and `AGENT_PERSONA` render cleanly.

- [ ] T009 [P] [US3] Update `AGENT_NAME`, `AGENT_GREETING`, and `AGENT_PERSONA` (keeping `OPENAI_API_KEY=sk-replace_me`) in `.env.example`
- [ ] T010 [P] [US3] Optionally summarize chosen domain in `README.md`

---

## Phase 6: Integration & Polish

- [ ] T011 Run `ruff check .` and `pytest tests/test_knowledge.py tests/test_release_safety.py -q` on `001-knowledge-domain`
- [ ] T012 Coordinate Sync 1 merge of `001-knowledge-domain` + `002-eval-and-docs` via `integration/cp2-cp3` to `main` so `voice-agent eval` passes ≥ 80% on CI
- [ ] T013 After CP4 tuning freezes, update non-secret winning defaults (if changed) in `.env.example` and complete `## NguyenDuyHung-2A202604110` sequentially in `TEAM.md`

## Dependencies & Execution Order

- **T004–T005** MUST complete first inside CP2 to unblock Track `002` (`T004` of `002-eval-and-docs`).
- **T006–T010** run completely in parallel with Track `002` (`eval/questions.json`, `ARCHITECTURE.md`) and Track `003` (Bonus code/tests).
- **T012** merges jointly with Track `002` so CI `test_project_eval_set_meets_accuracy` passes immediately on `main`.
