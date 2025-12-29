from http import HTTPStatus
from typing import Dict, List, Optional
from urllib.parse import urlparse

import requests
from paramiko import Ed25519Key
from requests import adapters
from sshtunnel import SSHTunnelForwarder

from config import report_notification_config
from logger import logger
from utils.ssh_tunnel_util import ssh_tunnel_util


class ArchiveAPIClient:

    def __init__(self, use_ssh: bool = False):
        self.archive_url = report_notification_config.archive_dev_url
        self.auth_token = report_notification_config.archive_auth_token
        self.api_key = "f36c375a-d404-413c-9592-2bb52b7574ed"
        self.segment = "B2C"
        self.session = requests.Session()
        self.documents: Dict[str, bytes] = {}
        self.use_ssh = use_ssh
        self.tunnel: Optional[SSHTunnelForwarder] = None
        self.session.headers.update({
            "Authorization": f"Basic {self.auth_token}",
            "Host": "api-gw-sandbox.eip.rt.ru"
        })
        self.session.mount('https://', adapters.HTTPAdapter(max_retries=3))
        self.remote_host = urlparse(self.archive_url).hostname

    def download_file_direct(self, branch: str, doc: Dict[str, str]):
        file_name = doc["file_name"]
        i_document = doc["i_document"]

        url = f"{self.archive_url}/{branch}"
        params = {
            "apikey": self.api_key,
            "segmentDoc": self.segment,
            "iDocument": i_document
        }

        logger.debug(f"Request url: {url}")
        logger.info(f"Downloading file with params: {params}")

        response = self.session.get(
            url=url,
            params=params,
            timeout=30,
            verify=False
        )

        if response.status_code == HTTPStatus.OK:
            self.documents[file_name] = response.content
            logger.info(f"Successfully downloaded file: {file_name}")
        else:
            self._handle_download_error(response, file_name)

    def download_file_via_ssh(self, branch: str, doc: Dict[str, str]):
        file_name = doc["file_name"]
        i_document = doc["i_document"]

        with ssh_tunnel_util.create_tunnel(self.remote_host, 443, use_https=True) as local_url:
            tunnel_url = f"{local_url}/eip-dev/fileTransfer/1.0/digital-archive/file-doc/get/{branch}"

            params = {
                "apikey": self.api_key,
                "segmentDoc": self.segment,
                "iDocument": i_document
            }

            logger.debug(f"Downloading via ssh tunnel: {tunnel_url}")

            self.session.headers['Host'] = self.remote_host

            logger.info(f"Downloading file with params: {params}")

            response = self.session.get(
                url=tunnel_url,
                params=params,
                timeout=30,
                verify=False
            )

            if response.status_code == HTTPStatus.OK:
                self.documents[file_name] = response.content
                logger.info(f"Successfully downloaded file via SSH: {file_name}")
            else:
                self._handle_download_error(response, file_name)

    def download_file(self, branch: str, doc: Dict[str, str]):
        file_name = doc.get("file_name")
        i_document = doc.get("i_document")

        if not i_document or not file_name:
            logger.warning(f"Skipping document {doc} due to missing required fields")
            return

        try:
            if self.use_ssh:
                self.download_file_via_ssh(branch, doc)
            else:
                self.download_file_direct(branch, doc)

        except Exception as e:
            logger.error(f"Error downloading file {file_name}: {e}")
            raise

    def download_files(self, branch: str, docs: List) -> Dict[str, bytes]:
        self.documents = {}
        success_downloads = 0

        logger.info(f"Downloading {len(docs)} files via {'SSH' if self.use_ssh else 'direct'} connection")

        for index, doc in enumerate(docs):
            file_name = doc.get("file_name")
            i_document = doc.get("i_document")

            if not i_document or not file_name:
                logger.warning(f"Skipping document {index} - {file_name} with i_document: '{i_document}'")
                continue

            try:
                self.download_file(branch, doc)
                success_downloads += 1

            except Exception as e:
                logger.error(f"Error downloading file {file_name}: {e}")
                continue

        logger.info(f"Successfully downloaded {success_downloads} out of {len(docs)} files")
        return self.documents

    def test_connection(self) -> bool:
        try:
            test_url = f"{self.archive_url}/dev"
            params = {"apikey": self.api_key}

            if self.use_ssh:
                with ssh_tunnel_util.create_tunnel(self.remote_host, 443) as local_url:
                    test_url = f"{local_url}/eip-dev/fileTransfer/1.0/digital-archive/file-doc/get/dev"
                    self.session.headers['Host'] = self.remote_host
                    response = self.session.get(test_url, params=params, timeout=10, verify=False)
            else:
                response = self.session.get(test_url, params=params, timeout=10, verify=False)

            return response.status_code in [200, 404]

        except Exception as e:
            logger.error(f"Connection test failed: {e}")
            return False

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

    def close(self):
        self.session.close()

    def _handle_download_error(self, response: requests.Response, file_name: str):
        logger.error(f"Failed to download {file_name}. Status: {response.status_code}")
        logger.error(f"Response headers: {dict(response.headers)}")
        logger.error(f"Response text: {response.text[:500]}")

        if self.use_ssh:
            logger.info("SSH tunnel might be the issue. Check tunnel configuration.")

        response.raise_for_status()
