# Software Requirements Specification

> Replace the bracketed text and examples with project-specific content. Keep
> requirements concise, testable, and independent of implementation details.

## Document Information

| Field | Value |
| --- | --- |
| Project | [Impulsive BAI] |
| Authors | [Juan Arreola] |
| Version | [1.0] |
| Last updated | [2026-12-20] |
| Status | [Draft] |

## 1. Purpose and Scope

### 1.1 Product Goal

[In two or three sentences, describe the problem, the intended users, and the
value the product provides.]

### 1.2 In Scope

- [Capability included in this release]
- [Capability included in this release]

### 1.3 Out of Scope

- [Related capability intentionally excluded]
- [Possible future capability]

## 2. Stakeholders and Users

| Role or user group | Need or responsibility |
| --- | --- |
| [Primary user] | [What this user needs from the system] |
| [Project stakeholder] | [What this stakeholder expects or controls] |

## 3. Product Overview

### 3.1 User Environment

[Describe where and how the product will be used, including supported devices,
browsers, operating systems, or accessibility tools when relevant.]

### 3.2 Assumptions and Dependencies

- **Assumption:** [A condition believed to be true]
- **Dependency:** [An external system, service, library, or team]

### 3.3 Constraints

- [Required technology, deadline, policy, budget, or other limitation]

## 4. Functional Requirements

Write each requirement as a single observable behavior. Use stable IDs so that
tests, architecture decisions, and future changes can refer to it.

| ID | Requirement | Priority | Acceptance criteria |
| --- | --- | --- | --- |
| FR-001 | Users can create an item task and associate a name and price with them | MUST | a valid item task is stored and linked to its name and price; an item task missing either parameter is rejected with an appropriate error |
| FR-002 | Users can edit the name and price of existing item tasks | SHOULD | a valid item task change is stored and linked to its related item task |
| FR-003 | Users can delete a valid item task from their app |
| FR-004 | User can create a savings subtask associated with an existing item task | MUST | a valid savings subtask is stored and linked to its item task; a nonexistent item task is rejected with an appropriate error |
| FR-005 | The system shall combine the price parameters associated with all valid item tasks and project it on the user's screen home screen |
| FR-006 | Users can create and name a list project to group related items tasks together | MUST | a valid list project is stored and linked to its related item tasks; an item list with less than two item tasks is rejected with an appropriate error |
| FR-007 | Users can delete a remove item task from its associated list project |
| FR-008 | The system shall combine the price parameters associated with all item valid tasks in a list project and project it on the user's list screen |
| FR-009 | The system shall store the time that has elapsed since the specific item task was created and project it on the specific item task's page |
| FR-010 | The system shall reliably update with each user initiated change |
| FR-011 | The system shall limit operations while the user is not currently using it |
| FR-012 | The system shall store all information locally |

Priority should be one of **Must**, **Should**, **Could**, or **Won't for this
release**.

## 5. Non-Functional Requirements

Use measurable targets where possible. Replace or remove categories that do
not apply, and add any project-specific constraints.

| ID | Category | Requirement and measure |
| --- | --- | --- |
| NFR-001 | Performance | For a local database containing up to 100 wishlist items, at least 95% of read and write API requests shall complete within 1 second, excluding application startup time. |
| NFR-002 | Reliability | After the system confirms a successful create, update, or delete operation, the change shall remain available after the application restarts. A failed operation shall not leave a partially applied change. |
| NFR-003 | Privacy | Wishlist, budget, and savings-plan data shall be stored only in the configured application database. The application shall not transmit this data to an external service. |

## 6. Data Requirements

| Data entity | Description | Important fields | Validation or retention rules |
| --- | --- | --- | --- |
| [Entity] | [What it represents] | [Field names or data types] | [Required values, uniqueness, lifetime, or deletion rules] |

[Identify any sensitive or regulated data. Do not include real credentials,
private data, or production secrets in this document.]

## 7. External Interfaces

### 7.1 User Interfaces

[Describe the major screens or interaction patterns. Link to wireframes if they
exist, and note relevant accessibility requirements.]

### 7.2 Software Interfaces

| Interface | Direction | Purpose | Contract or constraint |
| --- | --- | --- | --- |
| [API, database, or service] | [Inbound / Outbound] | [Why it is used] | [Protocol, data format, rate limit, or failure behavior] |

## 8. Key Use Cases

### UC-001: [Short use-case name]

- **Primary actor:** [Role]
- **Preconditions:** [What must already be true]
- **Trigger:** [What starts the use case]
- **Main flow:**
  1. [Actor or system action]
  2. [Actor or system action]
  3. [Expected outcome]
- **Alternative or failure flows:** [Important variation or error behavior]
- **Related requirements:** [FR-001, NFR-002]

Copy this subsection for additional use cases that clarify complex behavior.

## 9. Requirements Traceability

Connect the highest-risk requirements to design elements and verification. Add
rows as implementation progresses.

| Requirement | Architecture or component | Test or verification |
| --- | --- | --- |
| FR-001 | [Component or architecture section] | [Test name, manual check, or planned evidence] |

## 10. Open Questions and Risks

| ID | Question or risk | Owner | Resolution or next step |
| --- | --- | --- | --- |
| Q-001 | [Decision that still needs investigation] | [Name or role] | [Action and target date] |
| R-001 | [Uncertainty that could affect delivery or quality] | [Name or role] | [Mitigation] |

## 11. Glossary

| Term | Definition |
| --- | --- |
| [Domain term or acronym] | [Plain-language meaning] |

## 12. AI-Assisted Requirements Review

| Recommendation 1 | Reconsider the Non-Functional Requirements that were originally stated | Accepted |  |
| Recommendation 2 | Reconsider the Functional requirements priority wording | Rejected | current terms line up with the ones mentioned underneath Functional Requirements table |
