import allure
import pytest
import urls
from common_api.base_api import BaseAPI
from models.camunda_activities.convergent_crm import ConvergentCrmV2
from models.camunda_activities.convergent_crm import ConvergentCrmV3
from models.form_enums.convergent_crm import ConvergentCrmForm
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

class TestE2EConvergentCrm:

    source_value = ['CRM_SOUTH_V3', 'CRM_NORTH_WEST_V3', 'CRM_URAL_V3']
    type_task = ['CONVERGENT_CRM']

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
    @pytest.mark.camunda_path(ConvergentCrmV3.happy_path_goskey_activities_ids.value)
    def test_e2e_convergent_crm_goskey(self, test_context, document_service, prepare_test_data_convergent_crm):
        with allure.step("Check task status is ACTIVE"):
            self.process_checker.check_status_is_active()