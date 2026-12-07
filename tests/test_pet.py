import allure

from api.models import PetStatus
from tests.base_test import BaseTest


@allure.feature("Питомцы")
class TestPet(BaseTest):
    @allure.story("Создание")
    @allure.title("Питомец создаётся и читается по id")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_pet_and_read_it_back(self):
        pet = self.create_pet(name="Barsik KT5")

        found = self.pet_api.get(pet.id)

        assert found.id == pet.id
        assert found.name == "Barsik KT5"
        assert found.status == PetStatus.available

    @allure.story("Изменение")
    @allure.title("Имя и статус меняются через PUT")
    def test_update_pet_changes_name_and_status(self):
        pet = self.create_pet()
        updated = pet.model_copy(update={"name": "Barsik Updated", "status": PetStatus.sold})

        result = self.pet_api.update(updated)

        assert result.name == "Barsik Updated"
        assert result.status == PetStatus.sold

    @allure.story("Удаление")
    @allure.title("После удаления питомец не находится")
    def test_delete_pet_removes_it(self):
        pet = self.create_pet()

        delete_response = self.pet_api.delete(pet.id)
        get_response = self.pet_api.get_response(pet.id, expected_status=(404,))

        assert delete_response.status_code == 200
        assert get_response.status_code == 404

    @allure.story("Чтение")
    @allure.title("Неизвестный id питомца даёт 404")
    def test_get_unknown_pet_returns_404(self):
        response = self.pet_api.get_response(999_999_999, expected_status=(404,))

        assert response.status_code == 404
