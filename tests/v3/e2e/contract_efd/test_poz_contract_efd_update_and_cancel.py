import allure
import pytest

import urls
from common_api.base_api import BaseAPI
from models.camunda_activities.efd import EFD
from models.form_enums.efd import EFDForm
from services.process_check_service import ProcessCheckService
from tests.v3.e2e.api.cancel_api import CancelAPI
from tests.v3.e2e.api.update_api import UpdateAPI
from tests.v3.e2e.pom.client_page import ClientPage
from tests.v3.e2e.pom.login_page import LoginPage
from tests.v3.e2e.pom.offer_page import OfferPage
from tests.v3.e2e.pom.register_page import RegisterPage
from tests.v3.e2e.pom.waiting_page import WaitingPage


class TestE2EContractEfdUpdateCancel:
    # source_value = ['CRM_VOLGA_V3', 'CRM_SOUTH_V3', 'CRM_SIBERIA_V3',
    # 'CRM_NORTH_WEST_V3' 'CRM_URAL_V3', 'CRM_FAR_EAST_V3']
    source_value = ['CRM_SOUTH_V3', 'CRM_NORTH_WEST_V3']
    type_task = ['CONTRACT_EFD']

    @pytest.fixture(scope="function")
    def setup(self, session, test_context, task_repository):
        url = urls.BASE_URL_FRONT_DEV_APP
        path = urls.EFD_PATH
        self.base_api = BaseAPI(session, url, path, test_context=test_context)
        self.register_page = RegisterPage(self.base_api)
        self.login_page = LoginPage(self.base_api, task_repository)
        self.offer_page = OfferPage(self.base_api)
        self.client_page = ClientPage(self.base_api)
        self.waiting_page = WaitingPage(self.base_api)
        self.process_checker = ProcessCheckService(test_context, task_repository)
        self.update = UpdateAPI(test_context)
        self.cancel = CancelAPI(test_context)

    @pytest.mark.usefixtures("setup")
    @pytest.mark.parametrize('source_value', source_value)
    @pytest.mark.parametrize('type_task', type_task)
    def test_e2e_contract_efd_update(self, test_context, prepare_test_data_efd):
        with allure.step("Check task status is ACTIVE"):
            self.process_checker.check_status_is_active()

        with allure.step("Login"):
            self.register_page.register()
            self.login_page.login().find_task()
            step_view_response = self.login_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_OFFER.value

        with allure.step("Accept offer"):
            self.offer_page.get_offer().settings().next()
            step_view_response = self.offer_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_CLIENT.value

        with allure.step("Send Update client contact phone"):
            self.update.send()

        with allure.step("Check task state is UPDATED"):
            self.process_checker.check_state_is_updated()

        with allure.step("Accept offer"):
            self.client_page.get_client_fields().next()
            step_view_response = self.client_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_BEGINNING.value

        with allure.step("Cancel task"):
            self.cancel.send()

        with allure.step("Check task status is CANCELED"):
            self.process_checker.check_status_is_canceled()

    @pytest.mark.usefixtures("setup")
    @pytest.mark.parametrize('source_value', source_value)
    @pytest.mark.parametrize('type_task', type_task)
    @pytest.mark.camunda_path(EFD.happy_path_cancel_ids.value)
    def test_e2e_contract_efd_cancel(self, test_context, prepare_test_data_efd):
        with allure.step("Check task status is ACTIVE"):
            self.process_checker.check_status_is_active()

        with allure.step("Login"):
            self.register_page.register()
            self.login_page.login().find_task()
            step_view_response = self.login_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_OFFER.value

        with allure.step("Accept offer"):
            self.offer_page.get_offer().settings().next()
            step_view_response = self.offer_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_CLIENT.value

        with allure.step("Cancel task"):
            self.cancel.send()

        with allure.step("Check task status is CANCELED"):
            self.process_checker.check_status_is_canceled()

        with allure.step("Check Camunda Cancel path"):
            self.process_checker.check_camunda_activities_path()
