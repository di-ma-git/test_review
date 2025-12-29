import json

import allure
from allure import attachment_type
from common_api.camunda_api import CamundaAPI
from context import TestContext
from database.task_repository import TaskRepository


class TestContextSimV2Util:

    def __init__(self, context: TestContext, repository: TaskRepository):
        self.context = context
        self.repository = repository

    def filling_test_context(self):
        data = self.repository.get_task_by_task_id(self.context.get_param("task_id"))
        instance_id = CamundaAPI.get_instance_id_by_business_key(self.context.get_param("task_id"))

        self.context.set_param("source_value", data.get('source'))
        self.context.set_param("identification_value", data.get('identificationValue'))
        self.context.set_param("branch", data.get('branch'))
        self.context.set_param("instance_id", instance_id)

    def update_branch(self):
        data = self.repository.get_task_by_task_id(self.context.get_param("task_id"))
        allure.attach(json.dumps(data, indent=4, ensure_ascii=False), name="create", attachment_type=attachment_type.JSON)
        self.context.set_param("branch", data.get('branch'))

