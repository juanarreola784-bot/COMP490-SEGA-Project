# Development Backlog

This backlog treats each potential purchase as a **project** and its planned savings contributions or milestones as **tasks**. The tasks are prioritized for a five-week, individual FastAPI project. It assumes a single user; authentication and collaboration are out of scope unless added to the requirements.

The existing functional requirements FR-001–FR-006 cover purchase items, totals, editing/deletion/restoration, purchase completion, time considered, and budgets. Savings tasks are not explicitly covered yet, so B-01 includes adding **FR-007** to `docs/requirements.md` before implementation. Update the requirement traceability table there as each task is completed.

| ID | Priority | Development task and completion criteria | Related requirement(s) | Expected module / milestone |
| --- | ---: | --- | --- | --- |
| B-01 | 1 | **Define the purchase-project and savings-task behavior.** Specify purchase fields, task fields, contribution amounts, task status (`planned` or `completed`), budget calculations, and deletion/restoration rules. Add acceptance criteria to existing requirements and add FR-007 for creating, viewing, updating, and completing planned savings contributions associated with a potential purchase. | FR-001–FR-006; add FR-007 | Requirements; `docs/requirements.md`, `docs/project-proposal.md` |
| B-02 | 2 | **Design the data model and calculations.** Document how a purchase project relates to its savings tasks, how completed contributions affect savings progress and budget totals, and how purchase completion affects remaining spending. Update the architecture diagram and record key decisions. | FR-001–FR-007 | Design; `docs/architecture.md` |
| B-03 | 3 | **Implement purchase-project persistence and schemas.** Create the SQLAlchemy model and Pydantic schemas for a potential purchase, including price and fields needed to edit, restore, and record when it was added. Test validation and database constraints. | FR-001, FR-003, FR-005 | `app/models/`, `app/schemas/`, `tests/`; persistence milestone |
| B-04 | 4 | **Implement purchase-project operations.** Add API and service operations to create, list, view, edit, delete, and restore potential purchases. Test successful operations, invalid input, and unknown purchase IDs. | FR-001, FR-003 | `app/api/`, `app/services/`, `app/main.py`, `tests/`; purchase milestone |
| B-05 | 5 | **Implement savings tasks or milestones.** Add a task model linked to a purchase project, with a planned contribution amount, target date or milestone description, and status (`planned` or `completed`). Test valid and invalid task data and project association. | FR-007 (to be added) | `app/models/`, `app/schemas/`, `tests/`; savings milestone |
| B-06 | 6 | **Expose savings-task operations and purchase progress.** Add endpoints to create, list, update, and delete a project's savings tasks, including marking a planned contribution completed. Return progress calculated from completed contributions. Test project scoping, status changes, and calculations. | FR-007 (to be added); FR-006 for budget impact | `app/api/`, `app/services/`, `tests/`; savings workflow milestone |
| B-07 | 7 | **Implement totals, budget impact, and purchase completion.** Calculate potential spending from active purchase projects, show budget impact, and remove a completed purchase from the remaining total. Test that editing, deleting, restoring, and completing purchases update calculations correctly; test the documented effect of completed contributions on budget impact. | FR-002, FR-003, FR-004, FR-006; FR-007 if contributions affect totals | `app/services/`, `app/api/`, `tests/`; calculations milestone |
| B-08 | 8 | **Verify the complete purchase-to-savings workflow.** With an isolated test database, test creating a purchase, adding planned savings tasks, completing a contribution, viewing progress and budget impact, and completing the purchase. Also verify elapsed consideration time and documented error cases. | FR-001–FR-006; FR-007 (to be added) | `tests/`, `README.md`, `docs/architecture.md`; verification milestone |

## Backlog maintenance

- Keep task priority aligned with the approved five-week scope.
- Add FR-007 to `docs/requirements.md` and give it testable acceptance criteria before implementing savings tasks.
- Link each completed task to its test evidence in the requirements traceability table.
- Revisit contribution and budget calculation rules if the requirements change.
