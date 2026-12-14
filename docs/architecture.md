# Initial Architecture

This document describes the initial architecture of the Simple Inventory Management System.

The architecture is intentionally kept simple because the project is developed by one person and the current scope does not require a more complex distributed system.

The architecture may evolve during the implementation iterations if a real project requirement justifies a change.

---

## Architecture Overview

The system consists of three main parts:

1. Browser-based Frontend
2. FastAPI REST Backend
3. SQLite Database

```text
┌───────────────────────────────┐
│                               │
│     Browser-based Frontend    │
│                               │
│  - HTML structure             │
│  - Basic CSS                  │
│  - JavaScript interactions    │
│  - Product forms              │
│  - Product list               │
│  - Stock operations           │
│                               │
└───────────────┬───────────────┘
                │
                │ HTTP / REST
                ▼
┌───────────────────────────────┐
│                               │
│       FastAPI Backend         │
│                               │
│  - REST endpoints             │
│  - Input validation           │
│  - Business rules             │
│  - Database operations        │
│                               │
└───────────────┬───────────────┘
                │
                │ SQLite access
                ▼
┌───────────────────────────────┐
│                               │
│       SQLite Database         │
│                               │
│  - Products                   │
│  - Stock Movements            │
│                               │
└───────────────────────────────┘
```

---

## Browser-based Frontend

The user interface will be implemented using standard HTML, CSS and JavaScript.

Its responsibility is to provide a simple interface for the inventory manager.

The initial frontend will support the core workflow:

- adding a product;
- viewing products and current stock quantities;
- recording stock increases;
- recording stock decreases.

P2 and P3 functionality may later add:

- editing product information;
- identifying low-stock products;
- viewing stock movement history;
- searching or filtering products.

The frontend will not access the SQLite database directly.

Instead, JavaScript will communicate with the FastAPI backend using HTTP requests to the REST API.

No frontend framework such as React or Vue is planned for the initial version.

---

## REST API Backend

The backend will be implemented using FastAPI.

The REST API acts as the boundary between the frontend and the application logic.

Its responsibilities include:

- receiving HTTP requests from the frontend;
- validating incoming data;
- applying inventory business rules;
- reading and writing persistent data;
- returning appropriate responses to the frontend.

The initial API is expected to include operations similar to:

```text
GET  /products
POST /products

POST /products/{id}/stock-in
POST /products/{id}/stock-out
```

The exact API will be refined during implementation.

Additional endpoints will only be introduced when required by backlog items.

---

## Business Rules

Business rules will be handled by the backend rather than by the frontend.

Examples include:

- a product name cannot be empty;
- stock-in quantities must be greater than zero;
- stock-out quantities must be greater than zero;
- a stock-out operation must not make the current quantity negative;
- every successful stock increase or decrease must create a Stock Movement record.

Keeping these rules in the backend ensures that inventory rules are applied consistently regardless of how the REST API is accessed.

---

## Database

SQLite will provide local persistent storage.

The initial domain contains two main data concepts.

### Product

Represents an item whose inventory is tracked.

Initial information is expected to include:

- ID;
- name;
- current quantity;
- minimum stock level.

### Stock Movement

Represents a successful change in product stock.

Initial information is expected to include:

- ID;
- product ID;
- movement type (`IN` or `OUT`);
- quantity;
- date and time.

Stock movements will be stored from the beginning of stock-operation implementation even though the user-facing movement history is currently a P2 feature.

This ensures that historical stock information will be preserved from the first stock operation.

---

## Example Request Flow

A stock decrease will follow this general flow:

```text
Inventory Manager
       ↓
Browser Interface
       ↓
JavaScript HTTP Request
       ↓
FastAPI REST Endpoint
       ↓
Validate Request
       ↓
Check Current Stock
       ↓
Update Product
       ↓
Create Stock Movement
       ↓
Save Changes in SQLite
       ↓
Return API Response
       ↓
Update Browser Interface
```

For example:

1. The user selects a product.
2. The user requests a stock decrease of 3 units.
3. JavaScript sends the request to the REST API.
4. The backend validates the requested quantity.
5. The backend checks whether enough stock is available.
6. If the operation is valid, the current quantity is decreased.
7. A Stock Movement record is created.
8. The changes are stored in SQLite.
9. The API returns the result.
10. The browser interface displays the updated quantity.

If the requested decrease would result in negative stock, the backend rejects the operation and the inventory data remains unchanged.

---

## Architecture Principles

- Keep the system small and understandable.
- Use the REST API as the boundary between the frontend and application logic.
- Keep business rules in the backend.
- Prevent the frontend from directly accessing or modifying the database.
- Preserve stock movement data from the beginning of stock-operation implementation.
- Avoid unnecessary frontend frameworks or architectural layers.
- Add new architectural components only when they solve a real problem.
- Prefer solutions that can be understood, tested and explained by the developer.

---

# Sprint 1 Architecture Update

During Sprint 1, the initial architecture was implemented and refined.

SQLModel was introduced as the database access layer between FastAPI and SQLite.

The current implemented architecture is:

```text
Browser-based Frontend
        ↓
     HTTP / REST
        ↓
   FastAPI Backend
        ↓
      SQLModel
        ↓
   SQLite Database
```

This refinement was recorded as:

**D-009 — Use SQLModel for Database Access**

SQLModel is responsible for:

- defining database-backed Python models;
- creating the required database tables;
- providing database sessions;
- reading and writing data in SQLite.

The frontend continues to communicate only with the FastAPI REST API and does not access SQLite directly.

## Sprint 1 Implemented Components

The Sprint 1 implementation currently includes:

### Browser Frontend

Implemented using:

- HTML;
- CSS;
- vanilla JavaScript.

The browser interface currently supports:

- entering a product name;
- entering an initial stock quantity;
- entering a minimum stock level;
- creating a product;
- displaying stored products.

### FastAPI Backend

The following endpoints are currently implemented:

```text
GET  /health
GET  /
POST /products
GET  /products
```

`POST /products` validates and creates products.

`GET /products` retrieves products stored in SQLite.

### SQLModel Layer

The implemented Product model contains:

```text
Product
├── id
├── name
├── current_quantity
└── minimum_stock_level
```

Separate models are used for:

- shared product fields;
- database storage;
- product creation input;
- public API output.

### SQLite Persistence

Products created through the REST API are stored in the local SQLite database:

```text
inventory.db
```

The database is created automatically when the FastAPI application starts.

The local database file is excluded from Git because it contains runtime data.

### Current Sprint 1 Request Flow

The implemented product-creation workflow is:

```text
Inventory Manager
        ↓
Browser Product Form
        ↓
JavaScript
        ↓
POST /products
        ↓
FastAPI
        ↓
Input Validation
        ↓
SQLModel Session
        ↓
SQLite
        ↓
Stored Product
        ↓
GET /products
        ↓
Browser Product List
```

## Not Yet Implemented

The following planned architectural elements are not yet implemented at the end of Sprint 1:

- Stock Movement model;
- stock-in endpoint;
- stock-out endpoint;
- stock movement recording;
- stock movement history;
- low-stock behavior.

These remain part of later backlog work.

The Sprint 1 implementation therefore refines the initial architecture without changing its overall client–REST API–database structure.



---

# Sprint 2 Architecture Update

During Sprint 2, the existing architecture was extended to support the complete core stock-management workflow.

The overall architecture remains unchanged:

```text
Browser-based Frontend
        ↓
     HTTP / REST
        ↓
   FastAPI Backend
        ↓
      SQLModel
        ↓
   SQLite Database
```

No additional architectural layer or external dependency was introduced.

## Frontend Changes

The browser interface now supports:

- recording stock increases and decreases;
- displaying updated stock quantities after successful operations;
- displaying insufficient-stock feedback;
- displaying an empty-state message when no products exist.

A shared JavaScript function, `changeStock()`, handles communication with both stock-operation endpoints and reduces code duplication.

The backend remains responsible for enforcing inventory business rules.

## REST API Changes

The following endpoints were introduced during Sprint 2:

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/products/{product_id}/stock-in` | Increase stock |
| POST | `/products/{product_id}/stock-out` | Decrease stock |

Both endpoints use the StockChange request model, which requires a positive quantity.

The backend rejects operations involving nonexistent products, invalid quantities or insufficient stock.

## Database Model

The StockMovement model was introduced alongside the existing Product model.

```text
Product
├── id (PK)
├── name
├── current_quantity
└── minimum_stock_level
        │
        │ 1
        │
        │ 0..*
        ▼
StockMovement
├── id (PK)
├── product_id (FK)
├── movement_type
├── quantity
└── created_at
```

Each Stock Movement belongs to one Product.

Successful stock operations create movement records with type IN or OUT.

## Architecture Decision D-010

Current stock quantities remain stored directly in the Product model, while successful stock changes are recorded separately in the StockMovement model.

The alternative was to calculate current quantities from the opening balance and movement history.

The selected approach simplifies current stock retrieval but introduces a consistency requirement between the two models.

To address this requirement, the product quantity update and corresponding movement record are committed within the same database transaction.

## Stock Operation Flow

```text
Browser Interface
        ↓
Stock Operation Request
        ↓
Backend Validation
        ↓
Check Product and Available Stock
        ↓
Update Product Quantity
        +
Create Stock Movement
        ↓
Single Database Transaction
        ↓
Return Updated Product
        ↓
Refresh Product List
```

Rejected operations do not update the product quantity or create a successful movement record.

## Architecture Verification

The automated test suite was expanded from 8 to 20 tests.

The tests verify successful stock operations, movement recording, input validation, insufficient-stock rejection, exact stock depletion and current stock retrieval.

Both Sprint 2 Pull Requests passed GitHub Actions CI:

- [PR #19 — Stock Increase](https://github.com/gablovicco/project-inventory-manager/pull/19)
- [PR #20 — Stock Decrease and Current Stock](https://github.com/gablovicco/project-inventory-manager/pull/20)

## Remaining Architectural Considerations

The application remains designed for local, single-user inventory management.

Concurrency protection, stronger numeric validation and additional persistence verification remain possible future improvements.

The user-facing stock movement history, product editing, low-stock functionality and search remain separate backlog items.

## Related Documents

- [Domain Model](domain-model.md)
- [Decision Log — D-010](decision-backlog.md)
- [Sprint 2 Plan](sprint-2-plan.md)

