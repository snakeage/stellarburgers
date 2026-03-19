from models.ingredient_models import IngredientsResponse


def assert_ingredients_received(resp):
    assert resp.status_code == 200

    parsed = IngredientsResponse.model_validate(resp.json())

    assert parsed.success is True

    assert parsed.data

    return parsed
