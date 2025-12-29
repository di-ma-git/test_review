import allure
import pytest

import urls
from common_api.base_api import BaseAPI
from models.camunda_activities.contract_sim_v2 import ContractSimV2
from models.form_enums.contract_sim_v2 import ContractSimV2Form
from services.camunda_checker_service import CamundaChecker
from tests.v3.e2e.pom.address_page import AddressPage
from tests.v3.e2e.pom.choice_page import ChoicePage
from tests.v3.e2e.pom.client_page import ClientPage
from tests.v3.e2e.pom.document_page import DocumentPage
from tests.v3.e2e.pom.gu_authorization import GUAuthorization
from tests.v3.e2e.pom.mvno_page import MvnoPage
from tests.v3.e2e.pom.tariff_page import TariffPage
from tests.v3.e2e.pom.waiting_page import WaitingPage
from tests.v3.e2e.util.test_context_sim_v2_util import TestContextSimV2Util


class TestE2eContractSimV2:
    @pytest.fixture(scope="function")
    def setup(self, session, test_context, task_repository, bis_repository):
        url = urls.BASE_URL_FRONT_DEV_SIM
        path = urls.SIM_PATH
        self.base_api = BaseAPI(session, url, path, test_context=test_context)
        self.choice_page = ChoicePage(self.base_api)
        self.gu_authorization = GUAuthorization(self.base_api, task_repository)
        self.waiting_page = WaitingPage(self.base_api)
        self.mvno_page = MvnoPage(self.base_api)
        self.client_page = ClientPage(self.base_api)
        self.document_page = DocumentPage(self.base_api)
        self.address_page = AddressPage(self.base_api)
        self.tariff_page = TariffPage(self.base_api)
        self.camunda_checker_service = CamundaChecker(test_context)
        self.test_context_util = TestContextSimV2Util(test_context, task_repository)

    @pytest.mark.usefixtures("setup")
    def test_e2e_contract_sim_v2_convergent(self, test_context, prepare_test_data_contract_sim_v2, document_service):
        with allure.step("Choice"):
            self.choice_page.choice()

        with allure.step("GosUslugi authorization and creating task"):
            self.gu_authorization.esia_code_sim()
            self.test_context_util.filling_test_context()
            self.gu_authorization.get_token()
            step_view_response = self.gu_authorization.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            # assert test_context.get_param("current_view") == ContractSimV2Form.SIM_CHECK_CLIENT_DATA.value
            assert test_context.get_param("current_view") == ContractSimV2Form.SIM_MSISDN_ICCID.value

        with allure.step("[SimCheckClientData] Waiting check client data"):
            step_view_response = self.waiting_page.wait_get_step(5)
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractSimV2Form.SIM_MSISDN_ICCID.value

        with allure.step("[SimMsisdnIccid] The client enters msisdn and sim iccid"):
            self.mvno_page.get_msisdn_iccid().next()
            step_view_response = self.mvno_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractSimV2Form.SIM_CLIENT.value

        with allure.step("[SimClient] The client checks client data"):
            self.test_context_util.update_branch()
            self.client_page.get_client_fields().next()
            step_view_response = self.client_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractSimV2Form.SIM_DOCUMENT.value

        with allure.step("The client checks the passport data"):
            self.document_page.get_document().next()
            step_view_response = self.document_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractSimV2Form.SIM_ADDRESS.value

        with allure.step("The client checks addresses"):
            self.address_page.get_addresses().next()
            step_view_response = self.address_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractSimV2Form.SIM_TARIFF.value

        with allure.step("The client checks tariff and sign by goskey"):
            self.tariff_page.get_tariff().next()
            step_view_response = self.tariff_page.step()
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractSimV2Form.SIM_WAITING_SIGNATURE.value

        with allure.step("Waiting page"):
            step_view_response = self.waiting_page.wait_get_step(10)
            test_context.set_param("current_view", step_view_response.get("view"))
            assert test_context.get_param("current_view") == ContractSimV2Form.SIM_EDIT_COMPLETE_SUCCESS.value

        with allure.step("Check Camunda activities path"):
            self.waiting_page.wait(15)
            self.camunda_checker_service.check_history_activities_new(
                ContractSimV2.happy_path_convergent_activities_ids.value)

        with allure.step("Attach document to report"):
            document_service.download_and_attach_documents()

    @pytest.mark.usefixtures("setup")
    @pytest.mark.usefixtures("info_fam_conv_mono_mvno")
    def test_e2e_contract_sim_v2_mono_mvno(self):
        pass
