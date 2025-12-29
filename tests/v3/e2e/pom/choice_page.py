from http import HTTPStatus
from requests import Response
from common_api.base_api import BaseAPI


class ChoicePage:

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def choice(self) -> Response:
        response = self.base_api.get(
            path="choice"
        )

        assert response.status_code == HTTPStatus.OK
        assert set(response.json().get("contents", {}).get("scripts")) == {"self", "sim-self", "sim", "mnp"}

        return response
