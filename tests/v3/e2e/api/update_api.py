import time
from http import HTTPStatus

from common_api.update import Update
from models.update import update_client_contact_phone
from context import TestContext


class UpdateAPI:

    def __init__(self, test_context: TestContext):
        self._test_context = test_context

    def send(self):
        response = Update.update(
            self._test_context.get_param("task_id"),
            update_client_contact_phone
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get('success') is True


