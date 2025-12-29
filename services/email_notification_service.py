import hashlib
import json
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from common_api.scc_api import SccAPIClient
from config import environment_config
from config import report_notification_config
from logger import logger
from models.test_results_dto import TestResults
from services.notification_service import NotificationService


@dataclass
class NotificationResult:
    recipient: str
    success: bool
    message_id: str
    error: Optional[str] = None

    def __str__(self):
        status = "SUCCESS" if self.success else "FAILED"
        return f"Notification to {self.recipient} [{self.message_id}] - {status}"


class EmailNotificationService(NotificationService):
    def __init__(self, use_ssh: bool = False):
        self.report_url = report_notification_config.allure_report_url
        self.test_id = report_notification_config.test_id
        self.report_dir = Path(report_notification_config.allure_report_dir)
        self.email_template_id = report_notification_config.email_template_id
        self.email_recipients = report_notification_config.email_recipients
        self.email_subject_prefix = report_notification_config.email_subject_prefix
        self.scc_api = SccAPIClient(use_ssh=use_ssh)
        self._cached_test_results = None
        self._notification_history: List[NotificationResult] = []

    def send_notification(self) -> bool:

        try:

            test_results = self._parse_allure_report()
            logger.debug(f"Current test_id for notification: {self.test_id}")

            if self.test_id != '':
                test_results.report_url = f"{self.report_url}{self.test_id}"
            else:
                test_results.report_url = self.report_url
            logger.debug(f"Final report url: {test_results.report_url}")

            self._notification_history.clear()

            for recipient in self.email_recipients:
                result = self._send_single_notification(recipient, test_results)
                self._notification_history.append(result)

            self._log_notification_summary()

            return all(result.success for result in self._notification_history)

        except Exception as e:
            logger.error(f"Error send notification: {e}")
            return False

    def get_notification_results(self) -> List[NotificationResult]:
        return self._notification_history.copy()

    def get_successful_notifications(self) -> List[NotificationResult]:
        return [result for result in self._notification_history if result.success]

    def get_failed_notifications(self) -> List[NotificationResult]:
        return [result for result in self._notification_history if not result.success]

    def _send_single_notification(self, recipient: str, test_results: TestResults) -> NotificationResult:
        message_id = self._generate_message_id(recipient)

        try:
            payload = self._build_payload(recipient, test_results, message_id)
            response = self.scc_api.send_email_notification(payload)

            logger.info(f"Notification sent to {recipient} with message_id: {message_id}")
            return NotificationResult(
                success=True,
                recipient=recipient,
                message_id=message_id
            )

        except Exception as e:
            logger.error(f"Failed to send notification to {recipient} (message_id: {message_id}): {e}")
            return NotificationResult(
                success=False,
                recipient=recipient,
                message_id=message_id,
                error=str(e)
            )

    def _build_payload(self, recipient: str, test_results: TestResults, message_id: str) -> Dict[str, Any]:
        test_status, test_status_class = self._get_test_status(test_results)
        failed_tests_list = self._format_failed_test_names(test_results.failed_test_names)
        broken_tests_list = self._format_broken_test_names(test_results.broken_test_names)

        return {
            "external-id1": "kc",
            "external-id3": "edb2c",
            "messages": [
                {
                    "email-address": recipient,
                    "template-id": self.email_template_id,
                    "message-id": message_id,
                    "variables": {
                        "comment": test_results.comment,
                        "environment": str(test_results.environment),
                        "total": str(test_results.total),
                        "passed": f"{test_results.passed} ({test_results.success_rate:.1f}%)",
                        "failed": f"{test_results.failed} ({test_results.failure_rate:.1f}%)",
                        "broken": f"{test_results.broken} ({test_results.broken_rate:.1f}%)",
                        "skipped": str(test_results.skipped),
                        "duration": test_results.duration_formatted or "No time",
                        "startTime": test_results.start_time_formatted or "No time",
                        "reportUrl": test_results.report_url,
                        "listFailedTests": failed_tests_list,
                        "listBrokenTests": broken_tests_list,
                        "testStatus": test_status,
                        "testStatusClass": test_status_class
                    },
                    "email": {
                        "content": {
                            "attached-files": None,
                            "subject": f"{self.email_subject_prefix} {test_status}"
                        }
                    }
                }
            ]
        }

    def _generate_message_id(self, recipient: str) -> str:
        recipient_hash = hashlib.md5(recipient.encode()).hexdigest()[:8]
        timestamp = str(uuid.uuid4())[:8]
        return f"autotest-{timestamp}-{recipient_hash}"

    def _log_notification_summary(self):
        total = len(self._notification_history)
        successful = len(self.get_successful_notifications())
        failed = len(self.get_failed_notifications())

        logger.info(f"=== NOTIFICATION SUMMARY ===")
        logger.info(f"Total recipients: {total}")
        logger.info(f"Successful: {successful}")
        logger.info(f"Failed: {failed}")

        for result in self._notification_history:
            status = "SUCCESS" if result.success else "FAILED"
            logger.info(f"  {status}: {result}")

        if failed > 0:
            failed_recipients = [result.recipient for result in self.get_failed_notifications()]
            logger.warning(f"Failed recipients: {', '.join(failed_recipients)}")

    def _get_test_status(self, test_results) -> tuple:
        if test_results.failed == 0 and test_results.broken == 0:
            return "[SUCCESS] ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО", "success"
        elif test_results.failed > 0:
            return "[FAIL] ЕСТЬ УПАВШИЕ ТЕСТЫ", "failure"
        else:
            return "[BROKEN] ЕСТЬ СЛОМАННЫЕ ТЕСТЫ", "warning"

    def _format_failed_test_names(self, test_names) -> str:
        if not test_names:
            return "No failed tests"

        max_tests = 10
        displayed_tests = test_names[:max_tests]
        formatted_list = "\n".join([f"• {test}" for test in displayed_tests])

        if len(test_names) > max_tests:
            formatted_list += f"\n\n... and more {len(test_names) - max_tests} tests"

        return formatted_list

    def _format_broken_test_names(self, test_names) -> str:
        if not test_names:
            return "No broken tests"

        max_tests = 10
        displayed_tests = test_names[:max_tests]
        formatted_list = "\n".join([f"• {test}" for test in displayed_tests])

        if len(test_names) > max_tests:
            formatted_list += f"\n\n... and more {len(test_names) - max_tests} tests"

        return formatted_list

    def _parse_allure_report(self):
        try:
            summary_data = self._get_summary_data()
            statistic = summary_data.get("statistic", {})
            time = summary_data.get("time", {})

            failed_test_names, broken_test_names = self._get_test_names_by_status_from_suits()

            environment = environment_config.environment

            results = TestResults(
                comment="General test run statistics",
                environment=environment,
                total=statistic.get('total', 0),
                passed=statistic.get('passed', 0),
                failed=statistic.get('failed', 0),
                broken=statistic.get('broken', 0),
                skipped=statistic.get('skipped', 0),
                duration=time.get('duration', 0) / 1000,
                start_time=time.get('start', ''),
                failed_test_names=failed_test_names,
                broken_test_names=broken_test_names
            )

            return results

        except Exception as e:
            logger.error(f"Parsing error: {e}")
            return TestResults(
                comment="Error parsing report",
                total=0, passed=0, failed=0, broken=0, skipped=0, duration=0,
                environment={"environment": "ERROR"}
            )

    def _get_test_names_by_status_from_suits(self) -> Tuple[List[str], List[str]]:
        if self.test_id != '':
            suites_file = Path(f"{self.report_dir}/{self.test_id}") / "data" / "suites.json"
        else:
            suites_file = self.report_dir / "data" / "suites.json"

        if not suites_file.exists():
            return [], []

        try:

            with open(suites_file, 'r', encoding='utf-8') as f:
                suites_data = json.load(f)

            failed_test_names = []
            broken_test_names = []

            self._collect_all_test_names_by_status(
                suites_data.get('children', []),
                [],
                failed_test_names,
                broken_test_names
            )

            return failed_test_names[:20], broken_test_names[:20]

        except Exception as e:
            logger.error(f"Read suites.json error: {e}")
            return [], []

    def _collect_all_test_names_by_status(self, nodes: List[Dict], current_path: List[str],
                                          failed_tests: List[str], broken_tests: List[str]) -> None:
        for node in nodes:
            node_name = node.get('name', '')
            new_path = current_path.copy()

            if node_name and node_name != 'suites':
                new_path.append(node_name)

            status = node.get('status')
            if status in ['failed', 'broken']:
                full_name = " > ".join(new_path) if new_path else node_name

                if status == 'failed':
                    failed_tests.append(full_name)
                elif status == 'broken':
                    broken_tests.append(full_name)

            if 'children' in node:
                self._collect_all_test_names_by_status(
                    node['children'], new_path, failed_tests, broken_tests
                )

    def _get_summary_data(self) -> Dict[str, Any]:
        logger.debug(f"Current test_id for notification: {self.test_id}")

        if self.test_id != '':
            summary_file = Path(f"{self.report_dir}/{self.test_id}") / "widgets" / "summary.json"
        else:
            summary_file = self.report_dir / "widgets" / "summary.json"
        logger.debug(f"Final dir for parsing results: {summary_file}")

        if summary_file.exists():
            with open(summary_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
