from http import HTTPStatus

from common_api.base_api import BaseAPI


class EquipmentPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def get_equipment(self) -> 'EquipmentPage':
        response = self.base_api.get(
            f"contract/{self.base_api.path}/equipment"
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents")
        return self

    def alternative(self) -> 'EquipmentPage':
        payload = {"from": self.base_api.test_context.get_param("current_view")}
        response = self.base_api.post(
            f"contract/{self.base_api.path}/equipment/alternative",
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"
        return self

    def step(self) -> dict:
        return self.base_api.step()
