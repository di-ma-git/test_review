from http import HTTPStatus
from requests import Response
from common_api.base_api import BaseAPI


class RegisterPage:

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def register(self) -> Response:
        payload = {"phone": self.base_api.test_context.get_param("identification_value")}
        response = self.base_api.post(path="register", payload=payload)
        assert response.status_code == HTTPStatus.OK

        return response

    def register_self(self) -> Response:
        payload = {"phone": self.base_api.test_context.get_param("identification_value"),
                   "script": "self"}
        response = self.base_api.post(path="register", payload=payload)
        assert response.status_code == HTTPStatus.OK

        return response