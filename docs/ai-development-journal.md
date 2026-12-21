# AI Development Journal

Use this journal to make AI-assisted development visible and reproducible.

For each substantial AI-assisted change, record:

- the goal and relevant context provided to the tool
- the suggestions or code produced
- what you accepted, changed, or rejected
- tests and other verification performed
- limitations, risks, or follow-up work

## 2026-11-18: Documentation templates

- **Goal and context:** Expand the starter's brief documentation prompts into
  simple SRS and architecture templates so students can focus on requirements
  quality and architectural reasoning during the holiday-week milestone.
- **AI assistance:** Codex proposed and drafted structured Markdown sections,
  requirement and decision tables, traceability prompts, and editable Mermaid
  diagrams. It also linked the templates from the README.
- **Review decisions:** The existing `docs/requirements.md` and
  `docs/architecture.md` locations were retained as the single, obvious places
  for evolving project documentation. The templates use optional prompts and
  stable identifiers without prescribing a student project's features or
  schema. No new documentation tooling or dependency was added.
- **Verification:** Markdown structure, internal links, placeholder consistency,
  whitespace, and Python source compilation were checked. The existing test
  suite was also attempted, but `pytest` was not installed in the available
  environment.
- **Limitations and follow-up:** Each team must replace the example content,
  remove sections that do not apply, keep requirements measurable, and update
  architecture decisions and traceability as implementation evolves.

## 2026-11-19: SQLAlchemy database foundation

- **Goal and context:** Introduce the SQLAlchemy 2.x ORM in Module 2 without
  implementing project-specific tables or taking design decisions away from
  students.
- **AI assistance:** Codex replaced the direct SQLite connection helper with an
  engine, session factory, declarative base, request-scoped session dependency,
  and SQLite foreign-key event. It also added a Pydantic schemas package,
  database configuration tests, and supporting course documentation.
- **Review decisions:** The foreign-key listener is scoped to the application
  engine, and the session dependency has an explicit generator type. Alembic,
  database drivers, sample entities, and CRUD operations were intentionally not
  added.
- **Verification:** All three tests passed, including checks that SQLite
  foreign-key enforcement is active and the database dependency yields a
  SQLAlchemy session. Python source compilation and `git diff --check` also
  passed. The test run reported one third-party Starlette deprecation warning
  on the local Python 3.14 environment.
- **Limitations and follow-up:** Students must create and explain their own ORM
  entities, relationships, constraints, validation schemas, and persistence
  behavior. The starter does not yet provide schema migrations.

## 2026-12-20: Project planning documents and setup guidance

- **Goal and context:** Review the current repository structure, help the student get the starter application and tests running from PowerShell, and add project planning documents while the application domain and feature requirements are still undecided.
- **AI assistance:** Codex summarized the existing FastAPI entry point, SQLAlchemy session setup, placeholder app packages, starter tests, and documentation templates. It explained that the README's `source` activation command is for Unix-like shells and provided PowerShell commands to create/activate the virtual environment, install requirements, and run pytest or Uvicorn through the environment's Python. It created `docs/project-proposal.md` and `docs/backlog.md`.
- **Review decisions:** The proposal describes the existing starter and technical direction without inventing a product domain. The backlog contains eight ordered tasks across requirements, design, persistence, schemas, services, API routes, and end-to-end verification. Requirement links remain marked TBD until the team defines stable FR IDs in `docs/requirements.md`.
- **Verification:** Reviewed the existing requirements template, README, architecture template, and the two new planning documents for consistency with the starter and each other. No application code or tests were run as part of this documentation and setup-guidance work.
- **Limitations and follow-up:** The team still needs to choose the product problem, users, and release scope, then replace the SRS prompts and TBD backlog references with approved requirements. The PowerShell commands were guidance; the student's reported command-not-found errors were not independently reproduced or diagnosed from complete terminal output.
