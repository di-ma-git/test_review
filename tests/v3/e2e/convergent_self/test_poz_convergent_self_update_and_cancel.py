import allure
import pytest

import urls
from common_api.base_api import BaseAPI
from models.camunda_activities.convergent_self import ConvergentSelfV2
from models.camunda_activities.convergent_self import ConvergentSelfV3
from models.form_enums.convergent_self import ConvergentSelfForm
from services.camunda_checker_service import CamundaChecker
from services.process_check_service import ProcessCheckService
from tests.v3.e2e.api.cancel_api import CancelAPI
from tests.v3.e2e.api.update_api import UpdateAPI
from tests.v3.e2e.pom.address_page import AddressPage
from tests.v3.e2e.pom.choice_page import ChoicePage
from tests.v3.e2e.pom.client_page import ClientPage
from tests.v3.e2e.pom.document_page import DocumentPage
from tests.v3.e2e.pom.gu_authorization import GUAuthorization
from tests.v3.e2e.pom.login_page import LoginPage
from tests.v3.e2e.pom.register_page import RegisterPage
from tests.v3.e2e.pom.waiting_page import WaitingPage


class TestE2EConvergentSelfUpdateCancel:
    # source_value = ['CRM_VOLGA_V3', 'CRM_SOUTH_V3', 'CRM_SIBERIA_V3',
    # 'CRM_NORTH_WEST_V3', 'CRM_URAL_V3', 'CRM_FAR_EAST_V3']
    # source_value = ['CRM_SOUTH_V3', 'CRM_NORTH_WEST_V3', 'CRM_URAL_V3']
    source_branch_value = [('CRM_SOUTH_V3', "10"), ('CRM_NORTH_WEST_V3', "56"), ('CRM_URAL_V3', "38")]
    type_task = ['CONVERGENT_SELF']

    @pytest.fixture(scope="function")
    def setup(self, session, test_context, task_repository):
        url = urls.BASE_URL_FRONT_DEV_SIM
        path = urls.CONVERGENT_PATH
        self.base_api = BaseAPI(session, url, path, test_context=test_context)
        self.choice_page = ChoicePage(self.base_api)
        self.register_page = RegisterPage(self.base_api)
        self.login_page = LoginPage(self.base_api, task_repository)
        self.gu_authorization = GUAuthorization(self.base_api, task_repository)
        self.waiting_page = WaitingPage(self.base_api)
        self.client_page = ClientPage(self.base_api)
        self.document_page = DocumentPage(self.base_api)
        self.address_page = AddressPage(self.base_api)
        self.camunda_checker = CamundaChecker(test_context)
        self.process_checker = ProcessCheckService(test_context, task_repository)
        self.update = UpdateAPI(test_context)
        self.cancel = CancelAPI(test_context)

    @pytest.mark.usefixtures("setup")
    @pytest.mark.parametrize('source_branch_value', source_branch_value, ids=lambda params: f"{params}")
    @pytest.mark.parametrize('type_task', type_task)
    @pytest.mark.camunda_path(ConvergentSelfV3.happy_path_cancel_ids.value)
    def test_e2e_convergent_self_v3_update_and_cancel(self, test_context, document_service,
                                                      prepare_test_data_convergent_self):
        with allure.step("Check task status is ACTIVE"):
            self.process_checker.check_status_is_active()

        with allure.step("Choice"):
            self.choice_page.choice()

        with allure.step("Login"):
            self.register_page.register_self()
            self.login_page.login_self().find_task_self()
            step_view_response = self.login_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_GOSUSLUGI.value

        with allure.step("GosUslugi authorization"):
            self.gu_authorization.esia_code_check().move()
            step_view_response = self.gu_authorization.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_CHECK_CLIENT_DATA.value

        with allure.step("Waiting check client data"):
            step_view_response = self.waiting_page.wait_get_step(5)
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_CLIENT.value

        with allure.step("Send Update client contact phone"):
            self.update.send()

        with allure.step("Check task state is UPDATED"):
            self.process_checker.check_state_is_updated()

        with allure.step("The client checks client data"):
            self.client_page.get_client_fields().next()
            step_view_response = self.client_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_BEGINNING.value

        with allure.step("Cancel task"):
            self.cancel.send()

        with allure.step("Check task status is CANCELED"):
            self.process_checker.check_status_is_canceled()

        with allure.step("Check Camunda Cancel path"):
            self.process_checker.check_camunda_activities_path()

    # source_branch_value = [('CRM_SOUTH_V3', "10"), ('CRM_NORTH_WEST_V3', "59"), ('CRM_URAL_V3', "38")]
    # source_branch_value = [('CRM_SOUTH_V3', "10")]
    source_branch_value = [('CRM_URAL_V2', "38")]
    type_task = ['CONVERGENT_SELF']

    @pytest.mark.usefixtures("setup")
    @pytest.mark.usefixtures("get_ref_mvno")
    @pytest.mark.parametrize('source_branch_value', source_branch_value, ids=lambda params: f"{params}")
    @pytest.mark.parametrize('type_task', type_task)
    @pytest.mark.camunda_path(ConvergentSelfV2.happy_path_cancel_ids.value)
    def test_e2e_convergent_self_v2_update_and_cancel(self, test_context, document_service,
                                                      prepare_test_data_convergent_self):
        with allure.step("Check task status is ACTIVE"):
            self.process_checker.check_status_is_active()

        with allure.step("Choice"):
            self.choice_page.choice()

        with allure.step("Login"):
            self.register_page.register_self()
            self.login_page.login_self().find_task_self()
            step_view_response = self.login_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_GOSUSLUGI.value

        with allure.step("GosUslugi authorization"):
            self.gu_authorization.esia_code_check().move()
            step_view_response = self.gu_authorization.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_CHECK_CLIENT_DATA.value

        with allure.step("Waiting check client data"):
            step_view_response = self.waiting_page.wait_get_step(5)
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_CLIENT.value

        with allure.step("Send Update client contact phone"):
            self.update.send()

        with allure.step("Check task state is UPDATED"):
            self.process_checker.check_state_is_updated()

        with allure.step("The client checks client data"):
            self.client_page.get_client_fields().next()
            step_view_response = self.client_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_BEGINNING.value

        with allure.step("Cancel task"):
            self.cancel.send()

        with allure.step("Check task status is CANCELED"):
            self.process_checker.check_status_is_canceled()

        with allure.step("Check Camunda Cancel path"):
            self.process_checker.check_camunda_activities_path()
