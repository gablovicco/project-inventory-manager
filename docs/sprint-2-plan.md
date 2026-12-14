# Sprint 2 Plan

## Sprint Goal

Implement the core stock-management workflow by allowing the inventory manager to view current stock, record stock increases and decreases, prevent negative stock, and preserve each successful stock change as a stock movement.

## Selected Product Work

Sprint 2 focuses on the remaining P1 inventory workflows that depend on each other.

### US-02 — View Products and Current Stock

**Priority:** P1 — Must Have

The user should be able to view the current state of the inventory.

The acceptance criteria require that:

- the product list can be opened;
- each product displays its name and current stock quantity;
- products stored in the database are shown;
- the displayed quantity reflects the latest completed stock operation;
- an empty inventory is shown without an error.

Some product-list functionality was already implemented during Sprint 1 to support US-01.

US-02 remained open because the stock-operation workflow did not yet exist and its complete acceptance criteria could therefore not be demonstrated.

### US-04 — Record Stock Increase

**Priority:** P1 — Must Have

The user should be able to select an existing product and record incoming stock.

A successful stock increase must:

- accept a quantity greater than zero;
- increase the product's current quantity;
- create a Stock Movement record;
- store the related product, movement quantity, movement type and date/time;
- make the updated stock quantity visible to the user.

### US-05 — Record Stock Decrease

**Priority:** P1 — Must Have

The user should be able to select an existing product and record outgoing stock.

A successful stock decrease must:

- accept a quantity greater than zero;
- decrease the product's current quantity;
- create a Stock Movement record;
- store the related product, movement quantity, movement type and date/time;
- make the updated stock quantity visible to the user.

A stock decrease must be rejected if it would make the current quantity negative.

## Why These Stories Are Combined in Sprint 2

US-02, US-04 and US-05 form one connected inventory workflow.

US-02 requires the displayed quantity to reflect the latest completed stock operation. This behavior cannot be fully demonstrated until stock-in and stock-out operations exist.

For this reason, Sprint 2 will implement the stock-changing workflows and then evaluate US-02 against its complete acceptance criteria.

The intended workflow is:

```text
Existing Product
       │
       ├───────────────┐
       │               │
       ▼               ▼
   Stock In         Stock Out
       │               │
       │          Validate Stock
       │               │
       └───────┬───────┘
               ▼
      Update Current Quantity
               │
               ▼
      Create Stock Movement
               │
               ▼
           Persist Data
               │
               ▼
      Refresh Product List
```

## Domain Work

Sprint 2 introduces Stock Movement as an implemented domain concept.

The planned relationship is:

```text
Product
   │
   │ 1
   │
   │ *
   ▼
Stock Movement
```

A Product can have many Stock Movement records.

A Stock Movement belongs to one Product and records a successful stock change.

The detailed domain model and domain rules will be documented separately during Sprint 2.

## Planned Architecture Work

Sprint 2 will extend the existing architecture without introducing a new application layer.

The current structure remains:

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

The backend will be extended with:

- a Stock Movement database model;
- stock-in behavior;
- stock-out behavior;
- negative-stock protection;
- consistent updates of Product quantity and Stock Movement data.

An architecture decision will document how current quantity and movement history are stored, including the considered alternative and the consequences of the selected approach.

## Planned API Work

The planned stock-operation API includes operations equivalent to:

```text
POST /products/{id}/stock-in
POST /products/{id}/stock-out
```

The exact request and response models will be refined during implementation.

The existing product endpoints will remain available:

```text
POST /products
GET  /products
```

## Planned Acceptance Tests

Automated tests will be added for the important Sprint 2 acceptance behavior.

Planned tests include:

- a valid stock increase increases the current quantity;
- a stock-in quantity of zero or less is rejected;
- a successful stock increase creates a Stock Movement record;
- a valid stock decrease decreases the current quantity;
- a stock-out quantity of zero or less is rejected;
- a stock decrease that would make stock negative is rejected;
- a rejected stock decrease does not change the stored quantity;
- a rejected stock decrease does not create a successful Stock Movement record;
- a successful stock decrease creates a Stock Movement record;
- movement records contain the related product, quantity, movement type and date/time;
- the product list reflects the latest successful stock operation;
- an empty product list can be displayed without an application error.

Existing Sprint 1 tests must continue to pass.

## Planned Working Increments and Pull Requests

Sprint 2 work will be divided into reviewable increments instead of one large implementation change.

The first planned increment will establish the Stock Movement foundation and implement the stock-in workflow.

The second planned increment will implement stock-out, negative-stock protection and complete the remaining US-02 behavior.

Each implementation increment should:

- be developed on a feature branch;
- include relevant automated tests;
- be reviewed before merge;
- pass GitHub Actions CI;
- be merged into `main` only after the applicable Definition of Done criteria are satisfied.

## Sprint 1 Improvement Experiment

The Sprint 1 retrospective identified repeated branch divergence and push rejection caused by switching between local PyCharm changes and GitHub web edits on the same active branch.

Sprint 2 will explicitly test the following improvement:

- implementation changes will be made locally in PyCharm;
- documentation changes will be grouped after implementation work whenever practical;
- before continuing local work after a GitHub web edit, the latest remote changes will be pulled first.

The experiment will be considered successful if the repeated local/remote branch-divergence problem from Sprint 1 does not recur during Sprint 2.

The result of this experiment will be recorded in the Sprint 2 retrospective.

## Review and Feedback Plan

Sprint 2 implementation will be reviewed through Pull Requests and CI.

External peer feedback will also be collected on the working increment when practical.

Review findings will be recorded and evaluated before the Sprint 2 retrospective.

Feedback may result in backlog changes, but new work will only be added when it supports the product goal or addresses a clear reliability problem.

## Expected Sprint 2 Increment

If the Sprint Goal is achieved, the application will be able to:

- show the current inventory;
- record incoming stock;
- record outgoing stock;
- prevent outgoing stock from making inventory negative;
- update the displayed current quantity after successful operations;
- preserve successful stock changes as Stock Movement records.

This will extend the Sprint 1 product-creation workflow into the first complete stock-management workflow.
