from constants import Ingredients


class IngredientsClient:
    def __init__(self, requester):
        self.requester = requester

    def get_ingredients(self):
        return self.requester.send_request(
            method="GET",
            endpoint=Ingredients.ALL,
        )
