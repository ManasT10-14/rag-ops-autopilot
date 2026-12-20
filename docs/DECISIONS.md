# Decisions — choices and why we made them

Keep this file short. An architecture decision record (ADR) is a note about an important choice, not a daily essay. Only add a new one for a material decision (e.g., database choice, identity rules, adapter boundary). A proposal is not an accepted decision until you personally review it.

## ADR-001 — Start with a deterministic local reference

- Status: ACCEPTED.
- Problem: a full production RAGOps stack is too large for a first learning month.
- Options: use plain Python with local synthetic data; immediately integrate AdvancedRag; build a multi-service stack from day one.
- Decision: start with a plain-Python, deterministic local reference using synthetic data. Keep the reference for regression testing after integrating a real RAG application.
- Why: deterministic behavior makes failures reproducible and easier to debug. Minimal dependencies let us verify the core reliability workflow independently of LLM variability and external services.
- Trade-off: synthetic prototype evidence cannot establish real LLM or production performance.
- Revisit when: the end-to-end local slice passes and the adapter contract is tested. Add LangChain, LangGraph, real embeddings, vector databases, or other dependencies only when a specific requirement justifies them.
- Accepted by / date: Manas, 13 December 2026.

## D01 — Product decisions for the four-week NovaCart pilot

**Accepted by Manas on 13 December 2026.**

1. **Refund answers** (`B16`, `C04`, `S18`). Give the applicable refund window and cite the policy revision when the order details establish that the refund policy applies.
2. **Missing purchase date** (`C13`, `F09`, `S18`). Ask “Could you provide your purchase date so I can determine which refund policy applies to your order?” Wait for the date before giving a refund window.
3. **Mandatory gift-card check** (`D01–D04`, `K03–K04`, `K07–K08`, `K10`, `S29`, `S67`, `S71`). The [G1 gift-card case (Q7)](plans/SHARED_EXAMPLE.md) is required for simulated release in this pilot. G1 makes a question answerable even if it has no historical citation to G1. The release gate checks for a result on the exact candidate independently of which tests impact analysis selected.

| Gift-card check on the candidate | Gate outcome |
|---|---|
| Skipped (`NOT_RUN`) | `HOLD` for missing evidence, assuming no hard failure. |
| Failed | `REJECT`. |
| Passed | `ELIGIBLE` only when all other required evidence passes and valid human approval matches the exact candidate. |

Freeze the mandatory test set before candidate evaluation. A candidate's results cannot change which checks it is required to pass. In the long-term product, make mandatory and audit-only sets configurable according to risk, business requirements, and the scope of the change.

## ADR-002 — Revision identity and immutability

- Status: ACCEPTED.
- Problem: distinguish policy identity, identical content and changes to policy applicability while preserving historical versions.
- Options: mutable dictionaries, frozen Python dataclasses, or an external validation library.
- Decision: a frozen `DocumentRevision` dataclass using the existing Python standard library. Calculate `content_hash` from SHA-256 of the exact UTF-8 text. Calculate `revision_id` from SHA-256 of canonical UTF-8 JSON (sorted keys, compact separators) containing `doc_id`, `content_hash`, `valid_from`, `valid_to`, `scope`, `source_id`, `owner`, `authority`, `authorized`, and `supersedes` in its declared tuple order. A source ID identifies a stable source; a filename and `observed_at` are outside revision identity. D06 will preserve the original observation record when a matching revision is reingested.
- Time and validation: use explicit canonical `YYYY-MM-DD` dates, known validity intervals with inclusive starts and exclusive ends, and a required observation date. An explicit `valid_from=None` preserves an unknown effective date; `valid_to=None` denotes an open end. Reject malformed dates, empty or missing required identity/scope fields, and invalid intervals. Never infer effective dates or authority. Store explicitly declared supersession references as an immutable tuple of revision IDs. The order in which revisions are observed does not establish supersession.
- Why: explicit fields, stable identities and immutable values help retain the evidence for historical answers. The model requires no new dependency.
- Trade-off: the pilot uses date precision, explicit scope and authority labels, and simple validation. Eligibility, authority ranking, registry deduplication, rename workflow and persistence require later tickets.
- Relevant tests / spec IDs: `tests/test_models.py`; B04–B06, B09–B10, model prerequisites of S02–S04.
- Accepted by / date: Manas, 19 December 2026, following review of the model contract and test-first results.

## ADR-003 — SQLite persistence with a portable registry contract

- Status: ACCEPTED, 20 December 2026.
- Problem: Preserve immutable NovaCart revision history across restarts while keeping the four-week pilot reproducible on the laptop, Codespaces and Codex Cloud.
- Options: Standard-library SQLite, PostgreSQL with a local pgvector-enabled Docker image and a Python driver, or the existing in-memory registry with restart persistence deferred.
- Decision: Use file-backed SQLite for D10, keeping the in-memory registry available. A separate storage implementation will expose the existing `register`, `get`, `history` and `len` behavior, with explicit connection closing. Persist all revision fields, including the original observation, stable IDs, hashes and ordered supersession references. Use a document primary key, a revision-to-document foreign key, a unique revision ID and an independent registration-order key. Bind SQL parameters and commit each registration atomically.
- Why: SQLite 3.53.4 is available through the existing Python 3.15.3 environment. PostgreSQL and Docker clients are installed locally, but the Docker engine was unreachable and Psycopg was absent during the read-only check. SQLite supports the current relational requirements without an additional dependency or service.
- Migration condition: Manas approved SQLite on the condition that a later PostgreSQL migration is straightforward, with a one-day engineering target once the database environment and driver are ready. Keep storage-specific SQL and connection handling in the persistence module, preserve the database-independent model and resolver, and use shared registry behavior tests that can be run against a future backend by replacing the storage fixture. A migration must preserve all revision values, IDs, hashes, original observations, document relationships and registration order. Verify row counts and the same registry and resolver contract against the migrated data. The one-day target is an estimate for a small schema and needs reassessment as future storage features grow. PostgreSQL migration and its duration are unverified.
- Trade-off: Each environment recreates its local synthetic database from repository fixtures. PostgreSQL/pgvector remains the intended option to revisit when an approved requirement justifies a database service or vector search.
- Relevant tests / spec IDs: `tests/test_persistence.py`, `tests/test_registry.py`, `tests/test_resolver.py`; B04–B06, S02–S04 and preparation for B20.
- Accepted by / date: Manas, 20 December 2026, after the database comparison and owner exercise.

## ADR template (copy only when you need a decision)

- ID and title:
- Date / status (PROPOSED / ACCEPTED / SUPERSEDED):
- Problem:
- Two or more options:
- Decision and why:
- Downside / limitation:
- What would make us reconsider:
- Relevant tests / spec IDs:
- Accepted by / date:

Suggested future decisions (not yet accepted): D18 selection budget; D25 gate rules. Fill them only after you actually understand the options.
