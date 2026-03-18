from pydantic import Field

from models.base_model import ApiModel
from models.ingredient_models import IngredientModel


class OrderSummary(ApiModel):
    id: str = Field(alias="_id")
    ingredients: list[str]
    status: str
    name: str
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")
    number: int


class OrdersResponse(ApiModel):
    success: bool
    orders: list[OrderSummary]
    total: int
    total_today: int = Field(alias="totalToday")


class CreateOrderRequest(ApiModel):
    ingredients: list[str]


class CreateOrderOwner(ApiModel):
    name: str
    email: str
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateOrderData(ApiModel):
    ingredients: list[IngredientModel]
    id: str = Field(alias="_id")
    owner: CreateOrderOwner
    status: str
    name: str
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")
    number: int
    price: int


class CreateOrderResponse(ApiModel):
    success: bool
    name: str
    order: CreateOrderData


class ErrorResponse(ApiModel):
    success: bool
    message: str
