import time
from http import HTTPStatus

from common_api.base_api import BaseAPI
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
        if self.type != 'CONTRACT':
            path = f"contract/{self.base_api.path}/email-confirm"
        else:
            path = f"contract/email-confirm"

        response = self.base_api.post(
            path=path
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents")

        return self

    def next(self) -> 'EmailConfirmPage':
        time.sleep(2)
        if self.type != 'CONTRACT':
            path = f"contract/{self.base_api.path}/email-confirm/next"
        else:
            path = f"contract/email-confirm/next"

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
        assert response.json().get("status") == "success", f"Got {response.status_code} response: {response}"
        return self

    def step(self) -> dict:
        return self.base_api.step()
