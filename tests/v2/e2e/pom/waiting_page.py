import time

from common_api.base_api import BaseAPI


class WaitingPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def wait(self, t: int):
        time.sleep(t)

    def wait_get_step(self, t: int) -> dict:
        while True:
            step_response = self.step()

            current_view = step_response.get("view")
            target_view = self.base_api.test_context.get_param("current_view")
            if current_view != target_view:
                return step_response

            time.sleep(t)

    def step(self) -> dict:
        return self.base_api.step()
