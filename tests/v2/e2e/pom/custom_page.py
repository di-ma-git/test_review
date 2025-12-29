from http import HTTPStatus

from common_api.base_api import BaseAPI


class CustomPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def get_custom(self) -> 'CustomPage':
        params = {
            "fields[]": [
                "custom"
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

    def next(self) -> 'CustomPage':
        contents = self._response.get("contents", {})
        payload = {
            "data": {},
            "from": self.base_api.test_context.get_param("current_view")
        }
        response = self.base_api.post(
            f"contract/{self.base_api.path}/custom/next",
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"
        return self

    def step(self):
        return self.base_api.step()
