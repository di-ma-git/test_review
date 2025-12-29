import pytest

import urls
from common_api.base_api import BaseAPI
from models.camunda_activities.contract_far_east_v2 import ContractFarEastV2
from models.form_enums.secondary_documents import SecondaryDocumentsV3
from models.form_enums.contract_far_east_v2 import ContractFarEastV2Form
from tests.v2.e2e.pom.register_page import RegisterPage
from tests.v2.e2e.pom.login_page import LoginPage
from tests.v2.e2e.pom.offer_page import OfferPage
from tests.v2.e2e.pom.client_page import ClientPage
from tests.v2.e2e.pom.email_confirm_page import EmailConfirmPage
from tests.v2.e2e.pom.document_primary_page import DocumentPrimaryPage
from tests.v2.e2e.pom.address_page import AddressPage
from tests.v2.e2e.pom.delivery_page import DeliveryPage
from tests.v2.e2e.pom.waiting_page import WaitingPage
from tests.v2.e2e.pom.pdf_preview_page import PdfPreviewPage
from tests.v2.e2e.pom.employee_confirm_page import EmployeeConfirmPage
from tests.v2.e2e.pom.client_signature_page import ClientSignaturePage
from tests.v2.e2e.pom.upload_api import UploadAPI
from services.process_check_service import ProcessCheckService
import allure


class TestE2EContractFarEastV2:
    # source_value = ['CRM_VOLGA_V2', 'CRM_SOUTH_V2', 'CRM_NORTH_WEST_V2', 'CRM_URAL_V2', 'CRM_FAR_EAST_V2']
    source_value = ['CRM_FAR_EAST_V2']
    type_task = ['CONTRACT']
    camunda_path = [
        ContractFarEastV2.happy_path_with_preview_activities_ids.value,
        # ContractFarEastV2.happy_path_with_preview_activities_ids.value
    ]

    @pytest.fixture(scope="function")
    def setup(self, session, test_context, task_repository, camunda_path):
        url = urls.BASE_URL_FRONT_DEV_APP
        path = urls.EAST_PATH
        self.base_api = BaseAPI(session, url, path, test_context=test_context)
        self.register_page = RegisterPage(self.base_api)
        self.login_page = LoginPage(self.base_api, task_repository)
        self.offer_page = OfferPage(self.base_api)
        self.client_page = ClientPage(self.base_api)
        self.email_confirm_page = EmailConfirmPage(self.base_api, task_repository)
        self.document_primary_page = DocumentPrimaryPage(self.base_api)
        self.address_page = AddressPage(self.base_api)
        self.delivery_page = DeliveryPage(self.base_api)
        self.waiting_page = WaitingPage(self.base_api)
        self.pdf_preview_page = PdfPreviewPage(self.base_api)
        self.employee_confirm_page = EmployeeConfirmPage(self.base_api)
        self.client_signature_page = ClientSignaturePage(self.base_api, task_repository)
        self.upload = UploadAPI(test_context)
        self.process_checker = ProcessCheckService(test_context, task_repository)

    @pytest.mark.usefixtures("setup")
    @pytest.mark.parametrize('source_value', source_value)
    @pytest.mark.parametrize('type_task', type_task)
    @pytest.mark.parametrize('camunda_path', camunda_path)
    def test_e2e_contract_far_east_v2_preview(self, test_context, prepare_test_data_contract):
        with allure.step("Check task status is ACTIVE"):
            self.process_checker.check_status_is_active()

        with allure.step("Login"):
            self.register_page.register()
            self.login_page.login().find_task()
            step_view_response = self.login_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractFarEastV2Form.EAST_OFFER.value

        with allure.step("Accept offer"):
            self.offer_page.get_consent().settings().next_consent()
            step_view_response = self.offer_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractFarEastV2Form.CLIENT.value

        with allure.step("Client check client data"):
            self.client_page.get_client_fields().next()
            step_view_response = self.client_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractFarEastV2Form.EMAIL_CONFIRM.value

        with allure.step("Confirm email"):
            self.email_confirm_page.get_email().confirm_email().next()
            step_view_response = self.email_confirm_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == SecondaryDocumentsV3.UNIFORM_DOCUMENT_PRIMARY.value

        with allure.step("Client check passport data"):
            self.document_primary_page.get_nationality().get_document_primary().next()
            step_view_response = self.document_primary_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractFarEastV2Form.ADDRESS.value

        with allure.step("Client check addresses"):
            self.address_page.get_addresses().next()
            step_view_response = self.address_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractFarEastV2Form.EAST_DELIVERY.value

        with allure.step("Client chooses delivery method"):
            self.delivery_page.get_delivery_methods().alternative()
            step_view_response = self.address_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractFarEastV2Form.WAITING.value

        # Снять комментарий если отключили заглушку с Upload
        # with allure.step("Send UPLOAD and wait 10 sec"):
        #     self.upload.send(10)

        with allure.step("Waiting page"):
            step_view_response = self.waiting_page.wait_get_step(1)
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractFarEastV2Form.EAST_PDF_PREVIEW.value

        with allure.step("Show documents preview"):
            self.pdf_preview_page.get_files().next()
            step_view_response = self.pdf_preview_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractFarEastV2Form.EMPLOYEE_CONFIRM.value

        with allure.step("Installer confirms client information is correct"):
            self.employee_confirm_page.get_client_document().employee_confirm().next()
            step_view_response = self.employee_confirm_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractFarEastV2Form.EAST_SIGNATURE.value

        with allure.step("Client sign documents with sms code"):
            self.client_signature_page.signature().next()
            step_view_response = self.client_signature_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractFarEastV2Form.COMPLETE.value

        # Снять комментарий если отключили заглушку с Upload
        # with allure.step("Send UPLOAD and wait 10 sec"):
        #     self.upload.send()

        with allure.step("Wait finishing business process"):
            self.waiting_page.wait(30)

        with allure.step("Check task status is COMPLETED and clean personal data"):
            self.process_checker.check_status_is_completed()

        with allure.step("Check clear personal data"):
            self.process_checker.check_clear_personal_data()

        with allure.step("Check Camunda activities path"):
            self.process_checker.check_camunda_activities_path()
