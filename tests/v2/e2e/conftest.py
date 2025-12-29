import json
from http import HTTPStatus

import allure
import pytest
from allure import attachment_type

import helper
from common_api.camunda_api import CamundaAPI
from common_api.create import Create
from context import TestContext
from data import Data
from logger import logger
from models.data_for_create.data_renewal_v2 import data_renewal_v2


@pytest.fixture(scope="function")
def prepare_test_data_fvno(source_value, type_task, provider_value, task_repository, test_context, camunda_path) -> TestContext:
    data = helper.ChangeTestDataHelper.modify_payload_fvno(Data.data_contract_fvno, source_value,
                                                           type_task, provider_value)
    create_response = Create.create_for_e2e_v2(data)
    assert create_response.status_code == HTTPStatus.CREATED

    return _setup_test_context(test_context, data, create_response, camunda_path)


@pytest.fixture(scope="function")
def prepare_test_data_contract(source_value, type_task, task_repository, test_context, camunda_path) -> TestContext:
    data = helper.ChangeTestDataHelper.modify_payload_body(Data.data_contract, source_value,
                                                           type_task)
    create_response = Create.create_for_e2e_v2(data)
    assert create_response.status_code == HTTPStatus.CREATED

    return _setup_test_context(test_context, data, create_response, camunda_path)


@pytest.fixture(scope="function")
def prepare_test_data_renewal(source_value, type_task, task_repository, test_context, camunda_path) -> TestContext:
    data = helper.ChangeTestDataHelper.modify_payload_body(data_renewal_v2, source_value,
                                                           type_task)
    create_response = Create.create_for_e2e_v2(data)
    assert create_response.status_code == HTTPStatus.CREATED

    return _setup_test_context(test_context, data, create_response, camunda_path)


def _setup_test_context(test_context: TestContext, data: dict, create_response, camunda_path) -> TestContext:
    allure.attach(json.dumps(data, indent=4, ensure_ascii=False), name="create", attachment_type=attachment_type.JSON)

    task_id = create_response.json().get("taskId")

    test_context.set_param("task_id", task_id)
    test_context.set_param("type", data['data']['type'])
    test_context.set_param("source_value", data['data']['source'])
    test_context.set_param("branch", data['data']['branch'])
    test_context.set_param("identification_value", data['data']['identificationValue'])
    test_context.set_param("nationality", data['data']['content']['client']['nationality'])

    if 'installerCode' in data['data']['content']['contract']:
        test_context.set_param("installer_code", data['data']['content']['contract']['installerCode'])

    instance_id = CamundaAPI.get_instance_id_by_business_key(task_id)
    test_context.set_param("instance_id", instance_id)
    test_context.set_param("camunda_path", camunda_path)
    logger.info(f"InstanceId: {instance_id}")
    logger.info(f"Task {task_id} created successfully")

    return test_context
