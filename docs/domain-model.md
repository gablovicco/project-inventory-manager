
# Domain Model

## Purpose

This document describes the core domain concepts, relationships and business rules of the Inventory Management System as implemented by the end of Sprint 2.

## Domain Scope

The system is designed for a small business or inventory operator managing inventory at a single location.

The core domain is Inventory Management.

The current system supports:

- product creation;
- current stock tracking;
- stock increases and decreases;
- negative stock protection;
- recording successful stock movements.

Product editing, low-stock identification, movement history display and search remain future backlog work.

Purchasing, sales, accounting, supplier management and multiple warehouses are outside the current project scope.

## Domain Glossary

| Term | Definition |
|---|---|
| Inventory Manager | The user responsible for managing products and recording stock changes. |
| Product | An item whose inventory quantity is tracked. |
| Current Quantity | The quantity currently available in inventory. |
| Initial Quantity | The quantity assigned when a product is created. |
| Minimum Stock Level | The threshold used to determine whether a product is low in stock. |
| Stock In | An operation that increases the current quantity. |
| Stock Out | An operation that decreases the current quantity. |
| Stock Movement | A persistent record of a successful stock change. |
| Movement Type | The direction of a movement, represented as IN or OUT. |
| Movement Quantity | The positive number of units added or removed. |
| Low Stock | A condition in which the current quantity is below the minimum stock level. |
| Insufficient Stock | A condition in which the requested stock-out quantity exceeds the available quantity. |

## Core Domain Entities

### Product

The Product entity was implemented during Sprint 1.

| Attribute | Type | Description |
|---|---|---|
| id | Integer | Primary key and unique product identifier. |
| name | String | Required product name. |
| current_quantity | Integer | Current available stock quantity. |
| minimum_stock_level | Integer | Minimum stock threshold. |

A Product retains its identity independently of changes to its attributes.

### Stock Movement

The StockMovement entity was implemented during Sprint 2.

| Attribute | Type | Description |
|---|---|---|
| id | Integer | Primary key and unique movement identifier. |
| product_id | Integer | Foreign key referencing the related Product. |
| movement_type | IN or OUT | Direction of the stock change. |
| quantity | Integer | Positive number of units added or removed. |
| created_at | Date and time | Time at which the movement was recorded. |

A Stock Movement represents a successful stock operation rather than a rejected request.

## Entity Relationship

```text
+-----------------------+
|        Product        |
+-----------------------+
| id (PK)               |
| name                  |
| current_quantity      |
| minimum_stock_level   |
+-----------------------+
            |
            | 1
            |
            | 0..*
+-----------------------+
|    Stock Movement     |
+-----------------------+
| id (PK)               |
| product_id (FK)       |
| movement_type         |
| quantity              |
| created_at            |
+-----------------------+
```

The relationship is one-to-many.

A Product can have zero or more Stock Movement records. Each Stock Movement belongs to one Product.

The backend verifies that the related Product exists before recording a stock operation.

## Business Rules and Domain Invariants

### Product Rules

- Product names cannot be empty or whitespace-only.
- Initial quantities cannot be negative.
- Minimum stock levels cannot be negative.
- Current stock quantities must not become negative.

### Stock Movement Rules

- A stock operation must refer to an existing Product.
- Movement quantities must be greater than zero.
- Movement types must be IN or OUT.
- Every successful stock operation creates a Stock Movement record.
- Rejected operations must not modify the current quantity or movement history.

### Stock In

A successful stock-in operation follows:

```text
New Quantity = Current Quantity + Movement Quantity
```

An IN movement is recorded.

### Stock Out

A successful stock-out operation follows:

```text
New Quantity = Current Quantity - Movement Quantity
```

An OUT movement is recorded.

If the requested quantity exceeds the available stock, the operation is rejected with HTTP 409 Conflict.

A stock decrease that results in exactly zero remaining units is valid.

## Example Domain Scenario

A product is created with an initial quantity of 10 and a minimum stock level of 3.

| Operation | Current Quantity | Stock Movement |
|---|---:|---|
| Create product | 10 | None |
| Stock In: 5 units | 15 | IN, 5 |
| Stock Out: 4 units | 11 | OUT, 4 |
| Stock Out: 20 units | 11 | None — rejected |
| Stock Out: 9 units | 2 | OUT, 9 |

The final quantity is 2, which is below the minimum stock level.

The explicit low-stock display remains a future P2 feature.

The initial quantity is treated as an opening balance rather than a separate stock movement.

## Data Consistency

Following architecture decision D-010, the current quantity is stored directly in the Product model.

Successful stock operations:

1. Validate the requested operation.
2. Update the product quantity.
3. Create a Stock Movement record.
4. Commit both changes within the same database transaction.

Automated tests verify successful operations, movement recording and unchanged data after rejected operations.

The current implementation is designed for sequential operations in a local, single-user environment. Additional concurrency protection and database-failure testing remain future considerations.

## Bounded Context and Context Map

The project contains one bounded context:

**Inventory Management**

```text
+----------------------------------+
|      Inventory Management        |
|                                  |
|  Product                         |
|  Current Stock                   |
|  Stock In / Stock Out            |
|  Stock Movement                  |
|  Low Stock                       |
+----------------------------------+
```

A separate context map is unnecessary because the project contains only one bounded context.

Product and Stock Movement share the same inventory-related vocabulary and business rules.

The browser frontend, REST API and database are technical components rather than separate bounded contexts.

A context map may become useful if additional business domains or external integrations are introduced.

## Relationship to the Product Backlog

| User Story | Related Domain Concepts | Status |
|---|---|---|
| US-01 — Add a Product | Product, Initial Quantity, Minimum Stock Level | Done |
| US-02 — View Products and Current Stock | Product, Current Quantity | Done |
| US-03 — Edit Product Information | Product | Backlog |
| US-04 — Record Stock Increase | Product, Stock In, Stock Movement | Done |
| US-05 — Record Stock Decrease | Product, Stock Out, Stock Movement, Insufficient Stock | Done |
| US-06 — Identify Low-Stock Products | Current Quantity, Minimum Stock Level, Low Stock | Backlog |
| US-07 — View Stock Movement History | Stock Movement, Product | Backlog |
| US-08 — Search or Filter Products | Product | Backlog |

## Related Documents

- [Architecture](architecture.md)
- [Decision Log — D-010](decision-backlog.md)
- [Sprint 2 Plan](sprint-2-plan.md)
