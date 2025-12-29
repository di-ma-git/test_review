import os

from dotenv import load_dotenv

from config.config_models import DbConfig, Urls, ReportNotificationConfig, Environment, EdPlugsConfig

load_dotenv()


def create_environment() -> Environment:
    return Environment(
        environment=os.getenv('ENVIRONMENT', 'DEV')
    )


def create_notification_config() -> ReportNotificationConfig:
    recipients_from_env = os.getenv('EMAIL_RECIPIENTS', 'fed@rt.ru')
    recipients_from_ui = os.getenv('ADDITIONAL_EMAIL_RECIPIENT', '')
    recipients = [email.strip() for email in recipients_from_env.split(',') if email.strip()]
    if recipients_from_ui and recipients_from_ui.strip():
        ui_email = recipients_from_ui.strip()
        if ui_email not in recipients:
            recipients.append(ui_email)

    use_ssh_tunnel_str = os.getenv("USE_SSH_TUNNEL", False)
    use_ssh_tunnel = use_ssh_tunnel_str in ('true', 'True', '1', 'yes', 'y', 'on')

    return ReportNotificationConfig(
        allure_results_dir=os.getenv('ALLURE_RESULTS_DIR', 'allure-results'),
        allure_report_dir=os.getenv('ALLURE_REPORT_DIR', 'allure-report'),
        allure_report_url=os.getenv('ALLURE_REPORT_URL', 'http://localhost/allure-report'),
        test_id=os.getenv('TEST_ID', ''),
        email_recipients=recipients,
        email_template_id=os.getenv('EMAIL_TEMPLATE_ID', '85989'),
        email_subject_prefix=os.getenv('EMAIL_SUBJECT_PREFIX', '[Autotests]'),
        remote_server_user=os.getenv('REMOTE_SERVER_USER', 'ksadmrizp-09366'),
        remote_server_host_ip=os.getenv('REMOTE_SERVER_HOST', '10.42.110.215'),
        remote_server_http_port=os.getenv('REMOTE_SERVER_PORT', '8111'),
        remote_report_path=os.getenv('REMOTE_REPORT_PATH', '/tmp/www/auto-tests'),
        scc_api_url=os.getenv('SCC_API_URL', 'https://scc-service.com/api'),
        scc_auth_token=os.getenv('SCC_AUTH_TOKEN', 'Basic ZWRvYzoxNjA3cHc='),
        archive_dev_url=os.getenv('ARCHIVE_DEV_URL', 'https://api-gw-sandbox.eip.rt.ru'),
        archive_auth_token=os.getenv('ARCHIVE_AUTH_TOKEN', 'Basic ZWRvYzp0ZXN0'),
        use_ssh_tunnel=use_ssh_tunnel,
        deploy_report=os.getenv("DEPLOY_REPORT", 'remote')
    )


def create_db_config() -> DbConfig:
    return DbConfig(
        db_host=os.getenv('DB_HOST', 'localhost'),
        db_port=os.getenv('DB_PORT', '5432'),
        db_user=os.getenv('DB_USER', 'postgres'),
        db_pass=os.getenv('DB_PASS', 'password'),
        db_name=os.getenv('DB_NAME', 'fed_tests')
    )


def create_urls_config() -> Urls:
    base_url = os.getenv('BASE_URL', 'https://devsim.ed.rt.ru')

    return Urls(
        base_url_dev=os.getenv('BASE_URL_DEV', f'{base_url}/dev'),
        base_url_test=os.getenv('BASE_URL_TEST', f'{base_url}/test'),
        create_task=os.getenv('CREATE_TASK_URL', '/api/v1/task'),
        create_task_v2=os.getenv('CREATE_TASK_V2_URL', '/api/v2/task'),
        create_task_v3=os.getenv('CREATE_TASK_V3_URL', '/api/v3/task'),
        search_v1=os.getenv('SEARCH_V1_URL', '/api/v1/search'),
        search_v2=os.getenv('SEARCH_V2_URL', '/api/v2/search'),
        search_v3_one_part=os.getenv('SEARCH_V3_ONE_PART_URL', '/api/v3/search/one'),
        search_v3_two_part=os.getenv('SEARCH_V3_TWO_PART_URL', '/api/v3/search/two'),
        search_v4=os.getenv('SEARCH_V4_URL', '/api/v4/search'),
        upload=os.getenv('UPLOAD_URL', '/api/v1/upload'),
        provide=os.getenv('PROVIDE_URL', '/api/v1/provide')
    )


def create_ed_plugs_config() -> 'EdPlugsConfig':
    return EdPlugsConfig(
        ed_plugs_reload_url=os.getenv('ED_PLUGS_RELOAD_URL', '')
    )


report_notification_config = create_notification_config()
db_config = create_db_config()
urls_config = create_urls_config()
environment_config = create_environment()
ed_plugs_config = create_ed_plugs_config()
