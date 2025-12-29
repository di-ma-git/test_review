from http import HTTPStatus

from requests import Session, Response
from common_api.base_api import BaseAPI
from context import TestContext


class OfferPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api
        self._response = {}
        self.type = None

    def get_offer(self) -> 'OfferPage':
        params = {"fields[]": ["consentToDigitalContract"]}
        response = self.base_api.get(path="contract", params=params)
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents", {}).get("consentToDigitalContract", {})

        return self

    def settings(self) -> 'OfferPage':
        response = self.base_api.get("contract/settings")
        assert response.status_code == HTTPStatus.OK
        self._response = response.json()
        assert self._response.get("contents", {}).get("success") is True

        return self

    def next(self):
        self.type = self.base_api.test_context.get_param("type")
        if self.type == 'RENEWAL':
            path = f"contract/{self.base_api.path}/renewal-efd/offer/next"
        else:
            path = f"contract/{self.base_api.path}/offer/next"

        payload = {
            "data": {
                "consentToDigitalContract": True
            },
            "from": f"{self.base_api.test_context.get_param("current_view")}"
        }
        response = self.base_api.post(
            path=path,
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"

        return self

    def step(self) -> dict:
        return self.base_api.step()
