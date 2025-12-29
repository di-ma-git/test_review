import allure
import pytest

import urls
from common_api.base_api import BaseAPI
from tests.v3.e2e.api.provide_api import ProvideAPI
from models.camunda_activities.convergent_self import ConvergentSelfV2
from models.camunda_activities.convergent_self import ConvergentSelfV3
from models.form_enums.convergent_self import ConvergentSelfForm
from services.camunda_checker_service import CamundaChecker
from services.process_check_service import ProcessCheckService
from tests.v3.e2e.pom.address_page import AddressPage
from tests.v3.e2e.pom.choice_page import ChoicePage
from tests.v3.e2e.pom.client_page import ClientPage
from tests.v3.e2e.pom.delivery_page import DeliveryPage
from tests.v3.e2e.pom.document_page import DocumentPage
from tests.v3.e2e.pom.email_confirm_page import EmailConfirmPage
from tests.v3.e2e.pom.gu_authorization import GUAuthorization
from tests.v3.e2e.pom.login_page import LoginPage
from tests.v3.e2e.pom.mvno_page import MvnoPage
from tests.v3.e2e.pom.register_page import RegisterPage
from tests.v3.e2e.pom.waiting_page import WaitingPage


class TestE2EConvergentSelf:
    # source_value = ['CRM_VOLGA_V3', 'CRM_SOUTH_V3', 'CRM_SIBERIA_V3',
    # 'CRM_NORTH_WEST_V3', 'CRM_URAL_V3', 'CRM_FAR_EAST_V3']
    # source_value = ['CRM_SOUTH_V3', 'CRM_NORTH_WEST_V3', 'CRM_URAL_V3']
    source_branch_value = [('CRM_SOUTH_V3', '10'), ('CRM_NORTH_WEST_V3', '56'), ('CRM_URAL_V3', '38')]
    type_task = ['CONVERGENT_SELF']

    @pytest.fixture(scope="function")
    def setup(self, session, test_context, task_repository):
        url = urls.BASE_URL_FRONT_DEV_SIM
        path = urls.CONVERGENT_PATH
        self.base_api = BaseAPI(session, url, path, test_context=test_context)
        self.provide = ProvideAPI(test_context)
        self.choice_page = ChoicePage(self.base_api)
        self.register_page = RegisterPage(self.base_api)
        self.login_page = LoginPage(self.base_api, task_repository)
        self.gu_authorization = GUAuthorization(self.base_api, task_repository)
        self.waiting_page = WaitingPage(self.base_api)
        self.client_page = ClientPage(self.base_api)
        self.document_page = DocumentPage(self.base_api)
        self.address_page = AddressPage(self.base_api)
        self.mvno_page = MvnoPage(self.base_api)
        self.delivery_page = DeliveryPage(self.base_api)
        self.email_confirm_page = EmailConfirmPage(self.base_api, task_repository)
        self.waiting_page = WaitingPage(self.base_api)
        self.camunda_checker = CamundaChecker(test_context)
        self.process_checker = ProcessCheckService(test_context, task_repository)

    @pytest.mark.usefixtures("setup")
    @pytest.mark.usefixtures("get_ref_mvno")
    @pytest.mark.parametrize('source_branch_value', source_branch_value, ids=lambda params: f"{params}")
    @pytest.mark.parametrize('type_task', type_task)
    @pytest.mark.camunda_path(ConvergentSelfV3.happy_path_activities_ids.value)
    # @pytest.mark.sim_self(5)
    def test_e2e_convergent_self_v3(self, test_context, document_service, prepare_test_data_convergent_self):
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

        with allure.step("The client checks client data"):
            self.client_page.get_client_fields().next()
            step_view_response = self.client_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_DOCUMENT.value

        with allure.step("The client checks the passport data"):
            self.document_page.get_document().next()
            step_view_response = self.document_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_ADDRESS.value

        with allure.step("The client checks addresses"):
            self.address_page.get_addresses().next()
            step_view_response = self.address_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_MSISDN_ICCID.value

        with allure.step("The client enters msisdn and sim iccid"):
            self.mvno_page.get_msisdn_iccid().next()
            step_view_response = self.address_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_DELIVERY.value

        with allure.step("The client chooses the delivery method"):
            self.delivery_page.get_delivery_methods().next()
            step_view_response = self.delivery_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_EMAIL_CONFIRM.value

        with allure.step("Confirm email"):
            self.email_confirm_page.get_email().confirm_email().next()
            step_view_response = self.email_confirm_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_WAITING_SIGNATURE.value

        with allure.step("Send Provide for URAL"):
            self.provide.send()

        with allure.step("Waiting page (for complete page)"):
            step_view_response = self.waiting_page.wait_get_step(5)
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_COMPLETE.value

        with allure.step("Wait finishing business process"):
            self.waiting_page.wait(10)

        with allure.step("Check task status is COMPLETED and clean personal data"):
            self.process_checker.check_status_is_completed()

        with allure.step("Check clear personal data"):
            self.process_checker.check_clear_personal_data()

        with allure.step("Check Camunda activities path"):
            self.process_checker.check_camunda_activities_path()

        with allure.step("Attach document to report"):
            document_service.download_and_attach_documents()



    # source_branch_value = [('CRM_SOUTH_V3', "10"), ('CRM_NORTH_WEST_V3', "59"), ('CRM_URAL_V3', "38")]
    # source_branch_value = [('CRM_SOUTH_V3', "10")]
    source_branch_value = [('CRM_URAL_V2', "38")]
    type_task = ['CONVERGENT_SELF']

    @pytest.mark.usefixtures("setup")
    @pytest.mark.usefixtures("get_ref_mvno")
    @pytest.mark.parametrize('source_branch_value', source_branch_value, ids=lambda params: f"{params}")
    @pytest.mark.parametrize('type_task', type_task)
    @pytest.mark.camunda_path(ConvergentSelfV2.happy_path_activities_ids.value)
    # @pytest.mark.sim_self(1)
    def test_e2e_convergent_self_v2(self, test_context, document_service, prepare_test_data_convergent_self):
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

        with allure.step("The client checks client data"):
            self.client_page.get_client_fields().next()
            step_view_response = self.client_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_DOCUMENT.value

        with allure.step("The client checks the passport data"):
            self.document_page.get_document().next()
            step_view_response = self.document_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_ADDRESS.value

        with allure.step("The client checks addresses"):
            self.address_page.get_addresses().next()
            step_view_response = self.address_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_MSISDN_ICCID.value

        with allure.step("The client enters msisdn and sim iccid"):
            self.mvno_page.get_msisdn_iccid().next()
            step_view_response = self.address_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_WAITING_SIGNATURE.value
        #
        # with allure.step("The client chooses the delivery method"):
        #     self.delivery_page.get_delivery_methods().next()
        #     step_view_response = self.delivery_page.step()
        #     test_context.set_param("current_view", step_view_response.get("view"))
        #     assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_EMAIL_CONFIRM.value
        #
        # with allure.step("Confirm email"):
        #     self.email_confirm_page.get_email().confirm_email().next()
        #     step_view_response = self.email_confirm_page.step()
        #     test_context.set_param("current_view", step_view_response.get("view"))
        #     assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_WAITING_SIGNATURE.value

        with allure.step("Waiting page"):
            step_view_response = self.waiting_page.wait_get_step(5)
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ConvergentSelfForm.CONVERGENT_SELF_COMPLETE.value

        with allure.step("Wait finishing business process"):
            self.waiting_page.wait(10)

        with allure.step("Check task status is COMPLETED and clean personal data"):
            self.process_checker.check_status_is_completed()

        with allure.step("Check clear personal data"):
            self.process_checker.check_clear_personal_data()

        with allure.step("Check Camunda activities path"):
            self.process_checker.check_camunda_activities_path()

        with allure.step("Attach document to report"):
            document_service.download_and_attach_documents()
