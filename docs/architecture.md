# Software Architecture Document

## Document Information

| Field | Value |
| --- | --- |
| Project | Impul$ive Lock |
| Authors | Juan Arreola |
| Version | 0.2 (proposed architecture) |
| Last updated | 2026-12-27 |
| Status | Draft |

## 1. Architecture Overview

### 1.1 Summary

Impul$ive Lock is proposed as a layered FastAPI application for tracking wishlists, potential purchases, savings plans, and spending totals. FastAPI routes handle HTTP requests and responses; Pydantic schemas validate request data and define response representations; service functions apply application rules; SQLAlchemy 2.x models and sessions perform relational database operations; and SQLite stores the data persistently on the local application host. The current repository contains the FastAPI app entry point and database foundation; domain routes, schemas, services, and ORM models remain to be implemented.

### 1.2 Architecture Goals

- Keep HTTP handling, validation contracts, business rules, and persistence responsibilities separate so each can be understood and tested independently.
- Persist accepted wishlist and savings changes across application restarts (FR-010, FR-012, NFR-002).
- Calculate home and list totals consistently from the purchase items included by the approved lifecycle rules (FR-005, FR-008).
- Keep wishlist, budget, and savings data in the configured local database and avoid external data services (NFR-003).

### 1.3 Constraints and Assumptions

- **Constraint:** FastAPI handles HTTP; SQLAlchemy 2.x provides ORM and session support; SQLite is the proposed local relational database.
- **Constraint:** The current application is an API starter. A browser interface or other frontend is not present in this repository; the API may be exercised through an API client and FastAPI's generated documentation unless a frontend is added to scope.
- **Assumption:** The initial release serves one local user's data and does not require accounts, authentication, or collaboration. This must be revisited if data is exposed to multiple users or over an untrusted network.
- **Assumption:** A wishlist (called a "list project" in the current SRS) contains purchase items (called "item tasks" in the SRS). A purchase item may have savings contributions (called "savings subtasks"). These terms should be standardized in the requirements before the model is finalized.
- **Open constraint:** The SRS currently contains unclear rules about list creation, item removal, and idle operation. Architecture and API behavior for those cases remain subject to requirements decisions.

## 2. System Context

A user or API client sends HTTP requests to the FastAPI application to create and manage named wishlists, purchase items, and savings plans. The application validates input, applies the relevant workflow, and reads or writes records in a local SQLite database. No external service is required by the proposed MVP.

```mermaid
flowchart LR
    User[User] --> Client[API client or future user interface]
    Client -->|HTTP requests and responses| App[Impul$ive Lock FastAPI application]
    App -->|SQLAlchemy reads and writes| DB[(Local SQLite database)]
```

| Actor or external system | Relationship to this system |
| --- | --- |
| User / API client | Sends requests to manage wishlists, purchase items, savings plans, and totals; receives validated response data and errors. A dedicated UI is not currently present in the repository. |
| Local SQLite database | Stores application records on the application host and is accessed through SQLAlchemy. |
| External services | None are required for the proposed MVP; the application should not transmit wishlist or savings data to an external service (NFR-003). |

## 3. Solution Structure

The proposed dependency direction is from the HTTP interface toward application services and then toward persistence. Pydantic schemas define API contracts. SQLAlchemy models define stored entities, while the database module supplies the engine and sessions. The `app/api`, `app/models`, `app/schemas`, and `app/services` packages currently exist as extension points; project-specific implementations are still required.

| Component | Responsibility | Collaborators | Related requirements |
| --- | --- | --- | --- |
| `app/main.py` | Creates the FastAPI application and registers routers and application-wide configuration. | `app/api` | All API-facing FRs |
| `app/api` | Defines route paths and HTTP methods, obtains request-scoped sessions, calls services, and returns response schemas and status codes. | `app/schemas`, `app/services`, `app/database` | FR-001–FR-012 |
| `app/schemas` | Defines Pydantic request and response contracts, including field types and input constraints; keeps ORM entities out of the public API contract. | `app/api`, `app/services` | FR-001–FR-009 |
| `app/services` | Implements application workflows and business rules, including item lifecycle, savings progress, and total calculations. | `app/models`, `app/database` | FR-001–FR-010 |
| `app/models` | Defines SQLAlchemy 2.x entities, relationships, keys, and database-level constraints. | `app/services`, `app/database` | FR-001, FR-004, FR-006, FR-012 |
| `app/database` | Configures the SQLAlchemy engine and session factory, provides the declarative base and request-scoped session dependency, and enables SQLite foreign-key enforcement. | SQLite, `app/api`, `app/services`, `app/models` | FR-010, FR-012, NFR-002, NFR-003 |
| SQLite | Provides persistent relational storage for the application's lists, purchase items, and savings records. | `app/database` through SQLAlchemy | FR-012, NFR-002 |

### 3.1 Component Diagram

```mermaid
flowchart TD
    Client[User or API client]
    Main[FastAPI application<br/>app/main.py]
    API[Routes and HTTP handling<br/>app/api]
    Schemas[Pydantic request and response schemas<br/>app/schemas]
    Services[Application workflows and business rules<br/>app/services]
    Models[SQLAlchemy ORM entities<br/>app/models]
    DBModule[Engine and request-scoped sessions<br/>app/database]
    SQLite[(SQLite database)]

    Client -->|HTTP request| Main
    Main --> API
    API -->|Validate input and format output| Schemas
    API -->|Call with validated data and session| Services
    Services -->|Query and update entities| Models
    Services -->|Use SQLAlchemy session| DBModule
    DBModule -->|SQL and transaction operations| SQLite
    SQLite -->|Rows and transaction result| DBModule
    DBModule -->|Session results| Services
    Services -->|Result or application error| API
    API -->|HTTP response| Client
```

The API layer owns HTTP concerns. It accepts a request, uses Pydantic schemas to validate or serialize data, obtains a database session through the database dependency, and delegates work to a service. A service applies business rules and uses the supplied session with SQLAlchemy models to perform database operations. SQLite stores the resulting relational data. Results and errors travel back through the service and API layer to the client.

### 3.2 Dependency Rules

- API routes may depend on schemas, services, and the database session dependency; services do not depend on FastAPI request or response objects.
- Services receive a SQLAlchemy `Session` from the route/dependency path and use it for the full workflow; they do not create a global session.
- Pydantic schemas are the request and response contract. ORM models are persistence representations and are not returned directly as API contracts.
- ORM models define data structure and relationships. Application decisions such as whether a purchase is active or how totals are calculated belong in services.
- The database module owns engine, session-factory, and connection configuration. It does not contain wishlist-specific business rules.
- Keep imports directed from API to services and from services to models/database. Avoid circular imports; shared configuration belongs in `app/database` or application setup, not in domain modules.

## 4. Data Architecture

### 4.1 Database Design

The proposed relational model contains three related entities. The table and field names below are illustrative; confirm final field constraints and lifecycle rules against the SRS before implementation.

| Entity or table | Purpose | Key relationships | Integrity rules |
| --- | --- | --- | --- |
| `wishlists` | A named list of potential purchases. | One wishlist contains zero or more purchase items. | `wishlist_id` is the primary key; `name` is required. Whether empty or one-item lists are allowed remains an SRS decision. |
| `purchase_items` | A potential purchase with its name, price, creation time, and lifecycle state. | Each purchase item belongs to one wishlist and may have zero or more savings plans. | `purchase_item_id` is the primary key; `wishlist_id` is a foreign key to `wishlists.wishlist_id`; name and nonnegative price are required. Currency and state/deletion rules require confirmation. |
| `savings_plans` | A savings plan or milestone associated with a purchase item. | Each savings plan belongs to one purchase item. | `savings_plan_id` is the primary key; `purchase_item_id` is a foreign key to `purchase_items.purchase_item_id`; contribution amount must be nonnegative. Cadence, dates, and status need final requirements. |

```mermaid
erDiagram
    WISHLISTS ||--o{ PURCHASE_ITEMS : contains
    PURCHASE_ITEMS ||--o{ SAVINGS_PLANS : has

    WISHLISTS {
        int wishlist_id PK
        string name
    }
    PURCHASE_ITEMS {
        int purchase_item_id PK
        int wishlist_id FK
        string name
        decimal price
        datetime created_at
        string status
    }
    SAVINGS_PLANS {
        int savings_plan_id PK
        int purchase_item_id FK
        decimal contribution_amount
        string cadence
        date target_date
        string status
    }
```

`wishlists.wishlist_id`, `purchase_items.purchase_item_id`, and `savings_plans.savings_plan_id` uniquely identify rows in their respective tables. `purchase_items.wishlist_id` references `wishlists.wishlist_id`, enforcing which list owns each item. `savings_plans.purchase_item_id` references `purchase_items.purchase_item_id`, enforcing which item a plan belongs to. The one-to-many relationships mean a wishlist can contain multiple items and an item can have multiple savings plans; each child row has one parent. Foreign-key enforcement is enabled for SQLite connections by the existing database setup.

A wishlist total can be calculated from purchase items included by the approved lifecycle rules. A list total uses items belonging to that wishlist. Savings progress can be calculated from savings plans, but the SRS must define which plan states count toward progress and how cadence/targets work. Totals and progress should be computed from persisted records rather than stored as independently editable totals unless a measured performance need justifies caching.
### 4.2 Persistence Decisions

The existing `app/database/connection.py` configures `DATABASE_URL`, defaulting to `sqlite:///./data/app.db`, creates the SQLAlchemy engine and `SessionLocal`, defines `Base`, enables SQLite foreign keys, and provides `get_db()` as a request-scoped session dependency. The database directory is created locally by the starter.

Proposed request behavior: FastAPI obtains one session per database-backed request and closes it when the request finishes. A service performs a write workflow within that session; successful changes are committed, and failures roll back before an error is returned. The implementation should choose and consistently apply the transaction boundary, preferably in a clearly documented service or unit-of-work boundary. Read-only requests do not commit changes.

The starter has no project-specific ORM entities or migration setup yet. For an initial local prototype, the team must choose how tables are initialized. If using `Base.metadata.create_all`, import all model modules before table creation and document that it does not migrate existing schemas. Add a migration tool before relying on schema changes with retained data. Tests should use a separate temporary SQLite database and override the request session dependency so test records cannot alter `data/app.db`.

## 5. Runtime Behavior

### 5.1 Create a Purchase Item and Read Updated Totals

1. The client sends a request containing a purchase item's name, price, and target wishlist identifier.
2. FastAPI matches the route, validates the request with a Pydantic schema, and obtains a request-scoped SQLAlchemy session.
3. The service verifies the referenced wishlist and applies the agreed item validation and lifecycle rules.
4. The service creates a SQLAlchemy `PurchaseItem`, persists it in the session, and commits the successful operation. If a validation or database error occurs, the transaction is rolled back.
5. The route returns a response schema and success status. A subsequent total request uses the service to calculate the total from eligible persisted items and returns the updated result.

**Failure behavior:** Invalid request fields are rejected by request validation with a 422 response. A missing wishlist or item returns a documented not-found response. Business-rule failures return a documented client error. Unexpected database failures are rolled back and returned as a generic server error without exposing SQL, filesystem paths, or private data.

## 6. Interfaces and Contracts

The API is the application boundary for the current backend starter. Final paths and response fields should be documented from implemented routes; the examples below are proposed shapes, not existing endpoints.

| Interface | Contract | Validation | Failure behavior |
| --- | --- | --- | --- |
| Purchase item API | Proposed `POST /lists/{list_id}/items`, `GET /lists/{list_id}/items`, `PATCH /items/{item_id}`, and `DELETE /items/{item_id}`. JSON requests/responses carry item name, price, and lifecycle data. | Pydantic schemas validate required fields and numeric constraints; services verify referenced records and lifecycle rules. | 422 for invalid input, 404 for missing list/item, documented 4xx for business-rule violations, 5xx for unexpected failures. |
| Savings API | Proposed routes under `/items/{item_id}/savings` to create and read savings records and update planned/completed state. | Pydantic schemas validate amounts and any approved cadence/date fields; service verifies the parent item. | 422 for invalid input, 404 for missing item/record, documented 4xx for invalid state transitions. |
| Totals API | Proposed read routes for an overall wishlist total and a per-list total. | Path identifiers are parsed by FastAPI; the service selects items according to the approved lifecycle rules. | 404 for an unknown list; otherwise return a numeric total and currency in the response contract. |
| SQLite database | SQLAlchemy connects to the configured SQLite URL and performs relational reads and writes. | ORM constraints and SQLite foreign-key enforcement protect data relationships; service validation handles application rules. | Failed writes roll back; database details are not included in public error responses. |

## 7. Cross-Cutting Concerns

### 7.1 Security and Privacy

The proposed MVP stores wishlist and savings data in the configured local SQLite database and makes no external service calls (NFR-003). The current assumption is one local user without accounts. If the API is exposed beyond a trusted local environment or supports multiple users, authentication and ownership checks become required design work. Do not log request bodies, prices, or other user data unless there is a documented need; do not store secrets in source control.

### 7.2 Reliability and Error Handling

Use Pydantic validation for malformed request data, service-level checks for missing records and business rules, and transaction rollback for failed writes. Return stable HTTP status codes and non-sensitive error messages. NFR-002 requires confirmed changes to remain after application restart; verify this with integration tests. Define deletion and foreign-key behavior before implementation so removing a list or item does not create orphaned savings records.

### 7.3 Performance and Scalability

The initial expected workload is a single local user and a small SQLite database. NFR-001 sets a proposed target of at least 95% of read and write API requests completing within one second for up to 100 wishlist items, excluding startup. Measure this against the local implementation. Compute totals with database queries and avoid adding caches or background infrastructure unless measurement shows a need. The design makes no claim about multi-user or high-volume scaling.

### 7.4 Accessibility

The repository currently contains no user interface, so visual, keyboard, and screen-reader behavior cannot be assessed at this layer. If a frontend is added, define accessibility requirements in the SRS and ensure its controls, totals, and progress indicators use semantic labels and accessible status updates. API schemas should use clear field names and documented validation errors for client developers.

### 7.5 Observability

For the local MVP, use FastAPI/ASGI server logs and actionable application errors for diagnosis. Do not log request bodies, credentials, or personal wishlist details. Additional metrics or telemetry are not proposed unless the deployment needs justify them.

### 7.6 Test Strategy

Test services with focused unit tests for calculations and lifecycle rules. Test routes with FastAPI's `TestClient` and dependency overrides. Use a separate temporary SQLite database for integration tests, create the schema for each test session, and verify foreign keys, persistence, validation, status codes, rollback behavior, and totals. Add explicit tests for each finalized FR acceptance criterion and for NFR-002 persistence. Do not let tests write to the developer's default `data/app.db`.

## 8. Deployment and Operations

For local development, install `requirements.txt` and start the application with `python -m uvicorn app.main:app --reload`. The application reads `DATABASE_URL`; absent that setting, it uses the local SQLite file `data/app.db`. The current starter creates the `data` directory and ignores the local database file in Git. The team still needs to choose and implement model/table initialization and migration behavior. CI should run the automated test suite against an isolated test database. No production hosting, backup, or release target has been selected.

```mermaid
flowchart LR
    Developer -->|Push| Repository
    Repository -->|Runs automated checks| CI[CI workflow]
    CI -->|Verified changes| Runtime[Local or selected runtime]
```

## 9. Architecture Decisions

| ID | Decision | Alternatives considered | Rationale and tradeoffs | Status |
| --- | --- | --- | --- | --- |
| ADR-001 | Use a layered FastAPI application with Pydantic contracts, service functions, SQLAlchemy 2.x, and SQLite for the initial local release. | Put all behavior in route handlers; use a different database; add a separate repository package immediately. | Fits the existing starter and keeps an individual five-week project small and testable. SQLite is simple for local persistence but is not a deployment/scaling decision for a future multi-user service. | Proposed |
| ADR-002 | Use request-scoped SQLAlchemy sessions and explicit transaction handling for write workflows. | Global sessions; implicit commits; route-specific unmanaged connections. | Aligns database lifetime with HTTP requests and provides a clear rollback boundary. The exact commit owner must be implemented consistently. | Proposed |

## 10. Risks and Technical Debt

| ID | Risk or debt | Impact | Mitigation or follow-up | Owner |
| --- | --- | --- | --- | --- |
| A-001 | Requirement terms and lifecycle rules are not fully consistent. | Incorrect relationships, totals, and deletion behavior. | Standardize wishlist/item/savings terms and define statuses, list minimum size, and contribution progress rules before ORM implementation. | Project owner |
| A-002 | The proposal describes screens, but the repository has no frontend. | Users may expect visual behavior the API alone does not provide. | Confirm API-only scope or add a frontend milestone and architecture component. | Project owner |
| A-003 | No migration strategy or domain model initialization exists yet. | Schema changes may be hard to apply safely once data is retained. | Choose a prototype table-creation approach and introduce migrations before schema evolution with retained data. | Project owner |

## 11. Requirements Traceability

| Requirement | Architecture response | Verification |
| --- | --- | --- |
| FR-001, FR-002 | Purchase item schema, service, ORM model, and item API routes. | API tests for valid create/update plus missing/invalid fields. |
| FR-003, FR-007 | Item lifecycle and deletion behavior in service and persistence rules. | Tests for removal from a list and the finalized deletion/restore behavior. |
| FR-004 | Savings routes, Pydantic schemas, service rules, and contribution relationship. | Tests for creating a savings record with an existing and missing item. |
| FR-005, FR-008 | Total calculation in the service using eligible item records. | Tests for home and per-list totals across item states. |
| FR-006 | Wishlist model, schema, and API operations. | Tests for list creation and the finalized minimum-item rule. |
| FR-009 | Purchase item creation timestamp and a response field or calculated elapsed duration. | Test elapsed-time behavior from a fixed creation timestamp. |
| FR-010, NFR-002 | SQLAlchemy transaction handling and persistent SQLite storage. | Integration test verifies committed data after a new session/restart simulation and rollback after failure. |
| FR-011 | No architecture behavior is defined until “limit operations while not using it” is clarified. | Add verification only after the requirement has a testable definition. |
| FR-012, NFR-003 | Local SQLite database configuration with no external data integration. | Configuration review and test that application features use the configured database. |
| NFR-001 | Local API and SQLite query path. | Measure request time for the stated workload of up to 100 items. |

## 12. Open Questions

- Is the release an API-only backend, or must it include a browser UI?
- Are empty and one-item lists allowed, or is the SRS minimum of two items intentional?
- Which item states count toward home and list totals, and how do “no longer wanted” and “purchased” differ?
- Are savings records scheduled contributions, completed deposits, or both? What cadence, progress formula, and budget effect are required?
- What does FR-011 mean by limiting operations while the user is not using the application?
- Should list deletion cascade to purchase items and savings records, be blocked, or archive them?
- Which currency and rounding rules apply to prices, budgets, and savings amounts?
