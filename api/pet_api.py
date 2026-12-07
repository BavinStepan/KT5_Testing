from api.models import Pet


class PetApi:
    path = "pet"

    def __init__(self, base_request):
        self.client = base_request

    def create(self, pet: Pet) -> Pet:
        response = self.client.post(self.path, json=pet.model_dump(mode="json"))
        return Pet.model_validate(response.json())

    def get(self, pet_id: int) -> Pet:
        return Pet.model_validate(self.get_response(pet_id).json())

    def get_response(self, pet_id: int, expected_status=(200,)):
        return self.client.get(f"{self.path}/{pet_id}", expected_status=expected_status)

    def update(self, pet: Pet) -> Pet:
        response = self.client.put(self.path, json=pet.model_dump(mode="json"))
        return Pet.model_validate(response.json())

    def delete(self, pet_id: int, expected_status=(200,)):
        return self.client.delete(f"{self.path}/{pet_id}", expected_status=expected_status)
