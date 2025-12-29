from http import HTTPStatus

from requests import Session, Response
from common_api.base_api import BaseAPI
from context import TestContext


class DocumentPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def get_document(self) -> 'DocumentPage':
        response = self.base_api.get(
            path=f"contract/{self.base_api.path}/document"
        )
        assert response.status_code == HTTPStatus.OK
        self._response = response.json()
        assert self._response.get("contents", {}).get("document")

        return self

    def next(self) -> 'DocumentPage':
        payload = {
            "from": self.base_api.test_context.get_param("current_view")
        }

        response = self.base_api.post(
            path=f"contract/{self.base_api.path}/document/next",
            payload=payload

        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"
        return self

    def step(self):
        return self.base_api.step()
