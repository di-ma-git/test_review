import allure
import pytest

from services.process_check_service import ProcessCheckService
from tests.v3.e2e.pom.waiting_page import WaitingPage
from models.camunda_activities.sign_doc_wrap import SigningDocumentWrapper

class TestE2ESigningDocumentWrapper:
    source_value = ['CRM_MOSCOW_V3', 'CRM_CENTER_V3']
    type_task = ['SIGNING_DOCUMENTS_WRAPPER']
    file_type = ['docremotesite', 'remotemvno', 'remotesite', 'remoteSiteAct', 'EFD.App.Equip.Property',
                 'EFD.App.Equip.Rent', 'EFD.App.Services', 'EFD.App.Works', 'EFD.Contract']

    @pytest.fixture()
    def setup(self, test_context, task_repository):
        self.process_checker = ProcessCheckService(test_context, task_repository)
        self.waiting_page = WaitingPage()


    @pytest.mark.usefixtures("setup")
    @pytest.mark.parametrize('source_value', source_value, ids=source_value)
    @pytest.mark.parametrize('type_task', type_task, ids=type_task)
    @pytest.mark.parametrize('file_type', file_type, ids=file_type)
    @pytest.mark.camunda_path(SigningDocumentWrapper.happy_path_ids.value)
    @pytest.mark.parallel
    def test_e2e_signing_document_wrapper(self, document_service, prepare_test_data_sign_doc_wrapper):
        with allure.step("Check task status is ACTIVE"):
            self.process_checker.check_status_is_active()

        with allure.step("Wait"):
            self.waiting_page.wait(120)

        with allure.step("Check task status is COMPLETED and clean personal data"):
            self.process_checker.check_status_is_completed()

        with allure.step("Check clear personal data"):
            self.process_checker.check_clear_personal_data()

        with allure.step("Check Camunda activities path"):
            self.process_checker.check_camunda_activities_path()

        with allure.step("Attach document to report"):
            document_service.download_and_attach_documents()
