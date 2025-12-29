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
from models.data_for_create.convergent_crm import data_convergent_crm, data_convergent_crm_contract_documents
from models.data_for_create.poc import poc

pytest_plugins = [
    "tests.v3.e2e.fixtures_edplugs.bis",
    "tests.v3.e2e.fixtures_edplugs.mpz_settings",
    "tests.v3.e2e.fixtures_edplugs.esia_settings"
]


@pytest.fixture(scope="function")
def test_params(request):
    params = {
        "use_black_list": False,
        "camunda_path": None,
        "use_poc": False,
        "clean_email": False,
        "sim_self": None
    }

    # Отладка
    test_name = request.node.name
    all_markers = list(request.node.iter_markers())
    own_markers = list(request.node.own_markers)

    logger.debug(f"\n=== DEBUG test_params for {test_name} ===")
    logger.debug(f"All markers: {[m.name for m in all_markers]}")
    logger.debug(f"Own markers: {[m.name for m in own_markers]}")

    for marker in all_markers:
        if marker.name == "black_list_client":
            params['use_black_list'] = True
            logger.debug(f"Found black_list_client marker")
        elif marker.name == 'camunda_path':
            params['camunda_path'] = marker.args[0] if marker.args else None
            logger.debug(f"Found camunda_path marker: {params['camunda_path']}")
        elif marker.name == 'poc':
            params['use_poc'] = True
            logger.debug(f"Found poc marker")
        elif marker.name == 'no_email':
            params['clean_email'] = True
            logger.debug(f"Found no_email marker")
        elif marker.name == 'sim_self':
            params['sim_self'] = marker.args[0] if marker.args else None
            logger.debug(f"Found sim_self marker with {params['sim_self']} tasks")

    logger.debug(f"Final params: {params}")
    logger.debug("=" * 50)

    return params


@pytest.fixture(scope="function")
def prepare_test_data_efd(source_value, type_task, task_repository, test_context, test_params) -> TestContext:
    data = helper.ChangeTestDataHelper.modify_payload_body(Data.data_contract_efd_v3,
                                                           source_value,
                                                           type_task,
                                                           **test_params)
    if test_params['use_poc']:
        create_response = Create.create_for_e2e(data, poc)
    else:
        create_response = Create.create_for_e2e(data)

    assert create_response.status_code == HTTPStatus.CREATED

    return _setup_test_context(test_context, data, create_response, test_params['camunda_path'])


@pytest.fixture(scope="function")
def prepare_test_data_convergent_crm(source_value, type_task, task_repository, test_context,
                                     test_params) -> TestContext:
    data = helper.ChangeTestDataHelper.modify_payload_body(data_convergent_crm,
                                                           source_value,
                                                           type_task,
                                                           **test_params)
    if test_params['use_poc']:
        create_response = Create.create_for_e2e(data, poc)
    else:
        create_response = Create.create_for_e2e(data)

    assert create_response.status_code == HTTPStatus.CREATED

    return _setup_test_context(test_context, data, create_response, test_params['camunda_path'])


@pytest.fixture(scope="function")
def prepare_test_data_convergent_self(source_branch_value, type_task, task_repository, test_context,
                                      test_params) -> TestContext:
    data_gls = helper.ChangeTestDataHelper.modify_payload_body_convergent(Data.data_convergent_self_v3,
                                                                          source_branch_value,
                                                                          type_task,
                                                                          **test_params)
    if test_params['sim_self']:
        create_gls_response = Create.create_for_e2e(data_gls)
        assert create_gls_response.status_code == HTTPStatus.CREATED
        test_params['main_task_id'] = create_gls_response.json().get("taskId")
        data_dls = helper.ChangeTestDataHelper.modify_payload_body_convergent(Data.data_convergent_self_v3,
                                                                              source_branch_value,
                                                                              "CONTRACT_SIM_SELF",
                                                                              **test_params)
        create_dls_tasks(test_params['sim_self'], data_dls, test_context, task_repository)
    else:
        create_gls_response = Create.create_for_e2e(data_gls)
        assert create_gls_response.status_code == HTTPStatus.CREATED

    return _setup_test_context(test_context, data_gls, create_gls_response, test_params['camunda_path'])


def create_dls_tasks(number_of_tasks: int, data, test_context, repository):
    for task in range(number_of_tasks):
        helper.ChangeTestDataHelper.modify_payload_body_sim_self(data)
        create_dls_response = Create.create_for_e2e(data)
        assert create_dls_response.status_code == HTTPStatus.CREATED
        dls_task_id = create_dls_response.json().get('taskId')
        test_context.append_param("dls_task_ids", dls_task_id)
        test_context.set_param(dls_task_id, repository.get_task_by_task_id(dls_task_id))
    return test_context


@pytest.fixture(scope="function")
def prepare_test_data_renewal_v3(type_task, source_value, test_context, task_repository, test_params):
    data = helper.ChangeTestDataHelper.modify_payload_body(Data.data_renewal_v3,
                                                           source_value, type_task, **test_params)
    if test_params['use_poc']:
        create_response = Create.create_for_e2e(data, poc)
    else:
        create_response = Create.create_for_e2e(data)
    assert create_response.status_code == HTTPStatus.CREATED

    return _setup_test_context(test_context, data, create_response, test_params['camunda_path'])


@pytest.fixture(scope="function")
def prepare_test_data_sign_doc_wrapper(type_task, source_value, test_context, task_repository, test_params, file_type):
    data = helper.ChangeTestDataHelper.modify_payload_body_wrapper_v2(Data.data_wrapper,
                                                                      source_value, type_task)
    file_info = helper.ChangeTestDataHelper.modify_payload_body_file_info(Data.file_info_wrapper, file_type)

    create_response = Create.create_and_cancel_for_wrapper_v2(data, file_info)
    assert create_response.status_code == HTTPStatus.CREATED

    return _setup_test_context(test_context, data, create_response, test_params['camunda_path'])


@pytest.fixture(scope="function")
def prepare_test_data_contract_sim_v2(test_context) -> TestContext:
    return test_context


def _setup_test_context(test_context: TestContext, data: dict, create_response, camunda_path=None) -> TestContext:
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
