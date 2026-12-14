
# Project Inventory Manager

A simple inventory management system developed for the Software Development Methodologies semester project.

The project is developed as a solo project and follows an iterative development process using Scrum with selected XP practices.

## Technology Stack

- Python
- FastAPI
- SQLModel
- SQLite
- HTML, CSS and JavaScript
- pytest
- GitHub Actions

## Current Architecture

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

The application is designed as a local, single-user inventory management system.

## Current Functionality

The Sprint 2 increment supports:

- Creating products with an initial quantity and minimum stock level.
- Viewing stored products and current stock quantities.
- Recording stock increases.
- Recording stock decreases.
- Preventing negative stock during stock-out operations.
- Recording successful stock changes as Stock Movement records.
- Updating the displayed quantity after successful operations.
- Displaying an empty-state message when no products exist.

## Requirements

- Python 3.13
- Git

## Setup

Clone the repository:

```bash
git clone https://github.com/gablovicco/project-inventory-manager.git
cd project-inventory-manager
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

From the project root directory, run:

```bash
uvicorn app.main:app --reload
```

Open the browser interface:

http://127.0.0.1:8000/

Interactive API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check application health |
| POST | `/products` | Create a product |
| GET | `/products` | View products and current stock |
| POST | `/products/{product_id}/stock-in` | Increase stock |
| POST | `/products/{product_id}/stock-out` | Decrease stock |

Stock operations require a positive quantity.

Example request:

```json
{
  "quantity": 5
}
```

Stock operations return the following HTTP status codes:

| Status | Meaning |
|---|---|
| 200 | Successful operation |
| 404 | Product not found |
| 409 | Insufficient stock |
| 422 | Invalid input |

## Persistence

Products and Stock Movement records are stored in a local SQLite database using SQLModel.

The database contains two main entities:

- Product
- Stock Movement

A Product can have multiple Stock Movement records.

Each successful stock operation updates the current product quantity and creates a movement record within the same database transaction.

The local database file is `inventory.db` and is excluded from Git.

The initial quantity assigned during product creation is treated as an opening balance rather than a separate stock movement.

## Automated Testing

With the virtual environment activated, run:

```bash
python -m pytest
```

The Sprint 2 local test result is:

```text
20 passed, 1 warning
```

The automated test suite covers:

- Application health.
- Product creation and input validation.
- Product retrieval.
- Stock increases and decreases.
- Stock movement recording.
- Rejection of invalid stock operations.
- Negative stock protection.
- Exact stock depletion.
- Empty product lists.
- Current quantities after multiple stock operations.

Product API tests use an isolated in-memory SQLite database without modifying the local application database.

Browser behavior is additionally verified through manual testing.

## Continuous Integration

GitHub Actions runs the automated test suite on Pull Requests and pushes to the `main` branch.

Sprint 2 Pull Requests:

- [PR #19 — Stock Increase](https://github.com/gablovicco/project-inventory-manager/pull/19)
- [PR #20 — Stock Decrease and Current Stock](https://github.com/gablovicco/project-inventory-manager/pull/20)

Both Pull Requests passed CI before being merged into `main`.

## Development Progress

| User Story | Priority | Status |
|---|---|---|
| US-01 — Add a Product | P1 | Done |
| US-02 — View Products and Current Stock | P1 | Done |
| US-04 — Record Stock Increase | P1 | Done |
| US-05 — Record Stock Decrease | P1 | Done |
| US-03 — Edit Product Information | P2 | Backlog |
| US-06 — Identify Low-Stock Products | P2 | Backlog |
| US-07 — View Stock Movement History | P2 | Backlog |
| US-08 — Search or Filter Products | P3 | Backlog |

All planned P1 product stories have been implemented.

## Project Documentation

Project documentation is available in the `docs/` directory.

Key documents:

- [Architecture](docs/architecture.md)
- [Domain Model](docs/domain-model.md)
- [Decision Log](docs/decision-backlog.md)
- [Sprint 1 Plan](docs/sprint-1-plan.md)
- [Sprint 1 Review and Retrospective](docs/sprint-1-review-retrospective.md)
- [Sprint 2 Plan](docs/sprint-2-plan.md)
- [Living Report](docs/living-report.md)

## Project Board

Development progress and backlog items are tracked using the [GitHub Project Board](https://github.com/users/gablovicco/projects/2).
