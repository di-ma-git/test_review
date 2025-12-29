import time
from http import HTTPStatus

from common_api.base_api import BaseAPI
from requests import Response, Session

from common_api.camunda_api import CamundaAPI
from context import TestContext
from database.task_repository import TaskRepository


class EmailConfirmPage:
    _response: dict

    def __init__(self, base_api: BaseAPI, task_repository: TaskRepository):
        self.base_api = base_api
        self._task_repository = task_repository
        self.type = None

    def get_email(self) -> 'EmailConfirmPage':
        response = self.base_api.get(
            "contract",
            {"fields[]": ["email"]}
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents")
        self._response = response.json()
        return self

    def confirm_email(self) -> 'EmailConfirmPage':
        self.type = self.base_api.test_context.get_param("type")
        if self.type == 'RENEWAL':
            path = f"contract/{self.base_api.path}/renewal-efd/email-confirm"
        else:
            path = f"contract/{self.base_api.path}/email-confirm"
        response = self.base_api.post(
            path=path
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents")

        return self

    def next(self) -> 'EmailConfirmPage':
        if self.type == 'RENEWAL':
            path = f"contract/{self.base_api.path}/renewal-efd/email-confirm/next"
        else:
            path = f"contract/{self.base_api.path}/email-confirm/next"
        time.sleep(2)
        code = self._task_repository.get_confirm_email_code_by_task_id(self.base_api.test_context.get_param("task_id"))

        contents = self._response.get("contents", {})
        payload = {
            "data": {
                "code": code,
                "email": contents.get("email", {}).get("value")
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
