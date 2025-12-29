import os

import psycopg2
import pytest
from requests import Session

from config import db_config, DbConfig
from config import report_notification_config
from context import TestContext
from database.bis_repository import BisRepository
from database.edplugs_repository import EdplugsRepository
from database.task_repository import TaskRepository
from logger import logger
from services.document_service import DocumentService
from services.email_notification_service import EmailNotificationService
from services.report_service import ReportServiceRemote, ReportServiceLocal
from utils.task_ids_decorator import cleanup_test_task_ids


@pytest.fixture(scope="function", autouse=True)
def test_context() -> TestContext:
    current_test_context = TestContext()
    return current_test_context


@pytest.fixture(scope="session")
def db_conf() -> DbConfig:
    return db_config


@pytest.fixture(scope="session")
def db_connection(db_conf) -> psycopg2.connect:
    conn = psycopg2.connect(
        host=db_conf.db_host,
        user=db_conf.db_user,
        password=db_conf.db_pass,
        dbname=db_conf.db_name,
        port=db_conf.db_port
    )
    yield conn
    conn.close()


@pytest.fixture(scope="function")
def task_repository(db_connection) -> TaskRepository:
    return TaskRepository(db_connection)


@pytest.fixture(scope="function")
def edplugs_repository(db_connection) -> EdplugsRepository:
    return EdplugsRepository(db_connection)


@pytest.fixture(scope="function")
def bis_repository(db_connection) -> BisRepository:
    return BisRepository(db_connection)


@pytest.fixture(scope="function")
def db_cursor(db_connection):
    cursor = db_connection.cursor()
    yield cursor
    cursor.close()


@pytest.fixture(scope="function")
def session():
    session = Session()
    yield session
    session.close()


@pytest.fixture(scope="function")
def cleanup_database(task_repository, test_context):
    yield
    task_repository.delete_task_by_task_id_from_all_tables(test_context.get_param("task_id"))


@pytest.fixture(scope="function")
def create_success_schema():
    return {
        "type": "object",
        "properties": {
            "success": {
                "type": "boolean"
            },
            "taskId": {
                "type": "string",
                "format": "uuid"
            }
        },
        "required": ["success", "taskId"]
    }


@pytest.fixture(scope="function")
def create_error_schema():
    return {
        "type": "object",
        "properties": {
            "success": {"type": "boolean"},
            "error": {
                "type": "object",
                "properties": {
                    "code": {"type": "number"},
                    "type": {"type": "string"},
                    "message": {"type": "string"}
                },
                "required": ["code", "type", "message"]
            }
        },
        "required": ["success", "error"]
    }


@pytest.fixture(scope='function')
def document_service(test_context, task_repository):
    return DocumentService(test_context, task_repository, use_ssh=report_notification_config.use_ssh_tunnel)


def pytest_sessionfinish(session, exitstatus):
    try:
        report_service = None
        if report_notification_config.deploy_report == 'remote':
            report_service = ReportServiceRemote()
        else:
            report_service = ReportServiceLocal()
        logger.debug(f"USE SSH: {report_notification_config.use_ssh_tunnel}")
        notification_service = EmailNotificationService(report_notification_config.use_ssh_tunnel)

        if report_service.generate_report():
            logger.info("Report generated successfully")
            if report_service.deploy_report():
                logger.info("Report deployed successfully")

                success = notification_service.send_notification()
                all_results = notification_service.get_notification_results()
                successful_results = notification_service.get_successful_notifications()
                failed_results = notification_service.get_failed_notifications()

                if successful_results:
                    message_ids = [result.message_id for result in successful_results]
                    logger.info(f"Successfully sent notifications with message_ids: {message_ids}")

                if failed_results:
                    failed_info = [(result.recipient, result.message_id, result.error)
                                   for result in failed_results]
                    logger.error(f"Failed notifications: {failed_info}")

                if success:
                    logger.info("All notifications sent successfully")
                else:
                    logger.warning("Some notifications failed to send")

        else:
            logger.warning("Skip generating and deploy report")

    except Exception as e:
        logger.error(f"Error in pytest_sessionfinish: {e}")

    test_id = os.getenv('TEST_ID')
    if test_id:
        cleanup_test_task_ids(test_id)
