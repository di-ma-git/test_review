import datetime
import time
from typing import List

from common_api.search import OutParams
from context import TestContext
from database.task_repository import TaskRepository
from logger import logger
from services.camunda_checker_service import CamundaChecker


class ProcessCheckService:

    def __init__(self, context: TestContext, repository: TaskRepository):
        self.context = context
        self.repository = repository
        self.task_id = None
        self.dls_task_ids = []
        self.camunda_checker = CamundaChecker(context)

    def check_status_is_active(self) -> bool:
        self.task_id = self.context.get_param('task_id')
        status = self.repository.get_task_status(self.task_id)
        assert status in ("ACTIVE", "CREATED"), f"Expected ACTIVE or CREATED, but got {status}"
        return True

    def check_status_is_canceled(self) -> bool:
        self.task_id = self.context.get_param('task_id')
        status = self.repository.get_task_status(self.task_id)
        assert status == "CANCELED", f"Expected CANCELED, but got {status}"
        return True

    def check_child_status_is_canceled(self) -> bool:
        self.dls_task_ids = self.context.get_param('dls_task_ids')
        for task in self.dls_task_ids:
            status = self.repository.get_task_status(task)
            assert status == "CANCELED", f"Expected CANCELED, but got {status}"
        return True

    def check_status_is_completed(self) -> bool:
        expected_status = "COMPLETED"
        attempts = 10
        delay = 5
        for attempt in range(attempts):
            status = self.repository.get_task_status(self.task_id)
            if status == expected_status:
                logger.info(f"Status {expected_status} reached on attempt {attempt + 1}")
                return True
            logger.info(f"Attempt {attempt + 1}/{attempts}: Status = {status}")

            if status == 'SIGNED':
                logger.info(f"Status is {status}, waiting {delay} seconds")
            else:
                logger.error(f"Unexpected status: {status}")

            if attempt < attempts - 1:
                time.sleep(delay)
            else:
                logger.warning(f"Last attempt reached. Status is still {status}")

        final_status = self.repository.get_task_status(self.task_id)
        raise AssertionError(
                f"Status check failed: expected '{expected_status}', but got '{final_status}' after {attempts} attempts")

    def check_camunda_activities_path(self) -> bool:
        assert self.camunda_checker.check_history_activities()
        return True

    def check_clear_personal_data(self) -> bool:
        data = self.repository.get_task_by_task_id(self.task_id)
        document = data.get("content", {}).get("document")
        today = datetime.date.today()
        yesterday = today - datetime.timedelta(days=1)

        today_str = today.strftime("%d.%m.%Y")
        yesterday_str = yesterday.strftime("%d.%m.%Y")

        str_pd = {
            "series": document.get("series"),
            "number": document.get("number"),
            "departmentCode": document.get("departmentCode"),
            "placeOfIssue": document.get("placeOfIssue"),
            "placeOfBirth": document.get("placeOfBirth")
        }

        date_pd = {
            "dateOfIssue": document.get("dateOfIssue"),
            "expirationDate": document.get("expirationDate"),
            "dateOfBirth": document.get("dateOfBirth")
        }

        for key, value in str_pd.items():
            assert value == "-", f"Field {key} should be '-', but got '{value}'"

        for key, value in date_pd.items():
            assert value in (today_str, yesterday_str), f"Field {key} should be '{today_str}' or '{yesterday_str}', but got '{value}'"

        return True

    def check_client_from_black_list(self):
        black_list_response = self.repository.get_black_list_response(self.task_id)
        count = 0
        for result in black_list_response:
            if isinstance(result, dict):
                matched_parties = result.get('matchedParty', [])
                for party in matched_parties:
                    if isinstance(party, dict):
                        party_data = party.get('party', {})
                        if party_data.get('sourceSystem') == 'TERRORIST':
                            count += 1
                            logger.debug(f"Found TERRORIST: {party_data}")

        if count == 0:
            print(f"COUNTER TERRORIST WIN!")
        elif count == 1:
            print(f"{count} TERRORIST WINS!")
        elif count > 1:
            print(f"{count} TERRORISTS WIN!")
        assert count > 0
        return True

    def check_state_is_updated(self) -> bool:
        state = self.repository.get_task_state(self.task_id)
        assert state == 'UPDATED', f"Expected UPDATED, but got {state}"
        return True

    def check_search_first_results(self, first_result: dict, requested_fields: List[str]):

        self.task_id = self.context.get_param('task_id')
        data_expected = self.repository.get_task_by_task_id(self.task_id)

        if 'data' in data_expected:
            data_expected = data_expected['data']

        expected = OutParams()

        if 'identificationValue' in requested_fields:
            expected.identificationValue = data_expected.get('identificationValue')

        if 'taskId' in requested_fields:
            expected.taskId = self.task_id

        if 'status' in requested_fields:
            expected.status = self.repository.get_task_status(self.task_id)

        if 'reason' in requested_fields:
            expected.reason = self.repository.get_reason_by_task_id(self.task_id)

        if 'type' in requested_fields:
            expected.type = data_expected.get('type')

        if 'source' in requested_fields:
            expected.source = data_expected.get('source')

        if 'branch' in requested_fields:
            expected.branch = data_expected.get('branch')

        if 'installerCode' in requested_fields and 'content' in data_expected:
            expected.installerCode = data_expected['content'].get('contract', {}).get('installerCode')

        if 'equipment' in requested_fields and 'content' in data_expected:
            expected.equipment = data_expected['content'].get('equipment')

        if 'installationAddress' in requested_fields and 'content' in data_expected:
            expected.installationAddress = data_expected['content'].get('installationAddress')

        if 'transfer' in requested_fields and 'content' in data_expected:
            expected.transfer = data_expected['content'].get('transfer')

        if 'domain' in requested_fields:
            task_type = data_expected.get('type')
            if task_type:
                expected.domain = self.repository.get_domain_by_type(type=task_type)

        actual = OutParams()

        for field in requested_fields:
            value = first_result.get(field)
            setattr(actual, field, value)

        for field in requested_fields:
            expected_value = getattr(expected, field)
            actual_value = getattr(actual, field)

            if isinstance(expected_value, dict) and isinstance(actual_value, dict):
                assert expected_value == actual_value, \
                    f"Field '{field}' mismatch.\nExpected: {expected_value}\nActual: {actual_value}"
            else:
                assert expected_value == actual_value, \
                    f"Field '{field}': expected '{expected_value}', got '{actual_value}'"

        return True

    def check_convert_price_list(self) -> bool:
        price_list = self.repository.get_task_by_task_id(self.task_id)
        if price_list:
            return True
        return False



