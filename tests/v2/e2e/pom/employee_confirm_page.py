from http import HTTPStatus

from common_api.base_api import BaseAPI


class EmployeeConfirmPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api
        self.type = None

    def get_client_document(self) -> 'EmployeeConfirmPage':
        params = {
            "fields[]": [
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
        assert response.json().get("contents")
        return self

    def employee_confirm(self) -> 'EmployeeConfirmPage':
        self.type = self.base_api.test_context.get_param("type")
        if self.type != 'CONTRACT':
            path = f"contract/{self.base_api.path}/employee-confirm"
        else:
            path = f"contract/employee-confirm"

        response = self.base_api.get(
            path=path
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents")
        return self

    def next(self) -> 'EmployeeConfirmPage':
        if self.type != 'CONTRACT':
            path = f"contract/{self.base_api.path}/employee-confirm/next"
        else:
            path = f"contract/employee-confirm/next"

        payload = {
            "data": {
                "code": self.base_api.test_context.get_param("installer_code")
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

    def step(self) -> dict:
        return self.base_api.step()
