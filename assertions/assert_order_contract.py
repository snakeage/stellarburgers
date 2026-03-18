from models.order_models import CreateOrderResponse, ErrorResponse, OrdersResponse


def assert_orders_received(resp):
    assert resp.status_code == 200

    parsed = OrdersResponse.model_validate(resp.json())

    assert parsed.success is True
    assert parsed.orders

    return parsed


def assert_order_created(resp):
    assert resp.status_code == 200

    parsed = CreateOrderResponse.model_validate(resp.json())

    assert parsed.success is True
    assert parsed.order
    assert parsed.order.number > 0

    return parsed


def assert_error_unauthorized(resp):
    assert resp.status_code == 401

    parsed = ErrorResponse.model_validate(resp.json())

    assert parsed.success is False

    return parsed
