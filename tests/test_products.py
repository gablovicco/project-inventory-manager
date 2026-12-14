
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel, create_engine, select

from app.database import get_session
from app.main import app
from app.models import MovementType, StockMovement


test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)


def get_test_session():
    with Session(test_engine) as session:
        yield session


app.dependency_overrides[get_session] = get_test_session

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_database():
    SQLModel.metadata.drop_all(test_engine)
    SQLModel.metadata.create_all(test_engine)
    yield


def test_create_product():
    response = client.post(
        "/products",
        json={
            "name": "Keyboard",
            "current_quantity": 10,
            "minimum_stock_level": 3,
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Keyboard"
    assert data["current_quantity"] == 10
    assert data["minimum_stock_level"] == 3
    assert isinstance(data["id"], int)


def test_create_product_rejects_negative_quantity():
    response = client.post(
        "/products",
        json={
            "name": "Mouse",
            "current_quantity": -5,
            "minimum_stock_level": 2,
        },
    )

    assert response.status_code == 422


def test_create_product_rejects_negative_minimum_stock_level():
    response = client.post(
        "/products",
        json={
            "name": "Mouse",
            "current_quantity": 5,
            "minimum_stock_level": -1,
        },
    )

    assert response.status_code == 422


def test_create_product_rejects_empty_name():
    response = client.post(
        "/products",
        json={
            "name": "   ",
            "current_quantity": 5,
            "minimum_stock_level": 2,
        },
    )

    assert response.status_code == 422


def test_create_product_trims_name():
    response = client.post(
        "/products",
        json={
            "name": "  Mouse  ",
            "current_quantity": 5,
            "minimum_stock_level": 2,
        },
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Mouse"


def test_read_products():
    client.post(
        "/products",
        json={
            "name": "Keyboard",
            "current_quantity": 10,
            "minimum_stock_level": 3,
        },
    )

    response = client.get("/products")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["name"] == "Keyboard"
    assert data[0]["current_quantity"] == 10
    assert data[0]["minimum_stock_level"] == 3


def test_home_page():
    response = client.get("/")

    assert response.status_code == 200
    assert "Inventory Manager" in response.text
    assert "Add Product" in response.text


def create_test_product():
    response = client.post(
        "/products",
        json={
            "name": "Keyboard",
            "current_quantity": 10,
            "minimum_stock_level": 3,
        },
    )

    assert response.status_code == 201

    return response.json()["id"]


def test_stock_in_increases_quantity_and_creates_movement():
    product_id = create_test_product()

    response = client.post(
        f"/products/{product_id}/stock-in",
        json={"quantity": 5},
    )

    assert response.status_code == 200
    assert response.json()["current_quantity"] == 15

    products = client.get("/products").json()

    assert products[0]["current_quantity"] == 15

    with Session(test_engine) as session:
        movements = session.exec(select(StockMovement)).all()

        assert len(movements) == 1

        movement = movements[0]

        assert movement.product_id == product_id
        assert movement.movement_type == MovementType.IN
        assert movement.quantity == 5
        assert movement.created_at is not None


@pytest.mark.parametrize("quantity", [0, -5])
def test_stock_in_rejects_invalid_quantity(quantity):
    product_id = create_test_product()

    response = client.post(
        f"/products/{product_id}/stock-in",
        json={"quantity": quantity},
    )

    assert response.status_code == 422

    products = client.get("/products").json()

    assert products[0]["current_quantity"] == 10

    with Session(test_engine) as session:
        movements = session.exec(select(StockMovement)).all()

        assert len(movements) == 0


def test_stock_in_rejects_nonexistent_product():
    response = client.post(
        "/products/99999/stock-in",
        json={"quantity": 5},
    )

    assert response.status_code == 404

    with Session(test_engine) as session:
        movements = session.exec(select(StockMovement)).all()

        assert len(movements) == 0


def test_stock_out_decreases_quantity_and_creates_movement():
    product_id = create_test_product()

    response = client.post(
        f"/products/{product_id}/stock-out",
        json={"quantity": 3},
    )

    assert response.status_code == 200
    assert response.json()["current_quantity"] == 8

    products = client.get("/products").json()

    assert products[0]["current_quantity"] == 7

    with Session(test_engine) as session:
        movements = session.exec(select(StockMovement)).all()

        assert len(movements) == 1

        movement = movements[0]

        assert movement.product_id == product_id
        assert movement.movement_type == MovementType.OUT
        assert movement.quantity == 3
        assert movement.created_at is not None


def test_stock_out_allows_exact_stock_depletion():
    product_id = create_test_product()

    response = client.post(
        f"/products/{product_id}/stock-out",
        json={"quantity": 10},
    )

    assert response.status_code == 200
    assert response.json()["current_quantity"] == 0

    products = client.get("/products").json()

    assert products[0]["current_quantity"] == 0

    with Session(test_engine) as session:
        movements = session.exec(select(StockMovement)).all()

        assert len(movements) == 1
        assert movements[0].movement_type == MovementType.OUT
        assert movements[0].quantity == 10


def test_stock_out_rejects_insufficient_stock():
    product_id = create_test_product()

    response = client.post(
        f"/products/{product_id}/stock-out",
        json={"quantity": 11},
    )

    assert response.status_code == 409
    assert response.json()["detail"] == "Insufficient stock"

    products = client.get("/products").json()

    assert products[0]["current_quantity"] == 10

    with Session(test_engine) as session:
        movements = session.exec(select(StockMovement)).all()

        assert len(movements) == 0


@pytest.mark.parametrize("quantity", [0, -5])
def test_stock_out_rejects_invalid_quantity(quantity):
    product_id = create_test_product()

    response = client.post(
        f"/products/{product_id}/stock-out",
        json={"quantity": quantity},
    )

    assert response.status_code == 422

    products = client.get("/products").json()

    assert products[0]["current_quantity"] == 10

    with Session(test_engine) as session:
        movements = session.exec(select(StockMovement)).all()

        assert len(movements) == 0


def test_stock_out_rejects_nonexistent_product():
    response = client.post(
        "/products/99999/stock-out",
        json={"quantity": 5},
    )

    assert response.status_code == 404

    with Session(test_engine) as session:
        movements = session.exec(select(StockMovement)).all()

        assert len(movements) == 0
def test_read_products_returns_empty_list():
    response = client.get("/products")

    assert response.status_code == 200
    assert response.json() == []


def test_read_products_reflects_latest_stock_operations():
    product_id = create_test_product()

    stock_in_response = client.post(
        f"/products/{product_id}/stock-in",
        json={"quantity": 5},
    )

    assert stock_in_response.status_code == 200

    stock_out_response = client.post(
        f"/products/{product_id}/stock-out",
        json={"quantity": 3},
    )

    assert stock_out_response.status_code == 200

    response = client.get("/products")

    assert response.status_code == 200

    products = response.json()

    assert len(products) == 1
    assert products[0]["id"] == product_id
    assert products[0]["name"] == "Keyboard"
    assert products[0]["current_quantity"] == 12