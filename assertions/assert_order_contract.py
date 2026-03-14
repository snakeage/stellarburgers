from models.order_models import AllOrderResponse


def assert_orders_received(resp):
    assert resp.status_code == 200

    parsed = AllOrderResponse.model_validate(resp.json())

    assert parsed.success is True

    assert parsed.orders

    return parsed
