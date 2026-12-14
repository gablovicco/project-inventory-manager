# Decision Log

This document records important product, process and technical decisions made during the project.

The purpose of the log is to preserve the reasoning behind important choices, including alternatives considered and the consequences of each decision.

---

## D-001 — Choose a Simple Inventory Management System as the Project

**Status:** Accepted

### Decision

The semester project will be a Simple Inventory Management System.

### Reason

The project was selected because it is complex enough to demonstrate the main course requirements, including a database, REST API, business rules, automated testing, CI and iterative development, while still remaining manageable for a single student.

The domain is also easy to understand and does not require complicated external integrations, payments, authentication or other features that would add unnecessary complexity.

This makes it possible to focus not only on building the product, but also on understanding and documenting the development process.

### Consequences

The project will focus on core inventory operations such as product management, stock changes, low-stock identification and stock movement history.

More advanced features such as supplier management, invoicing, barcode scanning and multiple warehouses are not part of the initial scope.

---

## D-002 — Keep the Initial Product Scope Intentionally Small

**Status:** Accepted

### Decision

Only the core inventory-management workflow will be included in the initial project scope.

Optional features will only be considered after the core product and required course evidence are complete.

### Reason

The project is being developed individually and also requires learning and applying Git/GitHub workflow, REST API development, automated testing, CI and an iterative software-development process.

Keeping the scope limited reduces the risk of an incomplete project and leaves enough time for testing, documentation and process evidence.

### Consequences

Authentication, supplier management, barcode scanning, sales, invoicing, multiple warehouses and similar advanced features are currently out of scope.

The backlog may later contain lower-priority improvements, but they must not endanger completion of the core product.

---

## D-003 — Develop the Project Individually

**Status:** Accepted

### Decision

The project will be developed as an individual project with the instructor's approval.

### Reason

The original course structure is designed for small student teams. However, I decided to work individually because I believe this will allow me to use my effort more effectively for learning and development.

Working in a group where several members may also be using GitHub and collaborative development practices for the first time could require a significant amount of effort for coordination, task management and resolving workflow issues.

By working individually, I can focus more directly on my own strengths and weaknesses, understand every part of the project, and spend more time improving my knowledge of Git/GitHub, REST APIs, testing, CI and software-development methodology.

I also expect this to make it easier to understand the reasons behind each technical and process decision, which is important for the final project defense.

### Consequences

All implementation, documentation and process evidence will be produced and maintained by one developer.

Team-oriented course practices will be adapted where necessary for individual work, for example by using a Solo Working Agreement, individual retrospectives and self-review instead of artificial team activity.

No fake peer-review or artificial team contribution evidence will be created.

---

## D-004 — Use Python as the Main Programming Language

**Status:** Accepted

### Decision

Python will be used as the main programming language for the project.

### Reason

The project requires a REST API, database access, automated testing and a user interface.

At the time of this decision, a desktop interface was planned. This interface decision was later superseded by D-008, which replaced the planned desktop client with a browser-based interface.

Python allows these parts to be implemented with relatively little setup and boilerplate, which is important for a project developed by one person.

Using Python also allows more development effort to be spent on the course objectives such as Git workflow, testing, CI, REST APIs and iterative development.

### Consequences

Python syntax and project-specific libraries will need to be learned during development.

The implementation should remain simple and avoid unnecessary language features or abstractions.

---

## D-005 — Use FastAPI for the REST API

**Status:** Accepted

### Decision

FastAPI will be used to implement the REST API.

### Reason

The project requires REST/API usage, and FastAPI provides a relatively simple way to define HTTP endpoints in Python.

It also supports request validation and automated API documentation, which should make the API easier to develop, test and understand.

### Consequences

The browser-based frontend will not access the database directly.

Inventory operations will be performed through REST endpoints provided by the FastAPI backend.

---

## D-006 — Use PySide6 for the Desktop Interface

**Status:** Superseded by D-008

### Decision

PySide6 will be used to implement the desktop user interface.

### Reason

The project only requires a small desktop interface and does not need the additional complexity of a web frontend.

PySide6 provides the Qt GUI framework for Python and is sufficient for forms, buttons, product lists and other interface components required by the application.

### Consequences

The desktop client will communicate with the backend through HTTP requests instead of accessing the database directly.

---

## D-007 — Use SQLite for Local Persistent Storage

**Status:** Accepted

### Decision

SQLite will be used as the persistent database for the initial version of the Inventory Management System.

The database will be stored locally and accessed only by the FastAPI backend.

### Reason

The current product scope is a small inventory system designed for a single inventory operator and a single inventory location.

The project does not require a separate database server, multiple simultaneous users or distributed deployment.

SQLite provides the relational persistence required by the project while keeping setup, development and testing simple.

Using a server-based database such as PostgreSQL would introduce additional infrastructure work, including database server setup, connection configuration and environment management, without solving a requirement in the current product scope.

Keeping the database local also makes the application easier to reproduce and run during development and demonstration.

### Consequences

- Product and stock movement data will be stored in a local SQLite database.
- The browser-based frontend will not access the database directly.
- All database access will go through the FastAPI backend.
- The initial architecture is intended primarily for a local, single-user environment.
- If the product later requires multiple simultaneous users, centralized remote access or distributed deployment, the database choice may need to be reconsidered.

---

## D-008 — Replace the Desktop Client with a Simple Browser-Based Interface

**Status:** Accepted

### Decision

The previously planned PySide6 desktop client will be replaced with a simple browser-based user interface implemented using HTML, CSS and JavaScript.

No frontend framework such as React or Vue will be used for the initial version.

### Reason

The course requires a working application and the use of an API such as REST, but it does not require a native desktop interface.

A browser-based interface fits naturally with the REST architecture because the frontend can communicate with the FastAPI backend directly through HTTP requests.

The current user interface requirements are limited to simple forms, product lists and stock operations. These can be implemented using standard HTML, basic CSS and a small amount of JavaScript without introducing an additional GUI framework.

For a project developed by one person, this reduces unnecessary setup and allows more development effort to be spent on REST, testing, CI, Git/GitHub workflow and the iterative development process.

### Consequences

- The application will be accessed through a web browser.
- HTML will define the interface structure.
- CSS will provide basic presentation and usability.
- JavaScript will handle user interactions and REST API requests.
- The frontend will communicate with FastAPI through HTTP.
- The frontend will never access SQLite directly.
- No frontend framework will be added unless a later requirement provides a clear reason for it.

---

## D-009 — Use SQLModel for Database Access

**Status:** Accepted

### Decision

SQLModel will be used to define database models and access the SQLite database.

### Reason

The project already uses FastAPI and requires relational persistent storage.

SQLModel integrates naturally with FastAPI and provides a simple way to define Python models that also represent database tables. It uses SQLAlchemy and Pydantic underneath while keeping the database layer relatively small and understandable.

This is appropriate for an individually developed project where the persistence layer should remain simple and easy to explain.

### Consequences

- SQLModel will be added as a project dependency.
- SQLite will remain the persistent database.
- Database tables will be represented using Python model classes.
- Database operations will be performed through SQLModel sessions.
- Database access will remain inside the FastAPI backend.


---

## D-010 — Store Current Stock Quantity and Stock Movement History Together

**Status:** Accepted

**Introduced in:** Sprint 2

### Context

Sprint 1 introduced the Product model, which stores the current stock quantity directly.

Sprint 2 requires stock increases, stock decreases, negative-stock protection and persistent records of successful stock operations.

A decision is therefore needed regarding how the current stock quantity and stock movement history will be represented and maintained.

### Alternatives Considered

#### Alternative A — Calculate Current Quantity from Stock Movements

The current stock quantity could be calculated from the opening balance and all subsequent stock movements.

Advantages:

- The current quantity would not need to be maintained as a separate stored value.
- The movement history would provide the basis for calculating the current inventory state.
- There would be less risk of inconsistency between a separately stored current quantity and movement records.

Disadvantages:

- Reading the current stock quantity would require calculating or aggregating movement data.
- The opening balance would need to be represented separately or as an initial movement.
- The existing Sprint 1 Product model and product-list implementation would require additional changes.
- The approach would introduce additional complexity for the current project scope.

#### Alternative B — Store Current Quantity and Stock Movement History Together

The Product model continues to store the current stock quantity directly.

Each successful stock increase or decrease additionally creates a Stock Movement record containing the related product, movement type, quantity and date/time.

Advantages:

- The current stock quantity can be retrieved directly from the Product model.
- The existing Sprint 1 architecture and product-list implementation remain compatible.
- Stock movement history is preserved for future use.
- The implementation remains relatively simple and understandable.

Disadvantages:

- Current stock quantity and movement history must remain consistent.
- A stock operation must update two related database records.
- Additional tests are required to verify that rejected or failed operations do not leave inconsistent data.

### Decision

Alternative B is selected.

The Product model will continue to store `current_quantity`.

A separate Stock Movement model will record every successful stock-in and stock-out operation.

Both the Product quantity update and the creation of the Stock Movement record must be performed within the same database transaction.

Rejected stock operations must not change the current quantity or create a successful movement record.

The initial quantity assigned during product creation will be treated as the opening balance rather than as a separate stock-in operation.

### Reason

The selected approach supports the existing architecture and satisfies the Sprint 2 functional requirements without requiring unnecessary changes to the Sprint 1 implementation.

Current stock quantities are frequently accessed by the product-list functionality, while the movement history is required for tracking inventory changes and supporting the future US-07 user story.

Storing both provides a practical balance between implementation simplicity, direct stock access and historical traceability.

The consistency risk is addressed through database transactions, backend business rules and automated tests.

### Consequences

- Product remains responsible for storing the current stock quantity.
- Stock Movement records preserve successful stock changes.
- Every successful stock operation must update the Product and create a corresponding movement record.
- Both changes must be committed within the same database transaction.
- Rejected stock operations must leave both the current quantity and movement history unchanged.
- Stock quantities must never become negative.
- Automated tests must verify successful operations, rejected operations and movement-record consistency.
- The user-facing stock movement history remains a separate P2 feature under US-07.
- The approach is designed for the current local, single-user inventory system. Additional concurrency controls may be required if the product later supports multiple simultaneous inventory operators.

### Related Requirements

- US-02 — View Products and Current Stock
- US-04 — Record Stock Increase
- US-05 — Record Stock Decrease
- US-07 — View Stock Movement History
- QS-01 — Stock Data Integrity

### Related Documents

- [Domain Model](domain-model.md)
- [Architecture](architecture.md)
- [Sprint 2 Plan](sprint-2-plan.md)
