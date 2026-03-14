from constants import Orders
from models.order_models import CreateOrderRequest


class Order:
    def __init__(self, requester):
        self.requester = requester

    def create_order(self, payload: CreateOrderRequest):
        return self.requester.send_request(
            method="POST",
            endpoint=Orders.CREATE,
            data=payload.model_dump(by_alias=True, exclude_none=True),
        )

    def get_all_orders(self):
        return self.requester.send_request(
            method="GET",
            endpoint=Orders.ALL_ORDERS,
        )

    def get_user_orders(self, access_token):
        return self.requester.send_request(
            method="GET",
            endpoint=Orders.USER,
            headers={
                "Authorization": access_token,
            },
        )
