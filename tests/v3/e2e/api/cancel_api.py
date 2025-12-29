import time
from http import HTTPStatus

from common_api.cancel import Cancel
from context import TestContext


class CancelAPI:

    def __init__(self, test_context: TestContext):
        self._test_context = test_context

    def send(self):
        response = Cancel.cancel(
            self._test_context.get_param("task_id")
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get('success') is True
        time.sleep(2)


