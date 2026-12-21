# Development Backlog

This prioritized backlog starts from the current FastAPI/SQLAlchemy starter and the draft project proposal. The product domain and functional requirement IDs have not yet been agreed. Items that depend on domain behavior therefore reference the relevant requirement as **TBD**; replace these references with stable `FR-###` IDs after completing the requirements specification.

Priority 1 is foundational and should be completed first. Priorities 2–8 follow the proposed first vertical slice. Reorder them when the team approves scope.

| ID | Priority | Task and completion criteria | Related requirement(s) | Expected module / milestone |
| --- | --- | --- | --- | --- |
| B-01 | 1 | **Choose and scope the product.** Agree on the primary user, problem, release goal, and a small set of in-scope workflows. Record the decisions and explicit out-of-scope items in the proposal and SRS; have the team review the result. | TBD (establishes candidate FRs) | Requirements milestone; `docs/project-proposal.md`, `docs/requirements.md` |
| B-02 | 2 | **Write testable requirements and use cases.** Replace SRS prompts for the selected release with prioritized functional requirements, acceptance criteria, user roles, key use cases, data needs, and relevant non-functional requirements. Check that every in-scope workflow maps to at least one stable FR ID. | TBD (defines FR IDs) | Requirements milestone; `docs/requirements.md` |
| B-03 | 3 | **Design the first workflow and data model.** For the highest-priority workflow, document its request/response contract, validation and failure behavior, service responsibilities, ORM entities, relationships, and integrity constraints. Update the architecture diagram and decision log to match the design. | Selected workflow FR ID(s), TBD | Design milestone; `docs/architecture.md` |
| B-04 | 4 | **Implement domain persistence.** Add SQLAlchemy 2.x model(s) for the designed workflow under `app/models/`, including declared keys, relationships, and constraints. Establish a repeatable schema setup approach for local development and tests, and verify constraints with database tests. | Selected data-related FR ID(s), TBD | Persistence milestone; `app/models/`, `app/database/`, `tests/` |
| B-05 | 5 | **Implement request and response schemas.** Add Pydantic schemas under `app/schemas/` for the workflow’s accepted input and returned data. Enforce documented field constraints and ensure API responses do not expose ORM objects directly. Add schema validation tests for valid and invalid inputs. | Selected workflow FR ID(s), TBD | API contract milestone; `app/schemas/`, `tests/` |
| B-06 | 6 | **Implement the workflow service.** Add service logic under `app/services/` for the documented business rules and persistence operations. Keep HTTP concerns out of the service, define transaction/error behavior, and add focused tests for normal and rule-failure cases. | Selected workflow FR ID(s), TBD | Service milestone; `app/services/`, `tests/` |
| B-07 | 7 | **Expose the workflow through the API.** Add route(s) under `app/api/`, inject the database dependency where needed, connect routes to schemas and service functions, and register the router in `app/main.py`. Verify documented success and error status codes with API tests. | Selected workflow FR ID(s), TBD | API milestone; `app/api/`, `app/main.py`, `tests/` |
| B-08 | 8 | **Verify and document the end-to-end slice.** Add or complete integration tests covering the workflow through HTTP and an isolated test database, including persistence and invalid-request behavior. Update README usage instructions, architecture traceability, and the AI development journal for substantial AI-assisted work. | All implemented FR IDs, TBD | Verification and handoff milestone; `tests/`, `README.md`, `docs/architecture.md`, `docs/ai-development-journal.md` |

## Backlog maintenance

- Keep priorities aligned with the approved release scope; do not treat the order as a fixed schedule.
- Replace each TBD reference with the stable FR ID(s) after B-02.
- Split a task if it cannot be completed and verified as one reviewable change.
- Add acceptance evidence (such as test names or review checks) when tasks move into active development.
