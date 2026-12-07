import random
import time

import allure

from api.base_request import BASE_URL_PETSTORE, BaseRequest
from api.models import Category, Order, OrderStatus, Pet, PetStatus, Tag
from api.pet_api import PetApi
from api.store_api import StoreApi


class BaseTest:
    base_url = BASE_URL_PETSTORE

    def setup_method(self):
        self.client = BaseRequest(self.base_url)
        self.pet_api = PetApi(self.client)
        self.store_api = StoreApi(self.client)
        self.created_pets = []
        self.created_orders = []

    def teardown_method(self):
        for pet_id in self.created_pets:
            with allure.step(f"удаление питомца {pet_id}"):
                self.pet_api.delete(pet_id, expected_status=None)

        for order_id in self.created_orders:
            with allure.step(f"удаление заказа {order_id}"):
                self.store_api.delete_order(order_id, expected_status=None)

    @staticmethod
    def unique_pet_id():
        return int(time.time() * 1000) % 1_000_000_000

    @staticmethod
    def unique_order_id():
        return random.randint(1, 10)

    def build_pet(self, pet_id=None, name="Barsik", status=PetStatus.available):
        return Pet(
            id=pet_id or self.unique_pet_id(),
            name=name,
            category=Category(id=1, name="cats"),
            photoUrls=["https://example.com/cat.jpg"],
            tags=[Tag(id=1, name="kt5")],
            status=status,
        )

    def build_order(self, order_id=None, pet_id=None, quantity=2):
        return Order(
            id=order_id or self.unique_order_id(),
            petId=pet_id or self.unique_pet_id(),
            quantity=quantity,
            shipDate="2026-12-07T10:00:00.000Z",
            status=OrderStatus.placed,
            complete=True,
        )

    def create_pet(self, **kwargs):
        pet = self.build_pet(**kwargs)
        with allure.step(f"создание питомца {pet.name}"):
            created = self.pet_api.create(pet)
        self.created_pets.append(created.id)
        return created

    def create_order(self, **kwargs):
        order = self.build_order(**kwargs)
        with allure.step(f"создание заказа {order.id}"):
            created = self.store_api.create_order(order)
        self.created_orders.append(created.id)
        return created
