from api.base_request import BASE_URL_PETSTORE, BaseRequest
from api.pet_api import PetApi
from api.store_api import StoreApi


def main():
    client = BaseRequest(BASE_URL_PETSTORE)
    pet_api = PetApi(client)
    store_api = StoreApi(client)

    pet = {
        "id": 471644,
        "name": "Barsik",
        "status": "available",
        "photoUrls": ["https://example.com/cat.jpg"],
    }

    print("POST /pet:", pet_api.create(pet).json())
    print("GET /pet/{id}:", pet_api.get(pet["id"]).json())

    pet["name"] = "Barsik Updated"
    print("PUT /pet:", pet_api.update(pet).json())
    print("DELETE /pet/{id}:", pet_api.delete(pet["id"]).status_code)

    print("GET /store/inventory:", store_api.get_inventory().json())

    order = {
        "id": 7,
        "petId": pet["id"],
        "quantity": 2,
        "shipDate": "2026-12-04T10:00:00.000Z",
        "status": "placed",
        "complete": True,
    }

    print("POST /store/order:", store_api.create_order(order).json())
    print("GET /store/order/{id}:", store_api.get_order(7).json())
    print("DELETE /store/order/{id}:", store_api.delete_order(7).status_code)


if __name__ == "__main__":
    main()
