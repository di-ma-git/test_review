from http import HTTPStatus
import json
from common_api.base_api import BaseAPI
from requests import Response, Session
from context import TestContext

class ClientPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api
        self.type = None

    def get_client_fields(self) -> 'ClientPage':
        params = {
            "fields[]": [
                "beneficiary",
                "codeWord",
                "consentToDebtCollection",
                "consentToReceiveAdvertising",
                "consentToSmsInform",
                "consentToThirdParty",
                "consentToUseSubscriberData",
                "email",
                "inn",
                "middleName",
                "name",
                "nationality",
                "phone",
                "publicOfficial",
                "sex",
                "surname"
            ]
        }

        response = self.base_api.get(
            path="contract",
            params=params
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents")
        self._response = response.json()

        return self

    def next(self) -> 'ClientPage':
        self.type = self.base_api.test_context.get_param("type")
        if self.type == 'RENEWAL':
            path = f"contract/{self.base_api.path}/renewal-efd/client/next"
        else:
            path = f"contract/{self.base_api.path}/client/next"

        contents = self._response.get("contents")

        payload = {
            "data": {
                "beneficiary": contents.get("beneficiary", {}).get("value"),
                "codeWord": contents.get("codeWord", {}).get("value"),
                "consentToDebtCollection": contents.get("consentToDebtCollection", {}).get("value"),
                "consentToReceiveAdvertising": contents.get("consentToReceiveAdvertising", {}).get("value"),
                "consentToSmsInform": contents.get("consentToSmsInform", {}).get("value"),
                "consentToThirdParty": contents.get("consentToThirdParty", {}).get("value"),
                "consentToUseSubscriberData": contents.get("consentToUseSubscriberData", {}).get("value"),
                "email": contents.get("email", {}).get("value"),
                "inn": contents.get("inn", {}).get("value"),
                "middleName": contents.get("middleName", {}).get("value"),
                "name": contents.get("name", {}).get("value"),
                "nationality": contents.get("nationality", {}).get("value"),
                "phone": contents.get("phone", {}).get("value"),
                "publicOfficial": contents.get("publicOfficial", {}).get("value"),
                "sex": contents.get("sex", {}).get("value"),
                "surname": contents.get("surname", {}).get("value")

            },
            "from": self.base_api.test_context.get_param("current_view")
        }
        payload_str = json.dumps(payload, ensure_ascii=False)
        response = self.base_api.post(
            path=path,
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"

        return self

    def step(self):
        return self.base_api.step()

