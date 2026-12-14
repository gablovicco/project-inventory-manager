
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlmodel import Session, select

from app.database import create_db_and_tables, get_session
from app.models import (
    Product,
    ProductCreate,
    ProductPublic,
    MovementType,
    StockMovement,
    StockChange,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)
app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/", response_class=FileResponse)
def read_index():
    return "app/static/index.html"


@app.post("/products", response_model=ProductPublic, status_code=201)
def create_product(
    product: ProductCreate,
    session: Annotated[Session, Depends(get_session)],
):
    db_product = Product.model_validate(product)

    session.add(db_product)
    session.commit()
    session.refresh(db_product)

    return db_product


@app.get("/products", response_model=list[ProductPublic])
def read_products(
    session: Annotated[Session, Depends(get_session)],
):
    products = session.exec(select(Product)).all()
    return products


@app.post("/products/{product_id}/stock-in", response_model=ProductPublic)
def stock_in(
    product_id: int,
    stock_change: StockChange,
    session: Annotated[Session, Depends(get_session)],
):
    product = session.get(Product, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    product.current_quantity += stock_change.quantity

    movement = StockMovement(
        product_id=product_id,
        movement_type=MovementType.IN,
        quantity=stock_change.quantity,
    )

    session.add(product)
    session.add(movement)
    session.commit()
    session.refresh(product)

    return product


@app.post("/products/{product_id}/stock-out", response_model=ProductPublic)
def stock_out(
    product_id: int,
    stock_change: StockChange,
    session: Annotated[Session, Depends(get_session)],
):
    product = session.get(Product, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    if stock_change.quantity > product.current_quantity:
        raise HTTPException(
            status_code=409,
            detail="Insufficient stock",
        )

    product.current_quantity -= stock_change.quantity

    movement = StockMovement(
        product_id=product_id,
        movement_type=MovementType.OUT,
        quantity=stock_change.quantity,
    )

    session.add(product)
    session.add(movement)
    session.commit()
    session.refresh(product)

    return product
