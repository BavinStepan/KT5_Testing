import allure

from tests.base_test import BaseTest


@allure.feature("Магазин")
class TestStore(BaseTest):
    @allure.story("Склад")
    @allure.title("Склад возвращает остатки по статусам")
    def test_inventory_returns_statuses(self):
        inventory = self.store_api.get_inventory()

        assert isinstance(inventory, dict)
        assert inventory

    @allure.story("Заказы")
    @allure.title("Заказ создаётся и читается по id")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_and_read_it_back(self):
        order = self.create_order(quantity=3)

        found = self.store_api.get_order(order.id)

        assert found.id == order.id
        assert found.quantity == 3
        assert found.status == order.status

    @allure.story("Заказы")
    @allure.title("Удалённый заказ больше не читается")
    def test_delete_order(self):
        order = self.create_order()

        delete_response = self.store_api.delete_order(order.id)
        get_response = self.store_api.get_order_response(order.id, expected_status=(400, 404))

        assert delete_response.status_code == 200
        assert get_response.status_code in (400, 404)

    @allure.story("Заказы")
    @allure.title("Несуществующий заказ даёт ошибку")
    def test_get_unknown_order_returns_error(self):
        response = self.store_api.get_order_response(999_999, expected_status=(400, 404))

        assert response.status_code in (400, 404)
