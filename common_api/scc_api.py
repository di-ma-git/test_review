from urllib.parse import urlparse

import requests
from requests import Response, Session, adapters

from config import report_notification_config
from logger import logger
from utils.ssh_tunnel_util import ssh_tunnel_util


class SccAPIClient:

    def __init__(self, use_ssh: bool = False):
        self.scc_url = report_notification_config.scc_api_url
        self.auth_token = report_notification_config.scc_auth_token
        self.session = Session()
        self.use_ssh = use_ssh
        self.remote_host = urlparse(self.scc_url).hostname
        self.session.headers.update({
            'Authorization': f'Basic {self.auth_token}',
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        })
        self.session.mount('http://', adapters.HTTPAdapter(max_retries=3))

    def send_email_notification(self, payload: dict) -> Response:
        recipient_email = payload.get('messages', [{}])[0].get('email-address',
                                                               'unknown')

        try:
            if self.use_ssh:
                return self._send_via_ssh(payload, recipient_email)
            else:
                return self._send_direct(payload, recipient_email)

        except requests.exceptions.RequestException as e:
            logger.error(f"Request error for {recipient_email}: {e}")
            raise

    def _send_direct(self, payload: dict, recipient_email: str) -> Response:
        logger.info(f"[Direct] Sending notification to {recipient_email}")

        response = self.session.post(
            url=self.scc_url,
            json=payload,
            verify=False,
            timeout=20
        )

        if response.status_code == 200:
            logger.info(f"[Direct] Successfully sent notification to {recipient_email}")
        else:
            logger.warning(
                f"[Direct] Failed sending notification for {recipient_email}. Status: {response.status_code}")
            response.raise_for_status()

        return response

    def _send_via_ssh(self, payload: dict, recipient_email: str) -> Response:
        with ssh_tunnel_util.create_tunnel(self.remote_host, 80, use_https=False) as local_url:
            tunnel_url = f"{local_url}/FWS/canonical-informing-service/message/send"

            logger.info(f"[SSH] Sending notification to {recipient_email} via tunnel")

            if tunnel_url.startswith('https'):
                tunnel_url = 'http' + tunnel_url[5:]

            # import requests
            # temp_session = requests.Session()
            #
            # for key, value in self.session.headers.items():
            #     if key.lower() != 'host':
            #         temp_session.headers[key] = value

            logger.debug(f"Final tunnel URL: {tunnel_url}")

            response = self.session.post(
                url=tunnel_url,
                json=payload,
                timeout=30
            )

            if response.status_code == 200:
                logger.info(f"[SSH] Successfully sent notification to {recipient_email}")
            else:
                logger.warning(
                    f"[SSH] Failed sending notification for {recipient_email}. Status: {response.status_code}")
                response.raise_for_status()

            return response

    def test_connection(self) -> bool:
        try:
            test_payload = {
                "external-id1": "test",
                "external-id3": "test",
                "messages": [{
                    "email-address": "test@example.com",
                    "template-id": "1",
                    "message-id": "test-connection",
                    "variables": {"test": "test"}
                }]
            }

            if self.use_ssh:
                with ssh_tunnel_util.create_tunnel(self.remote_host, 443) as local_url:
                    test_url = f"{local_url}{urlparse(self.scc_url).path}"
                    self.session.headers['Host'] = self.remote_host
                    response = self.session.post(test_url, json=test_payload, timeout=10, verify=False)
            else:
                response = self.session.post(self.scc_url, json=test_payload, timeout=10, verify=False)

            return response.status_code != 500

        except Exception as e:
            logger.error(f"SCC connection test failed: {e}")
            return False

    def close(self):
        self.session.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
