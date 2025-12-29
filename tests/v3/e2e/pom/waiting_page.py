import time

from logger import logger
from common_api.base_api import BaseAPI


class WaitingPage:
    _response: dict

    def __init__(self, base_api: BaseAPI = None):
        self.base_api = base_api

    def wait(self, delay: int):
        time.sleep(delay)

    def wait_get_step(self, delay: int) -> dict:
        attempts = 20
        last_response = None
        for attempt in range(attempts):
            step_response = self.step()
            last_response = step_response
            logger.debug(f"Try to get new view attempt: {attempt + 1}")
            current_view = last_response.get("view")
            target_view = self.base_api.test_context.get_param("current_view")
            if current_view != target_view:
                return step_response

            if attempt < attempts:
                time.sleep(delay)
            else:
                logger.debug(f"Max attempts ({20}) reached, but view still: {current_view}")
        return last_response
    def step(self) -> dict:
        return self.base_api.step()
