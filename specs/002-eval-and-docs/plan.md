# Implementation Plan: Evaluation Suite, Architecture & Voice E2E Report

**Branch**: `002-eval-and-docs` | **Date**: 2026-12-12 | **Spec**: [spec.md](./spec.md)  
**Owner**: Nguyễn Trọng Khiêm (`2A202604109`)

## Summary

Build the offline evaluation suite (`eval/questions.json`) against the locked heading contract from Track `001` (`contracts/headings.md`) while drafting `ARCHITECTURE.md` Sections 1, 2, 3, 5, and 6 in parallel. Combine with Track `001` on `integration/cp2-cp3` for a green CI Sync 1, then integrate Track `003`'s verified CP4 tuning numbers into `ARCHITECTURE.md` Section 4 and execute live spoken end-to-end tests across all questions to complete `docs/EVALUATION.md`.

## Technical Context

**Language/Version**: JSON + Markdown + Python 3.12 (`voice_agent.evaluation`)  
**Primary Dependencies**: `voice_agent.evaluation`, `voice-agent eval`, Pipecat WebRTC runner (`voice-agent run`) + `logs/transcript-*.jsonl`  
**Storage**: `eval/questions.json`, `ARCHITECTURE.md`, `docs/EVALUATION.md`  
**Testing**: `pytest tests/test_evaluation.py -q`, `voice-agent eval`, `voice-agent submission-check`  
**Target Platform**: Offline CLI + Chrome/Edge WebRTC voice client  
**Project Type**: Evaluation dataset & technical documentation track  
**Performance Goals**: Offline retrieval accuracy ≥ 80% (`>= 15` cases, `>= 3` `"expect": null`)  
**Constraints**: Exact character match between non-null `"expect"` and `contracts/headings.md`; zero `TODO` remaining; zero fabricated transcripts/latencies; never touch `knowledge/faq.md`, `src/`, `tests/`, or `report/README.md`  
**Scale/Scope**: 16–20 evaluation questions covering full domain + ≥ 3 out-of-scope cases

## Constitution Check

- **Principle II (Single-Writer Ownership):** Exclusive owner of `eval/questions.json`, `ARCHITECTURE.md`, `docs/EVALUATION.md`, and `specs/002-eval-and-docs/`.
- **Principle III (Contract-First Alignment):** Reads `specs/001-knowledge-domain/contracts/headings.md` without editing `knowledge/faq.md`; merges via `integration/cp2-cp3` with Track `001` so `test_project_eval_set_meets_accuracy` passes CI on `main`.
- **Principle IV (Real Measurements):** All rows in `docs/EVALUATION.md` come strictly from live `logs/transcript-*.jsonl` sessions and real `voice-agent eval` output; Section 4 in `ARCHITECTURE.md` copies verified numbers from `specs/003-tuning-and-bonus/tuning-results.md`.

## Project Structure

### Documentation (this feature)

```text
specs/002-eval-and-docs/
├── spec.md
├── plan.md
├── checklists/
│   └── requirements.md
└── tasks.md
```

### Exclusive Owned Files (repository root)

```text
eval/
└── questions.json        # ≥ 15 eval cases (≥ 3 with "expect": null)
ARCHITECTURE.md           # Sections 1–6 (0 TODOs; Section 4 integrated from Track 003)
docs/
└── EVALUATION.md         # Offline eval + spoken voice test table + summary + 3 error analyses (0 TODOs)
```

**Structure Decision**: Deferring `ARCHITECTURE.md` Section 4 write until Track `003` completes `tuning-results.md` guarantees zero merge conflicts on `ARCHITECTURE.md`.

## Complexity Tracking

No constitution violations; no extra abstraction layers needed.
