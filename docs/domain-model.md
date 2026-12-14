# Domain Model

## Purpose

This document describes the core domain concepts, relationships and business rules of the Inventory Management System.

The domain model extends the initial project glossary and architecture with the stock-management concepts planned for Sprint 2.

## Domain Scope

The system is designed for a small business or inventory operator managing inventory at a single location.

The core domain is Inventory Management.

The primary responsibilities of the system are:

- managing products;
- tracking current stock quantities;
- recording stock increases and decreases;
- preventing negative stock;
- preserving the history of successful stock changes;
- identifying products below their minimum stock level.

Advanced business areas such as purchasing, sales, accounting, supplier management and warehouse management across multiple locations are outside the current project scope.

## Domain Glossary

| Term | Definition |
|---|---|
| Inventory Manager | The user responsible for managing products and recording stock changes. |
| Product | An item whose inventory quantity is tracked by the system. |
| Current Quantity | The quantity of a product currently available in inventory. |
| Initial Quantity | The quantity assigned to a product when it is first created. |
| Minimum Stock Level | The threshold used to determine whether a product is low in stock. |
| Stock In | An operation that increases the current quantity of a product. |
| Stock Out | An operation that decreases the current quantity of a product. |
| Stock Movement | A persistent record of a successful stock increase or decrease. |
| Movement Type | The direction of a stock movement, represented as IN or OUT. |
| Movement Quantity | The positive number of units added or removed during a stock operation. |
| Low Stock | A condition in which the current quantity is below the minimum stock level. |
| Insufficient Stock | A condition in which the requested stock-out quantity exceeds the available current quantity. |

## Core Domain Entities

### Product

Product represents an item tracked by the inventory system.

The Product entity was introduced during Sprint 1.

Its planned attributes remain:

| Attribute | Type | Description |
|---|---|---|
| id | Integer | Unique product identifier and primary key. |
| name | String | Required product name. |
| current_quantity | Integer | Current available stock quantity. |
| minimum_stock_level | Integer | Minimum stock threshold. |

A Product has its own identity and remains identifiable even when its name or quantity changes.

### Stock Movement

Stock Movement represents a successful change in the quantity of an existing product.

It is introduced as a planned implemented entity for Sprint 2.

Its planned attributes are:

| Attribute | Type | Description |
|---|---|---|
| id | Integer | Unique movement identifier and primary key. |
| product_id | Integer | Identifier of the related Product. |
| movement_type | IN or OUT | Direction of the stock change. |
| quantity | Integer | Positive number of units added or removed. |
| created_at | Date and time | Time at which the stock movement was recorded. |

A Stock Movement records a completed stock operation rather than a requested or rejected operation.

Existing movement records are intended to preserve historical stock information.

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

The relationship between Product and Stock Movement is one-to-many.

- A Product can have zero or more Stock Movement records.
- Each Stock Movement belongs to exactly one Product.
- A Stock Movement cannot represent a stock operation for a nonexistent Product.

The `product_id` field links a Stock Movement to its related Product.

## Business Rules and Domain Invariants

### Product Rules

- A product name is required and cannot be empty or whitespace-only.
- The initial product quantity cannot be negative.
- The current product quantity must never become negative.
- The minimum stock level cannot be negative.

### Stock Movement Rules

- A stock operation must refer to an existing Product.
- The movement quantity must be greater than zero.
- The movement type must be either IN or OUT.
- Every successful stock increase or decrease must create a Stock Movement record.
- Each movement must preserve the related product, movement type, quantity and date/time.
- A rejected stock operation must not create a successful Stock Movement record.

### Stock In Rules

A successful stock-in operation increases the current quantity by the requested amount.

```text
New Quantity = Current Quantity + Movement Quantity
```

The operation must also create a Stock Movement with movement type IN.

### Stock Out Rules

A successful stock-out operation decreases the current quantity by the requested amount.

```text
New Quantity = Current Quantity - Movement Quantity
```

The requested quantity must not exceed the current available quantity.

If the resulting quantity would be negative, the operation must be rejected.

A successful operation must create a Stock Movement with movement type OUT.

A rejected operation must leave both the current quantity and movement history unchanged.

## Example Domain Scenario

A product is created with an initial quantity of 10 units and a minimum stock level of 3 units.

| Operation | Current Quantity | Stock Movement |
|---|---:|---|
| Create product | 10 | None |
| Stock In: 5 units | 15 | IN, 5 |
| Stock Out: 4 units | 11 | OUT, 4 |
| Stock Out: 20 units | 11 | None — rejected |
| Stock Out: 9 units | 2 | OUT, 9 |

The final current quantity is 2 units.

The product is therefore below its minimum stock level.

The explicit low-stock display and stock movement history interface remain separate P2 backlog items.

For the current design, the initial quantity assigned during product creation is treated as the opening balance rather than a separate stock-in operation.

## Data Consistency

The current quantity and Stock Movement history must remain consistent.

For a successful stock operation:

1. The requested operation is validated.
2. The current product quantity is updated.
3. A Stock Movement record is created.
4. Both changes are committed within the same database transaction.

If the operation cannot be completed successfully, neither change should be committed.

This prevents situations in which a product quantity changes without a corresponding movement record, or a movement is recorded without the corresponding quantity change.

## Bounded Context and Context Map

The current project contains one bounded context:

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

A separate context map is unnecessary for the current project.

A context map is useful when multiple bounded contexts exist and their relationships, responsibilities and integration boundaries need to be described.

In the current system, Product and Stock Movement belong to the same domain and share a consistent inventory-related vocabulary and business rules.

The project does not currently contain separate purchasing, sales, accounting or supplier-management contexts. It also has no external business-system integrations.

The browser frontend, REST API and database are technical components of the same application rather than separate bounded contexts.

Creating additional bounded contexts at this stage would introduce unnecessary complexity without addressing a current product requirement.

If the product scope expands to include additional business domains, the need for a context map can be reconsidered.

## Relationship to the Product Backlog

| User Story | Related Domain Concepts |
|---|---|
| US-01 — Add a Product | Product, Initial Quantity, Minimum Stock Level |
| US-02 — View Products and Current Stock | Product, Current Quantity |
| US-03 — Edit Product Information | Product |
| US-04 — Record Stock Increase | Product, Stock In, Stock Movement |
| US-05 — Record Stock Decrease | Product, Stock Out, Stock Movement, Insufficient Stock |
| US-06 — Identify Low-Stock Products | Current Quantity, Minimum Stock Level, Low Stock |
| US-07 — View Stock Movement History | Stock Movement, Product |
| US-08 — Search or Filter Products | Product |

Sprint 2 focuses on implementing and verifying the domain behavior required by US-02, US-04 and US-05.

The domain model may be refined during implementation when new technical or business requirements justify a change.
