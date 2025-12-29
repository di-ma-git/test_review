from http import HTTPStatus
from common_api.base_api import BaseAPI
from requests import Session, Response
from common_api.camunda_api import CamundaAPI
from context import TestContext


class RegisterPage:

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def register(self) -> Response:
        payload = {"phone": self.base_api.test_context.get_param("identification_value")}
        response = self.base_api.post("register", payload)
        assert response.status_code == HTTPStatus.OK

        return response
