# Project Proposal

## Project Information

| Field | Details |
| --- | --- |
| Course | COMP 490: AI Software Engineering |
| Project | COMP490-SEGA Project |
| Status | Draft |
| Date | December 20, 2026 |

## 1. Overview

This project will develop a Python application for the COMP 490 software engineering course. The repository currently provides a FastAPI starter, SQLAlchemy database setup, basic health endpoints, and automated tests. The specific product problem, intended users, and feature set have not yet been documented, so this proposal establishes a direction for planning without committing to an unconfirmed domain.

## 2. Problem and Opportunity

A software project needs a clear user problem and measurable outcomes before its implementation can be designed responsibly. At present, the codebase is a reusable technical foundation rather than a complete product. The project team has an opportunity to select a focused problem, document requirements, and evolve the starter into a maintainable, tested application.

## 3. Proposed Goal

Define and build a small, usable application that addresses a team-selected user need. The application should expose a documented API, validate input and output with Pydantic schemas, apply business rules in services, and persist domain data through SQLAlchemy models.

The team should choose and approve the application domain and priority features before implementation of domain-specific behavior begins.

## 4. Intended Users and Stakeholders

- **Primary users:** To be identified after the project domain is selected.
- **Project team:** Defines requirements, designs the system, implements features, and reviews AI-assisted contributions.
- **Course staff:** Evaluates the project’s engineering process, implementation, documentation, and verification.

## 5. Initial Scope

### Included

- Select a specific user problem and define the product goal.
- Identify user roles, use cases, and prioritized functional requirements.
- Implement a focused set of API-backed workflows for the selected domain.
- Use SQLAlchemy 2.x for persistence and Pydantic schemas for API contracts.
- Add automated tests for implemented behavior and maintain project documentation.

### Not yet defined

The domain features, authentication needs, external integrations, deployment target, and data retention requirements depend on the team’s product decision and should be captured in the requirements specification.

## 6. Technical Approach

The existing stack provides the initial technical direction:

- **API:** FastAPI
- **Persistence:** SQLAlchemy 2.x, with SQLite available for local development
- **Contracts:** Pydantic request and response schemas
- **Testing:** pytest and HTTPX
- **Structure:** Separate API, service, model, schema, and database responsibilities

The current repository has only the starter routes and database foundation. Domain models, schemas, services, and feature routes remain to be designed and implemented. Schema migrations and production database choices should be considered when the domain and deployment needs are known.

## 7. Success Criteria

The project will be considered successful when:

1. The team documents a concrete user problem, target users, and release scope.
2. Priority requirements have observable acceptance criteria.
3. The application implements the agreed core workflows using the documented layer boundaries.
4. Automated tests verify the core behavior, validation, and relevant persistence rules.
5. Setup and run instructions are clear enough for another team member to follow.
6. Architecture decisions and substantial AI-assisted changes are documented and reviewed by the team.

## 8. Risks and Open Decisions

| Item | Why it matters | Planned response |
| --- | --- | --- |
| Product domain is undecided | Feature design and data modeling need a real user problem | Select a focused domain and record it in `docs/requirements.md` |
| Scope may grow too large | A course project has limited time | Prioritize a small set of core workflows and defer optional features |
| Data and privacy needs are unknown | These affect validation, access control, and retention | Identify data sensitivity and security requirements before storing user data |
| Deployment expectations are unknown | Hosting and database decisions may change | Confirm target environment before choosing production-specific infrastructure |

## 9. Next Steps

1. Agree on the product domain and primary user problem.
2. Replace the prompts in `docs/requirements.md` with project-specific, testable requirements.
3. Update `docs/architecture.md` to describe the actual solution and record key decisions.
4. Implement one vertical slice: API route, schema, service logic, persistence model, and tests.
5. Update the README with project-specific setup and usage instructions.

## 10. Related Documents

- [Software Requirements Specification](requirements.md)
- [Software Architecture Document](architecture.md)
- [AI Development Journal](ai-development-journal.md)
