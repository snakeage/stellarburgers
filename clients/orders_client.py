from constants import Orders


class Order:
    def __init__(self, requester):
        self.requester = requester

    def create_order(self, payload, access_token=None):
        return self.requester.send_request(method="POST", endpoint=Orders.CREATE, data=payload)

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
