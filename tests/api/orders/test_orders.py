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

    def test_create_order(self, ingredient_ids, orders_client):
        payload = CreateOrderRequest(ingredients=ingredient_ids)

        resp_create = orders_client.create_order(payload)
        assert_order_created(resp_create)

    def test_get_users_orders(self, ingredient_ids, orders_client, registered_user):
        payload = CreateOrderRequest(ingredients=ingredient_ids)

        resp_create = orders_client.create_order(payload, access_token=registered_user.access_token)
        parsed_create = assert_order_created(resp_create)

        resp_user_orders = orders_client.get_user_orders(access_token=registered_user.access_token)
        parsed_got = assert_orders_received(resp_user_orders)

        assert any(order.number == parsed_create.order.number for order in parsed_got.orders)

    def test_get_users_orders_without_token(self, orders_client):
        resp_user_orders = orders_client.get_user_orders()

        assert_error_unauthorized(resp_user_orders)
