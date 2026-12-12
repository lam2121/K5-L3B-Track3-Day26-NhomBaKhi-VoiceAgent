# Feature Specification: Domain Knowledge Base & Agent Persona

**Feature Branch**: `001-knowledge-domain`  
**Owner**: Nguyễn Duy Hưng (`2A202604110`)  
**Created**: 2026-12-12  
**Status**: Ready for Planning  
**Input**: User description: "CP2 — Chọn domain, viết knowledge base ≥ 15 mục, tinh chỉnh persona/greeting phù hợp giọng nói tiếng Việt và chốt hợp đồng heading cho Track 002."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Lock Domain Scope & Canonical Question Headings Contract (Priority: P1)

As the team's Knowledge Base owner, I need to choose one clear Vietnamese domain (with team agreement) and publish a frozen list of at least 15 distinct FAQ question headings before writing long answers, so that the Evaluation owner (`002-eval-and-docs`) can write matching test cases in parallel without merge conflicts or CI mismatches.

**Why this priority**: Unblocks Track `002` immediately within the first 15 minutes of CP2 and eliminates the highest-risk cross-file failure in the lab.

**Independent Test**: Verify the heading contract contains at least 15 unique, unambiguous Vietnamese question headings with clear topic coverage and zero duplicate titles.

**Acceptance Scenarios**:

1. **Given** the team selects a single domain, **When** the canonical heading contract is published, **Then** it lists ≥ 15 unique question titles covering core topics of that domain.
2. **Given** two questions cover nearby subtopics, **When** reviewing the heading list, **Then** each heading uses distinct keywords so retrieval does not confuse them.

---

### User Story 2 - Author Grounded, Voice-Friendly Vietnamese Knowledge Base (Priority: P1)

As a voice agent end-user, I want every answer in the knowledge base to be accurate, concise, self-contained, and written in natural spoken Vietnamese (without raw Markdown syntax), so the agent speaks clearly and never fabricates facts.

**Why this priority**: Core grading criterion (25/100 points for Grounding + mandatory submission gate of ≥ 15 KB entries).

**Independent Test**: Parse the knowledge base and query each topic via text lookup to confirm every heading returns a valid, accurate, voice-ready answer.

**Acceptance Scenarios**:

1. **Given** the locked heading list, **When** all ≥ 15 answers are written, **Then** every heading has a non-empty, factual answer free of Markdown tables, bullet symbols, or code fences.
2. **Given** a user asks a question using common Vietnamese synonyms or unaccented text, **When** searching the knowledge base, **Then** the target entry ranks first above the minimum threshold.

---

### User Story 3 - Align Agent Persona, Greeting & Domain Overview (Priority: P2)

As a first-time caller connecting to the voice agent, I want the assistant to introduce itself with a domain-appropriate name, tone, and welcome greeting so the interaction feels coherent and helpful.

**Why this priority**: Required by CP2 and shapes every live voice demo and evaluation session.

**Independent Test**: Verify shared non-secret agent defaults reflect the selected domain name, persona, and greeting without embedding knowledge facts inside the persona prompt.

**Acceptance Scenarios**:

1. **Given** the domain is chosen, **When** the agent connects to a user session, **Then** the configured name, greeting, and persona match the domain and remain concise (1–2 sentences).

### Edge Cases

- What happens if two headings share almost identical wording? Retrieval confidence splits between them and accuracy drops below 80%.
- What happens if an entry has a heading with an empty answer or duplicate heading? Automated validation rejects the entire knowledge base.
- What happens if a heading is edited after Track `002` starts writing evaluation cases? Evaluation verification fails unless the heading contract and evaluation dataset are updated together.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The knowledge base MUST cover a single real-world Vietnamese domain agreed by the team (not copied from `docs/examples/`).
- **FR-002**: The knowledge base MUST contain at least 15 unique entries (recommended 16–20 for coverage margin), each with a clear `## Question` heading and non-empty answer.
- **FR-003**: A frozen heading contract MUST be published first so Track `002` can construct evaluation cases concurrently without waiting for full answer prose.
- **FR-004**: Answers MUST be written in plain spoken Vietnamese (short sentences, numbers/times spelled or cleanly readable, no Markdown formatting) suitable for text-to-speech playback.
- **FR-005**: Headings and answer bodies MUST include natural Vietnamese keywords/synonyms likely to be spoken by users so keyword retrieval succeeds without lowering quality.
- **FR-006**: Shared non-secret agent identity defaults (name, language, greeting, persona) MUST be updated to fit the domain while keeping factual knowledge exclusively in the knowledge base.

### Key Entities

- **Knowledge Entry**: A `(question_heading, spoken_answer)` pair representing one atomic verifiable fact in the domain.
- **Heading Contract**: The immutable list of exact `question_heading` strings shared between Track `001` and Track `002`.
- **Agent Persona Profile**: Non-secret greeting, name, language, and conversational tone settings.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Heading contract published within 15 minutes of starting CP2 with ≥ 15 unique headings.
- **SC-002**: Knowledge base passes structural parsing with 0 errors and ≥ 15 entries.
- **SC-003**: All 15+ entries return as the top retrieval result when queried by representative phrasing in offline checks.
- **SC-004**: Zero Git conflicts with Track `002` or Track `003` (zero edits outside Track `001`'s owned files).

## Assumptions

- Track `001` owns the canonical wording of headings; if Track `002` discovers a retrieval mismatch during eval, Track `001` updates the answer keywords (or coordinates a joint heading edit before Sync 1).
- Domain facts come from verified public/course materials; no copyrighted or private PII is included.
