from pydantic import Field

from models.base_model import ApiModel


class IngredientModel(ApiModel):
    id: str = Field(alias="_id")
    name: str
    type: str
    proteins: int
    fat: int
    carbohydrates: int
    calories: int
    price: int
    image: str
    image_mobile: str
    image_large: str
    v: int = Field(alias="__v")


class IngredientsResponse(ApiModel):
    success: bool
    data: list[IngredientModel]
