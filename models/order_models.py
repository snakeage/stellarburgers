from pydantic import Field

from models.base_model import ApiModel


class OrderModel(ApiModel):
    id: str = Field(alias="_id")
    ingredients: list[str]
    status: str
    name: str
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")
    number: int


class AllOrderResponse(ApiModel):
    success: bool
    orders: list[OrderModel]
    total: int
    total_today: int = Field(alias="totalToday")


class CreateOrderRequest(ApiModel):
    ingredients: list[str]


class OrderInfo(ApiModel):
    number: int


class CreateOrderResponse(ApiModel):
    name: str
    order: OrderInfo
    success: bool
