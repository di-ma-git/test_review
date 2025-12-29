from http import HTTPStatus

from requests import Session, Response
from common_api.base_api import BaseAPI
from context import TestContext


class AddressPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api
        self.type = None

    def get_addresses(self) -> 'AddressPage':
        params = {
            "fields[]": [
                "installationAddressFlat",
                "installationAddressGlobalId",
                "installationAddressHouse",
                "installationAddressManual",
                "installationAddressRegion",
                "installationAddressStreet",
                "installationAddressSuggestions",
                "installationAddressTown",
                "installationAddressZipCode",
                "nationality",
                "registrationAddressFlat",
                "registrationAddressGlobalId",
                "registrationAddressHouse",
                "registrationAddressManual",
                "registrationAddressRegion",
                "registrationAddressStreet",
                "registrationAddressSuggestions",
                "registrationAddressTown",
                "registrationAddressZipCode"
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

    def next(self) -> 'AddressPage':
        self.type = self.base_api.test_context.get_param("type")
        if self.type == 'RENEWAL':
            path = f"contract/{self.base_api.path}/renewal-efd/address/next"
        else:
            path = f"contract/{self.base_api.path}/address/next"
        contents = self._response.get("contents", {})
        payload = {
            "data": {
                "registrationAddressFlat": contents.get("registrationAddressFlat", {}).get("value"),
                "registrationAddressGlobalId": contents.get("registrationAddressGlobalId", {}).get("value"),
                "registrationAddressHouse": contents.get("registrationAddressHouse", {}).get("value"),
                "registrationAddressManual": contents.get("registrationAddressManual", {}).get("value"),
                "registrationAddressRegion": contents.get("registrationAddressRegion", {}).get("value"),
                "registrationAddressStreet": contents.get("registrationAddressStreet", {}).get("value"),
                "registrationAddressSuggestions": contents.get("registrationAddressSuggestions", {}).get("value"),
                "registrationAddressTown": contents.get("registrationAddressTown", {}).get("value"),
                "registrationAddressZipCode": contents.get("registrationAddressZipCode", {}).get("value")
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

    def step(self):
        return self.base_api.step()
