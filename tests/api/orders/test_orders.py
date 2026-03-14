from assertions.assert_order_contract import assert_orders_received


class TestOrderApi:
    def test_get_all_orders(self, orders_client):
        resp = orders_client.get_all_orders()
        assert_orders_received(resp)
