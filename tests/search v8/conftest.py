from http import HTTPStatus

import pytest

import helper
from common_api.cancel import Cancel
from common_api.create import Create
from common_api.search import SearchV8Client, SearchParams
from data import Data
from services.process_check_service import ProcessCheckService


@pytest.fixture(scope='session')
def search_v8_client():
    return SearchV8Client()


@pytest.fixture(scope='function', autouse=True)
def cancel_task(test_context):
    yield
    tasks = test_context.get_list("tasks_to_cancel")
    # Пытаемся отменить задачи, созданные в рамках теста
    for task in tasks:
        result = Cancel.cancel(task)
        print(f"Cancel result: {result.text}")
        continue



@pytest.fixture
def default_search_params() -> SearchParams:
    return SearchParams(
        identification_value='9999999999',
        out=['']
    )

@pytest.fixture
def process_checker(test_context, task_repository) -> ProcessCheckService:
    return ProcessCheckService(test_context, task_repository)

@pytest.fixture(scope='function')
def create_task(test_context, task_type_source, task_repository):
    data = {}
    task_id = ''
    if task_type_source.type == 'CONTRACT':
        data = helper.ChangeTestDataHelper.modify_payload_body(Data.data_contract,
                                                               task_type_source.source,
                                                               task_type_source.type)
        create_response = Create.create_for_e2e_v2(data)
        assert create_response.status_code == HTTPStatus.CREATED
        task_id = create_response.json().get("taskId")

    elif task_type_source.type == 'CONTRACT_EFD':
        data = helper.ChangeTestDataHelper.modify_payload_body(Data.data_contract_efd_v3,
                                                           task_type_source.source,
                                                           task_type_source.type, bl=False)
        create_response = Create.create_for_e2e(data)
        assert create_response.status_code == HTTPStatus.CREATED
        task_id = create_response.json().get("taskId")

    task_type = data.get('data', {}).get('type')
    if task_type:
        domain = task_repository.get_domain_by_type(task_type)
        test_context.set_param("domain", domain)

    test_context.set_param("data", data)
    test_context.set_param("task_id", task_id)
    test_context.append_param("tasks_to_cancel", task_id)

    return test_context
