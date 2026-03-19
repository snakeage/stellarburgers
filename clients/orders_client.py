from constants import Orders
from models.order_models import CreateOrderRequest


class Order:
    def __init__(self, requester):
        self.requester = requester

    def create_order(self, payload: CreateOrderRequest, access_token=None):
        headers = {}
        if access_token:
            headers["Authorization"] = access_token

        return self.requester.send_request(
            method="POST",
            endpoint=Orders.CREATE,
            data=payload.model_dump(by_alias=True, exclude_none=True),
            headers=headers or None,
        )

    def get_all_orders(self):
        return self.requester.send_request(
            method="GET",
            endpoint=Orders.ALL_ORDERS,
        )

    def get_user_orders(self, access_token=None):
        headers = {}
        if access_token:
            headers["Authorization"] = access_token

        return self.requester.send_request(
            method="GET",
            endpoint=Orders.USER,
            headers=headers or None,
        )
