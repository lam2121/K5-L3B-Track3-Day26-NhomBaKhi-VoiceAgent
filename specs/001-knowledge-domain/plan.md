# Implementation Plan: Domain Knowledge Base & Agent Persona

**Branch**: `001-knowledge-domain` | **Date**: 2026-12-12 | **Spec**: [spec.md](./spec.md)  
**Owner**: Nguyễn Duy Hưng (`2A202604110`)

## Summary

Choose one verified Vietnamese domain with the team, publish a frozen heading contract in `specs/001-knowledge-domain/contracts/headings.md` within the first 15 minutes of CP2 so Track `002` works concurrently without blocking, then author ≥ 15 voice-optimized FAQ entries in `knowledge/faq.md` and update shared non-secret agent identity defaults in `.env.example`.

## Technical Context

**Language/Version**: Markdown + Python 3.12 (`voice_agent.knowledge`)  
**Primary Dependencies**: `voice_agent.knowledge` (`parse_markdown`, `KnowledgeBase`, unigram/bigram IDF matching with `QUESTION_WEIGHT=1.0`, `ANSWER_WEIGHT=0.6`)  
**Storage**: File-based Markdown (`knowledge/faq.md`)  
**Testing**: `pytest tests/test_knowledge.py -q`, `voice-agent ask "<query>"`  
**Target Platform**: Browser WebRTC voice pipeline (`voice-agent run`) + CI (`ubuntu-latest`)  
**Project Type**: Knowledge base & non-secret configuration track  
**Performance Goals**: Instant offline retrieval; every FAQ entry hits top-1 cleanly when queried naturally  
**Constraints**: No Markdown tables/lists in FAQ answers (spoken TTS); no duplicate headings; zero edits to `eval/questions.json`, `ARCHITECTURE.md`, `src/`, or `tests/`  
**Scale/Scope**: 16–20 FAQ entries (minimum required: 15)

## Constitution Check

- **Principle I (Grounding-First):** Answers in `knowledge/faq.md` are self-contained and factual; no knowledge is placed inside `AGENT_PERSONA`.
- **Principle II (Single-Writer Ownership):** Only edits `knowledge/faq.md`, `.env.example`, `README.md` (optional domain note), and `specs/001-knowledge-domain/`.
- **Principle III (Contract-First Alignment):** Locks `specs/001-knowledge-domain/contracts/headings.md` first and merges alongside `002-eval-and-docs` via `integration/cp2-cp3`.
- **Principle V (Secret Hygiene):** Never alters `OPENAI_API_KEY=sk-replace_me` in `.env.example` and never commits `.env`.

## Project Structure

### Documentation (this feature)

```text
specs/001-knowledge-domain/
├── spec.md
├── plan.md
├── contracts/
│   └── headings.md       # Locked heading contract consumed by Track 002
├── checklists/
│   └── requirements.md
└── tasks.md
```

### Exclusive Owned Files (repository root)

```text
knowledge/
└── faq.md                # ≥ 15 domain FAQ entries (## Heading + plain spoken answer)
.env.example              # Non-secret AGENT_NAME, AGENT_PERSONA, AGENT_GREETING (+ final CP4 defaults)
README.md                 # Optional domain summary section
```

**Structure Decision**: Single-owner file boundary ensures zero merge conflicts with Track `002` (`eval/questions.json`, `ARCHITECTURE.md`, `docs/EVALUATION.md`) and Track `003` (`src/`, `tests/`, `report/README.md`).

## Complexity Tracking

No constitution violations; no extra abstraction layers needed.
