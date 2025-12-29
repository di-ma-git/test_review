from http import HTTPStatus

from requests import Session, Response
from common_api.base_api import BaseAPI
from context import TestContext
from database.task_repository import TaskRepository


class ClientSignaturePage:
    _response: dict

    def __init__(self, base_api: BaseAPI, task_repository: TaskRepository):
        self.base_api = base_api
        self._task_repository = task_repository
        self.type = None

    def signature(self) -> 'ClientSignaturePage':
        self.type = self.base_api.test_context.get_param("type")
        if self.type == 'RENEWAL':
            path = f"contract/{self.base_api.path}/renewal_fast/signature"
        else:
            path = f"contract/{self.base_api.path}/signature"


        response = self.base_api.post(
            path=path
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents")
        return self

    def next(self) -> 'ClientSignaturePage':
        if self.type == 'RENEWAL':
            path = f"contract/{self.base_api.path}/renewal_fast/signature/next"
        else:
            path = f"contract/{self.base_api.path}/signature/next"

        # TODO для конутра TEST достать код (code) для запроса из базы
        payload = {
            "data": {
                "code": "333333"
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
