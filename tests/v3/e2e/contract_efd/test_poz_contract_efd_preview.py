import allure
import pytest

import urls
from common_api.base_api import BaseAPI
from models.camunda_activities.efd import EFD
from models.form_enums.efd import EFDForm
from models.form_enums.secondary_documents import SecondaryDocumentsV3
from services.process_check_service import ProcessCheckService
from tests.v3.e2e.pom.address_page import AddressPage
from tests.v3.e2e.pom.client_page import ClientPage
from tests.v3.e2e.pom.delivery_page import DeliveryPage
from tests.v3.e2e.pom.document_attorney_page import DocumentAttorneyPage
from tests.v3.e2e.pom.document_primary_page import DocumentPrimaryPage
from tests.v3.e2e.pom.email_confirm_page import EmailConfirmPage
from tests.v3.e2e.pom.employee_confirm_page import EmployeeConfirmPage
from tests.v3.e2e.pom.equipment_page import EquipmentPage
from tests.v3.e2e.pom.login_page import LoginPage
from tests.v3.e2e.pom.offer_page import OfferPage
from tests.v3.e2e.pom.pdf_preview_page import PdfPreviewPage
from tests.v3.e2e.pom.register_page import RegisterPage
from tests.v3.e2e.pom.sms_signature_page import SmsSignaturePage
from tests.v3.e2e.pom.waiting_page import WaitingPage


class TestE2EContractEfd:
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
        self.email_confirm_page = EmailConfirmPage(self.base_api, task_repository)
        self.document_primary_page = DocumentPrimaryPage(self.base_api)
        self.document_attorney_page = DocumentAttorneyPage(self.base_api)
        self.address_page = AddressPage(self.base_api)
        self.delivery_page = DeliveryPage(self.base_api)
        self.equipment_page = EquipmentPage(self.base_api)
        self.waiting_page = WaitingPage(self.base_api)
        self.pdf_preview_page = PdfPreviewPage(self.base_api)
        self.employee_confirm_page = EmployeeConfirmPage(self.base_api)
        self.sms_signature_page = SmsSignaturePage(self.base_api, task_repository)
        self.process_checker = ProcessCheckService(test_context, task_repository)

    @pytest.mark.usefixtures("setup")
    @pytest.mark.parametrize('source_value', source_value, ids=lambda params: f"{params}")
    @pytest.mark.parametrize('type_task', type_task, ids=lambda params: f"{params}")
    @pytest.mark.camunda_path(EFD.happy_path_with_preview_activities_ids.value)
    def test_e2e_contract_efd_preview(self, test_context, document_service, prepare_test_data_efd):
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

        with allure.step("The client checks client data"):
            self.client_page.get_client_fields().next()
            step_view_response = self.client_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_EMAIL_CONFIRM.value

        with allure.step("Confirm email"):
            self.email_confirm_page.get_email().confirm_email().next()
            step_view_response = self.email_confirm_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == SecondaryDocumentsV3.UNIFORM_DOCUMENT_PRIMARY.value

        with allure.step("The client checks the passport data"):
            self.document_primary_page.get_nationality().get_document_primary().next()
            step_view_response = self.document_primary_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == SecondaryDocumentsV3.UNIFORM_DOCUMENT_ADDON.value

        with allure.step("The client checks the attorney data"):
            self.document_attorney_page.get_consent_to_use_confidant_data().get_attorney().next()
            step_view_response = self.document_attorney_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_ADDRESS.value

        with allure.step("The client checks addresses"):
            self.address_page.get_addresses().next()
            step_view_response = self.address_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_DELIVERY.value

        with allure.step("The client chooses the delivery method"):
            self.delivery_page.get_delivery_methods().next()
            step_view_response = self.delivery_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_EQUIPMENT.value

        with allure.step("The client checks the transferred equipment"):
            self.equipment_page.get_equipment().alternative()
            step_view_response = self.equipment_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_WAITING.value

        with allure.step("Waiting page"):
            step_view_response = self.waiting_page.wait_get_step(5)
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_PDF_PREVIEW.value

        with allure.step("Show documents preview"):
            self.pdf_preview_page.get_files().next()
            step_view_response = self.pdf_preview_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_EMPLOYEE_CONFIRM.value

        with allure.step("Installer confirms client information is correct"):
            self.employee_confirm_page.employee_confirm().next()
            step_view_response = self.employee_confirm_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_SIGNATURE.value

        with allure.step("Client sign documents with sms code"):
            self.sms_signature_page.signature().next()
            step_view_response = self.sms_signature_page.step()
            self.sms_signature_page.get_payment().get_price_list()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == EFDForm.EFD_COMPLETE.value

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



