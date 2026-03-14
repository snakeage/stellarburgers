from assertions.assert_ingredients_contract import assert_ingredients_received


class TestIngredientsApi:
    def test_get_ingredients(self, ingredients_client):
        resp = ingredients_client.get_ingredients()

        assert_ingredients_received(resp)
