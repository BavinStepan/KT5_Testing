from pydantic import TypeAdapter

from api.models import Order


class StoreApi:
    inventory_path = "store/inventory"
    order_path = "store/order"

    def __init__(self, base_request):
        self.client = base_request

    def get_inventory(self) -> dict[str, int]:
        response = self.client.get(self.inventory_path)
        return TypeAdapter(dict[str, int]).validate_python(response.json())

    def create_order(self, order: Order) -> Order:
        response = self.client.post(self.order_path, json=order.model_dump(mode="json"))
        return Order.model_validate(response.json())

    def get_order(self, order_id: int) -> Order:
        return Order.model_validate(self.get_order_response(order_id).json())

    def get_order_response(self, order_id: int, expected_status=(200,)):
        return self.client.get(f"{self.order_path}/{order_id}", expected_status=expected_status)

    def delete_order(self, order_id: int, expected_status=(200,)):
        return self.client.delete(f"{self.order_path}/{order_id}", expected_status=expected_status)
