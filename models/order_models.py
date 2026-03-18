from pydantic import Field

from models.base_model import ApiModel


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


class CreateOrderData(ApiModel):
    number: int


class CreateOrderResponse(ApiModel):
    success: bool
    name: str
    order: CreateOrderData


class ErrorResponse(ApiModel):
    success: bool
    message: str
