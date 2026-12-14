
from datetime import datetime, timezone
from enum import Enum

from pydantic import field_validator
from sqlmodel import Field, SQLModel


class ProductBase(SQLModel):
    name: str
    current_quantity: int = Field(default=0, ge=0)
    minimum_stock_level: int = Field(default=0, ge=0)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Product name cannot be empty")

        return value


class Product(ProductBase, table=True):
    id: int | None = Field(default=None, primary_key=True)


class ProductCreate(ProductBase):
    pass


class ProductPublic(ProductBase):
    id: int


class MovementType(str, Enum):
    IN = "IN"
    OUT = "OUT"


class StockMovement(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    product_id: int = Field(foreign_key="product.id")
    movement_type: MovementType
    quantity: int = Field(gt=0)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class StockChange(SQLModel):
    quantity: int = Field(gt=0)
