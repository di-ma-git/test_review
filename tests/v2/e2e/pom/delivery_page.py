from http import HTTPStatus

from requests import Session, Response
from common_api.base_api import BaseAPI
from context import TestContext


class DeliveryPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api
        self.type = None

    def get_delivery_methods(self) -> 'DeliveryPage':
        params = {
            "fields[]": [
                "consentToReceiveAdvertising",
                "consentToSmsInform",
                "deliveryMethod",
                "email"
            ]
        }

        response = self.base_api.get(
            "contract",
            params=params
        )
        assert response.status_code == HTTPStatus.OK
        self._response = response.json()
        assert self._response.get("contents")

        return self

    def next(self) -> 'DeliveryPage':
        self.type = self.base_api.test_context.get_param("type")
        if self.type == 'RENEWAL':
            path = f"contract/{self.base_api.path}/renewal_fast/delivery/next"
        else:
            path = f"contract/{self.base_api.path}/delivery/next"
        contents = self._response.get("contents", {})
        payload = {
            "data": {
                "deliveryMethodElk": contents.get("deliveryMethodElk", {}).get("value"),
                "deliveryMethodEmail": contents.get("deliveryMethodEmail", {}).get("value"),
                "deliveryMethodPost": contents.get("deliveryMethodPost", {}).get("value")
            },
            "from": self.base_api.test_context.get_param("current_view")
        }
        response = self.base_api.post(
            path=path,
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"
        return self

    def alternative(self) -> 'DeliveryPage':
        contents = self._response.get("contents", {})
        payload = {
            "data": {
                "consentToReceiveAdvertising": contents.get("consentToReceiveAdvertising", {}).get("value"),
                "consentToSmsInform": contents.get("consentToSmsInform", {}).get("value"),
                "deliveryMethod": contents.get("deliveryMethod", {}).get("value"),
                "email": contents.get("email", {}).get("value")
            },
            "from": self.base_api.test_context.get_param("current_view")
        }

        response = self.base_api.post(
            f"contract/{self.base_api.path}/delivery/alternative",
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"
        return self

    def step(self):
        return self.base_api.step()
