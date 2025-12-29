from typing import List

from pydantic import BaseModel


class DbConfig(BaseModel):
    db_host: str
    db_port: str
    db_user: str
    db_pass: str
    db_name: str


class Environment(BaseModel):
    environment: str


class Urls(BaseModel):
    base_url_dev: str
    base_url_test: str
    create_task: str
    create_task_v2: str
    create_task_v3: str
    search_v1: str
    search_v2: str
    search_v3_one_part: str
    search_v3_two_part: str
    search_v4: str
    upload: str
    provide: str


class ReportNotificationConfig(BaseModel):
    allure_results_dir: str
    allure_report_dir: str
    allure_report_url: str
    test_id: str
    email_recipients: List[str]
    email_template_id: str
    email_subject_prefix: str
    remote_server_user: str
    remote_server_host_ip: str
    remote_server_http_port: str
    remote_report_path: str
    scc_api_url: str
    scc_auth_token: str
    archive_dev_url: str
    archive_auth_token: str
    use_ssh_tunnel: bool
    deploy_report: str


class EdPlugsConfig(BaseModel):
    ed_plugs_reload_url: str
