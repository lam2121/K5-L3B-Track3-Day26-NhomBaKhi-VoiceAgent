# K5-L3B-Track3-Day26-NhomBaKhi-VoiceAgent Constitution

## Core Principles

### I. Grounding-First Voice Q&A (NON-NEGOTIABLE)
Every spoken response from the voice agent MUST be grounded strictly in `knowledge/faq.md` retrieved via the `search_knowledge` tool. Out-of-scope questions (`found=false`) MUST receive a polite refusal without fabricating facts, and system prompts MUST enforce concise spoken Vietnamese without Markdown formatting.

### II. Single-Writer File Ownership (Zero-Conflict Collaboration)
To eliminate Git merge conflicts across 3 parallel contributors (`NhomBaKhi`), every deliverable file has exactly ONE exclusive owner per feature track:
- **Track `001-knowledge-domain` — Nguyễn Duy Hưng (`2A202604110`):** Exclusive writer of `knowledge/faq.md`, shared non-secret agent defaults in `.env.example`, domain summary in `README.md`, and `specs/001-knowledge-domain/`.
- **Track `002-eval-and-docs` — Nguyễn Trọng Khiêm (`2A202604109`):** Exclusive writer of `eval/questions.json`, `ARCHITECTURE.md` (including merging Section 4 tuning numbers from Track 003), `docs/EVALUATION.md`, and `specs/002-eval-and-docs/`.
- **Track `003-tuning-and-bonus` — Nguyễn Văn Lâm (`2A202604115`, Trưởng nhóm):** Exclusive writer of `src/voice_agent/*`, `tests/*` (for optional Bonus tasks in `docs/advanced/README.md`), `specs/003-tuning-and-bonus/tuning-results.md`, `report/README.md`, and `specs/003-tuning-and-bonus/`.
- **Shared Roster `TEAM.md`:** MUST only be edited sequentially on `main` (each member updates only their own `## HoVaTen-MSSV` block after pulling latest `main`).
AI coding agents MUST NOT modify files outside the active track's ownership boundary.

### III. Contract-First Knowledge-Eval Alignment
CI test `test_project_eval_set_meets_accuracy` requires every non-null `expect` value in `eval/questions.json` to match an exact `## Heading` string in `knowledge/faq.md` character-for-character, with retrieval accuracy ≥ 80%. Track `001` MUST publish the locked heading list in `specs/001-knowledge-domain/contracts/headings.md` before Track `002` finalizes `eval/questions.json`. Headings MUST NOT be silently renamed after contract lock without updating both `contracts/headings.md` and `eval/questions.json` in an integration PR.

### IV. Real Measurements & Test Integrity
Latency, TTFB, retrieval accuracy, and voice transcripts recorded in `ARCHITECTURE.md`, `docs/EVALUATION.md`, and `specs/003-tuning-and-bonus/tuning-results.md` MUST be measured from real runs (`logs/transcript-*.jsonl`, `voice-agent eval`, `voice-agent run`). Fabricating metrics or transcripts is strictly prohibited per `RULES.md` and `RUBRIC.md`.

### V. Secret Safety & Spec Kit Hygiene
API keys, `.env`, audio recordings, video files, and personal PII in transcripts MUST NEVER be committed (`tests/test_release_safety.py`). Machine-local Spec Kit active-feature state (`.specify/feature.json`) MUST remain gitignored via `.specify/.gitignore`; contributors switching tracks locally MUST rely on `.specify/feature.json` (gitignored) or `SPECIFY_FEATURE_DIRECTORY` environment variable without committing checkout state.

## Technical Constraints & Quality Gates

- **Runtime & Stack:** Python 3.11–3.14 (`pyproject.toml` `requires-python = ">=3.11,<3.15"`), Pipecat WebRTC cascade pipeline (`VAD -> STT -> LLM (+search_knowledge) -> TTS`), `ruff`, and `pytest`.
- **Mandatory Submission Thresholds (`voice-agent submission-check`):**
  - `knowledge/faq.md` ≥ 15 unique `## Heading` entries with non-empty answers.
  - `eval/questions.json` ≥ 15 cases, including ≥ 3 out-of-scope cases (`"expect": null`), and `voice-agent eval` ≥ 80%.
  - `ARCHITECTURE.md` and `docs/EVALUATION.md` contain zero `TODO` tokens outside backticks.
  - `report/README.md` contains a valid public Google Drive demo video link (`https://drive.google.com/file/d/...`) and complete AI tool declaration.
- **CI Gate (`.github/workflows/quality.yml`):** `ruff check .`, `pytest -q`, and `voice-agent eval` MUST pass green on `main`.

## Development Workflow & Integration Rules

1. **Setup Once on `main`:** Leader initializes Spec Kit (`.specify/`, `.agents/skills/`), ratifies this constitution, and seeds `specs/001-*`, `specs/002-*`, `specs/003-*`.
2. **Parallel Feature Branches:** Each member creates their own Git branch (`001-knowledge-domain`, `002-eval-and-docs`, `003-tuning-and-bonus`) and sets `SPECIFY_FEATURE_DIRECTORY` (or `.specify/feature.json`) to their own `specs/00X-*` folder.
3. **CI-Safe Sync 1 (CP2 + CP3 Integration):** Because `knowledge/faq.md` and `eval/questions.json` are cross-checked by CI, branches `001-knowledge-domain` and `002-eval-and-docs` MUST be combined via an `integration/cp2-cp3` branch before merging into `main` so `main` never turns red.
4. **Sequential Handoff for CP4 → CP5:** Track `003` runs voice tuning against merged `main` (in local gitignored `.env`), writes raw results to `specs/003-tuning-and-bonus/tuning-results.md`, and merges Bonus + `report/README.md`; Track `002` pulls `main`, integrates tuning table into `ARCHITECTURE.md` Section 4, and completes live voice evaluation in `docs/EVALUATION.md`.
5. **Individual LMS Submission:** All 3 members submit the same repository URL (`https://github.com/lam2121/K5-L3B-Track3-Day26-NhomBaKhi-VoiceAgent`) individually on LMS before 23:59 GMT+7.

## Governance

This constitution supersedes ad-hoc prompts and individual workflow preferences for all Spec Kit commands (`/speckit-specify`, `/speckit-clarify`, `/speckit-plan`, `/speckit-tasks`, `/speckit-analyze`, `/speckit-implement`, `/speckit-converge`). Amendments require team consensus and an explicit version bump (`MAJOR.MINOR.PATCH`) recorded below. Every PR review MUST verify File Ownership compliance and green local/CI checks (`ruff check . && pytest -q`).

**Version**: 1.0.0 | **Ratified**: 2026-12-12 | **Last Amended**: 2026-12-12
