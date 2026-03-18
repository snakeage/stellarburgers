from assertions.assert_ingredients_contract import assert_ingredients_received
from assertions.assert_order_contract import (
    assert_error_unauthorized,
    assert_order_created,
    assert_orders_received,
)
from models.order_models import CreateOrderRequest


class TestOrderApi:
    def test_get_all_orders(self, orders_client):
        resp = orders_client.get_all_orders()
        assert_orders_received(resp)

    def test_create_order(self, ingredients_client, orders_client):
        resp = ingredients_client.get_ingredients()
        parsed = assert_ingredients_received(resp)

        ingredient_ids = [ingredient.id for ingredient in parsed.data[:3]]

        payload = CreateOrderRequest(ingredients=ingredient_ids)

        resp_create = orders_client.create_order(payload)
        assert_order_created(resp_create)

    def test_get_users_orders(self, ingredients_client, orders_client, registered_user):
        resp = ingredients_client.get_ingredients()
        parsed = assert_ingredients_received(resp)

        ingredient_ids = [ingredient.id for ingredient in parsed.data[:3]]

        payload = CreateOrderRequest(ingredients=ingredient_ids)

        resp_create = orders_client.create_order(payload, access_token=registered_user.access_token)
        assert_order_created(resp_create)

        resp_user_orders = orders_client.get_user_orders(access_token=registered_user.access_token)
        assert_orders_received(resp_user_orders)

    def test_get_users_orders_without_token(self, orders_client):
        resp_user_orders = orders_client.get_user_orders(access_token=None)

        assert_error_unauthorized(resp_user_orders)
