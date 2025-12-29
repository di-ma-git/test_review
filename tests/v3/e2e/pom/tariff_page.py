from http import HTTPStatus
import json
from common_api.base_api import BaseAPI
from requests import Response, Session
from context import TestContext

class TariffPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def get_tariff(self) -> 'TariffPage':

        response = self.base_api.get(
            path=f"contract/{self.base_api.path}/tariff"
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents")
        self._response = response.json()
        assert self._response.get("contents", {}).get("sim", {}).get("msisdn") == f"7{self.base_api.test_context.get_param("msisdn")}"

        return self

    def next(self) -> 'TariffPage':

        payload = {
            "from": self.base_api.test_context.get_param("current_view")
        }
        payload_str = json.dumps(payload, ensure_ascii=False)
        response = self.base_api.post(
            f"contract/{self.base_api.path}/tariff/next",
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"

        return self

    def step(self):
        return self.base_api.step()

