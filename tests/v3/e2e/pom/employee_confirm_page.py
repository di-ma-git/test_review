from http import HTTPStatus

from requests import Session, Response
from common_api.base_api import BaseAPI
from context import TestContext


class EmployeeConfirmPage:
    _response1: dict
    _response2: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def get_client_document(self) -> 'EmployeeConfirmPage':
        params = {
            "fields[]": [
                "attorney",
                "attorneyDocument",
                "documentPrimary",
                "documentSecondary",
                "middleName",
                "name",
                "surname"
            ]
        }

        response = self.base_api.get(
            "contract",
            params=params
        )
        assert response.status_code == HTTPStatus.OK
        self._response1 = response.json()
        assert self._response1.get("contents")

        return self

    def employee_confirm(self) -> 'EmployeeConfirmPage':
        response = self.base_api.get(
            "contract/uniform/employee-confirm"
        )
        assert response.status_code == HTTPStatus.OK
        self._response2 = response.json()
        assert self._response2.get("contents")

        return self

    def next(self) -> 'EmployeeConfirmPage':
        payload = {
            "data": {
                "code": self.base_api.test_context.get_param("installer_code")
            },
            "from": self.base_api.test_context.get_param("current_view")
        }
        response = self.base_api.post(
            "contract/uniform/employee-confirm/next",
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"

        return self

    def step(self):
        return self.base_api.step()
