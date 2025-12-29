from http import HTTPStatus

from requests import Response

from common_api.base_api import BaseAPI
from database.task_repository import TaskRepository


class LoginPage:

    def __init__(self, base_api: BaseAPI, task_repository: TaskRepository):
        self.base_api = base_api
        self._task_repository = task_repository

    def login(self) -> 'LoginPage':
        params = {"phone": self.base_api.test_context.get_param("identification_value")}
        response = self.base_api.get(path="login", params=params)
        assert response.status_code == HTTPStatus.OK

        # TODO расхаркодить password
        payload = {"password": "222222", "phone": self.base_api.test_context.get_param("identification_value")}
        response = self.base_api.post(path="login", payload=payload)
        assert response.status_code == HTTPStatus.OK
        token = response.json().get("contents", {}).get("token")
        assert token

        self.base_api.session.headers.update({"Authorization": f"Bearer {token}"})

        return self

    def login_self(self) -> 'LoginPage':
        params = {"phone": self.base_api.test_context.get_param("identification_value")}
        response = self.base_api.get(path="login", params=params)
        assert response.status_code == HTTPStatus.OK

        # TODO расхаркодить password
        payload = {"password": "222222", "phone": self.base_api.test_context.get_param("identification_value"),
                   "script": "self"}
        response = self.base_api.post(path="login", payload=payload)
        assert response.status_code == HTTPStatus.OK
        token = response.json().get("contents", {}).get("token")
        assert token

        self.base_api.session.headers.update({"Authorization": f"Bearer {token}"})

        return self

    def find_task(self) -> "LoginPage":
        response = self.base_api.get("task")
        assert response.status_code == HTTPStatus.OK
        task_id_from_token = response.json()["contents"]["tasks"][0]["taskId"]
        assert task_id_from_token == self.base_api.test_context.get_param("task_id")

        payload = {"taskId": task_id_from_token}
        response = self.base_api.post(path="task", payload=payload)
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"

        return self

    def find_task_self(self) -> "LoginPage":
        params = {"script": "self"}
        response = self.base_api.get(path="task", params=params)
        assert response.status_code == HTTPStatus.OK
        task_id_from_token = response.json()["contents"]["tasks"][0]["taskId"]
        assert task_id_from_token == self.base_api.test_context.get_param("task_id")

        payload = {"taskId": task_id_from_token}
        response = self.base_api.post(path="task", payload=payload)
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"

        return self

    def step(self) -> dict:
        return self.base_api.step()
