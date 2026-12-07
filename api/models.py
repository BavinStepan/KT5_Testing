from enum import Enum

from pydantic import BaseModel, Field


class PetStatus(str, Enum):
    available = "available"
    pending = "pending"
    sold = "sold"


class OrderStatus(str, Enum):
    placed = "placed"
    approved = "approved"
    delivered = "delivered"


class Category(BaseModel):
    id: int = 0
    name: str = ""


class Tag(BaseModel):
    id: int = 0
    name: str = ""


class Pet(BaseModel):
    id: int
    name: str = Field(min_length=1)
    category: Category | None = None
    photoUrls: list[str] = Field(default_factory=list)
    tags: list[Tag] = Field(default_factory=list)
    status: PetStatus = PetStatus.available


class Order(BaseModel):
    id: int
    petId: int
    quantity: int = Field(ge=0)
    shipDate: str | None = None
    status: OrderStatus = OrderStatus.placed
    complete: bool = False
