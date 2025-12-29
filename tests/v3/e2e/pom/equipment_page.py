from http import HTTPStatus

from requests import Session, Response
from common_api.base_api import BaseAPI
from context import TestContext


class EquipmentPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def get_equipment(self) -> 'EquipmentPage':
        response = self.base_api.get(
            "contract/uniform/equipment"
        )
        assert response.status_code == HTTPStatus.OK
        self._response = response.json()
        assert self._response.get("contents")

        return self

    def next(self):
        payload = {"from": self.base_api.test_context.get_param("current_view")}
        response = self.base_api.post(
            "contract/uniform/equipment/next",
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"
        return self

    def alternative(self) -> 'EquipmentPage':
        payload = {"from": self.base_api.test_context.get_param("current_view")}
        response = self.base_api.post(
            "contract/uniform/equipment/alternative",
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"
        return self

    def step(self):
        return self.base_api.step()
