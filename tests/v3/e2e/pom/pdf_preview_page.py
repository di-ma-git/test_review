from http import HTTPStatus

from requests import Session, Response
from common_api.base_api import BaseAPI
from context import TestContext


class PdfPreviewPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api
        self.type = None

    def get_files(self) -> 'PdfPreviewPage':
        params = {
            "fields[]": [
                "files"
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

    def next(self) -> 'PdfPreviewPage':
        self.type = self.base_api.test_context.get_param("type")
        if self.type == 'RENEWAL':
            path = f"contract/{self.base_api.path}/renewal-efd/pdf-preview/next"
        else:
            path = f"contract/{self.base_api.path}/pdf-preview/next"

        payload = {"from": self.base_api.test_context.get_param("current_view")}
        response = self.base_api.post(
            path=path,
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"
        return self

    def step(self):
        return self.base_api.step()
