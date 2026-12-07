from api.base_request import BASE_URL_PETSTORE, BaseRequest
from api.models import Category, Order, Pet, PetStatus, Tag
from api.pet_api import PetApi
from api.store_api import StoreApi


def main():
    client = BaseRequest(BASE_URL_PETSTORE)
    pet_api = PetApi(client)
    store_api = StoreApi(client)

    pet = Pet(
        id=471644,
        name="Barsik",
        category=Category(id=1, name="cats"),
        photoUrls=["https://example.com/cat.jpg"],
        tags=[Tag(id=1, name="kt5")],
        status=PetStatus.available,
    )

    created = pet_api.create(pet)
    print("POST /pet:", created.model_dump())

    found = pet_api.get(created.id)
    print("GET /pet/{id}:", found.model_dump())

    updated = pet_api.update(found.model_copy(update={"name": "Barsik Updated"}))
    print("PUT /pet:", updated.model_dump())

    print("DELETE /pet/{id}:", pet_api.delete(updated.id).status_code)

    inventory = store_api.get_inventory()
    print("GET /store/inventory: keys", len(inventory))

    order = Order(
        id=7,
        petId=created.id,
        quantity=2,
        shipDate="2026-12-07T10:00:00.000Z",
        complete=True,
    )

    print("POST /store/order:", store_api.create_order(order).model_dump())
    print("GET /store/order/{id}:", store_api.get_order(7).model_dump())
    print("DELETE /store/order/{id}:", store_api.delete_order(7).status_code)


if __name__ == "__main__":
    main()
