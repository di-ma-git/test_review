import uuid
from http import HTTPStatus
from typing import Optional
from urllib.parse import urlparse, parse_qs

import requests
from requests import Response

import urls
from common_api.base_api import BaseAPI
from common_api.cancel import Cancel
from data import Data
from database.task_repository import TaskRepository
from logger import logger


class GUAuthorization:
    state: str
    code: str
    redirectUri: str

    def __init__(self, base_api: BaseAPI, task_repository: TaskRepository):
        self.base_api = base_api
        self.task_repository = task_repository
        self.code = "eyJ2ZXIiOjEsInR5cCI6IkpXVCIsInNidCI6ImF1dGhvcml6YXRpb25fY29kZSIsImFsZyI6IkdPU1QzNDEwXzIwMTJfMjU2In0.eyJpc3MiOiJodHRwOlwvXC9lc2lhLXBvcnRhbDEudGVzdC5nb3N1c2x1Z2kucnVcLyIsInVybjplc2lhOmNsaWVudDpzdGF0ZSI6IjVlZTRiNzcyLTNmNDUtNDVlNi04ZjYyLTI0MDE0OTM0NjdiNCIsImF1dGhfbXRoZCI6IlBXRCIsInVybjplc2lhOnNiaiI6eyJ1cm46ZXNpYTpzYmo6dHlwIjoiUCIsInVybjplc2lhOnNiajppc190cnUiOnRydWUsInVybjplc2lhOnNiajpvaWQiOjEwMDA1NDgzNDUsInVybjplc2lhOnNiajpuYW0iOiJPSUQuMTAwMDU0ODM0NSIsInVybjplc2lhOnNiajplaWQiOjc2NjI1ODB9LCJwYXJhbXMiOnsicmVtb3RlX2lwIjoiODkuMjUwLjEwLjI3IiwidXNlcl9hZ2VudCI6Ik1vemlsbGFcLzUuMCAoV2luZG93cyBOVCAxMC4wOyBXaW42NDsgeDY0KSBBcHBsZVdlYktpdFwvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lXC8xMDYuMC4wLjAgU2FmYXJpXC81MzcuMzYifSwiY2xpZW50X2lkIjoiUlRLMDMwIiwibmJmIjoxNjY2MzMyOTI2LCJzY29wZSI6ImJpcnRoZGF0ZT9vaWQ9MTAwMDU0ODM0NSBtb2JpbGU_b2lkPTEwMDA1NDgzNDUgZ2VuZGVyP29pZD0xMDAwNTQ4MzQ1IGNvbnRhY3RzP29pZD0xMDAwNTQ4MzQ1IG9wZW5pZCBmdWxsbmFtZT9vaWQ9MTAwMDU0ODM0NSBpbm4_b2lkPTEwMDA1NDgzNDUgZW1haWw_b2lkPTEwMDA1NDgzNDUgYmlydGhwbGFjZT9vaWQ9MTAwMDU0ODM0NSBpZF9kb2M_b2lkPTEwMDA1NDgzNDUgc25pbHM_b2lkPTEwMDA1NDgzNDUiLCJhdXRoX3RpbWUiOjE2NjYzMzI5MjYsInVybjplc2lhOnNpZCI6ImUxMWQxZjk3LWI5MDYtNDk4OC1hMGRhLWVhOTk0YWNhOWQ2ZCIsInNzb19zZWdtZW50IjoiIiwiZXhwIjoxNjY2MzMzMTY2LCJpYXQiOjE2NjYzMzI5MjZ9.NZ3_3ryZqpFIDxXsqWSsiAfI_GLwTX91jUrbobCd-84hMXNyTs6-dukRQSJ9eHKis8E41yz1Fi39cSWhJueKYQ"
        self.redirectUri = "https://devsim.ed.rt.ru/api/v1/esia/convergent/callback"
        self.state = str(uuid.uuid4())

    def esia_code_check(self) -> 'GUAuthorization':

        self.state = self.task_repository.create_esia_state(self.base_api.test_context.get_param("task_id"))

        url_esia_code = f"{urls.BASE_URL_DEV}/edogovor/v1/esia/check"

        params = {
            "state": self.state,
            "code": self.code,
            "redirectUri": self.redirectUri
        }

        response = requests.get(
            url=url_esia_code,
            params=params,
            headers=Data.headers1,
            verify=False
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("success") is True
        return self

    def esia_code_sim(self) -> 'GUAuthorization':

        url_esia_code = f"{urls.BASE_URL_DEV}/edogovor/v1/esia/sim"

        params = {
            "state": self.state,
            "code": self.code,
            "redirectUri": self.redirectUri
        }

        def _send_request() -> Response:
            return requests.post(
                url=url_esia_code,
                params=params,
                headers=Data.headers1,
                verify=False
            )

        def _handle_response(response: Response) -> Optional[str]:
            response_json = response.json()

            if response.status_code == HTTPStatus.OK:
                task_id = response_json["taskId"]
                logger.info(f"Task sim_v2 created successfully with taskId: {task_id}")
                return task_id

            elif response.status_code == HTTPStatus.BAD_REQUEST and response_json["error"]["taskId"] is not None:
                cancel_task_id = response_json["error"]["taskId"]
                cancel_response = Cancel.cancel(cancel_task_id)

                if cancel_response.status_code != HTTPStatus.OK:
                    error_msg = "Failed to cancel sim_v2 task"
                    logger.error(f"{error_msg}. Response: {cancel_response}")
                    raise RuntimeError(error_msg)

                return None

            else:
                error_msg = "Failed to create sim_v2 task"
                logger.error(f"{error_msg}. Response: {response}")
                raise RuntimeError(error_msg)

        try:
            task_id = _handle_response(_send_request())

            if task_id is None:
                task_id = _handle_response(_send_request())

            self.base_api.test_context.set_param("task_id", task_id)
            logger.info(f"Task sim_v2 created successfully with taskId: {task_id}")

        except requests.RequestException as e:
            logger.error(f"Network error during ESIA authorization and creating task sim_v2: {str(e)}")
            raise

        except Exception as e:
            logger.error(f"Unexpected error during ESIA authorization and creating task sim_v2: {str(e)}")
            raise

        return self

    def move(self) -> 'GUAuthorization':
        url_move = f"{urls.BASE_URL_DEV}/edogovor/v1/task/{self.base_api.test_context.get_param("task_id")}/step/next"

        params = {
            "from": self.base_api.test_context.get_param("current_view"),
        }

        response = requests.post(
            url=url_move,
            params=params,
            headers=Data.headers1,
            verify=False
        )

        assert response.status_code == HTTPStatus.OK
        assert response.json().get("success") is True

        return self

    def step(self) -> dict:
        return self.base_api.step()

    def get_token(self) -> 'GUAuthorization':
        #
        # params = {
        #     "state": self.state,
        #     "code": self.code,
        #     "redirectUri": self.redirectUri
        # }
        #
        # response = self.base_api.get(
        #     path="esia/sim/login/callback",
        #     params=params,
        #     allow_redirects=False
        # )

        params = {
            "oid": self.base_api.test_context.get_param("identification_value"),
            "taskId": self.base_api.test_context.get_param("task_id")
        }

        response = self.base_api.get(
            path="token",
            params=params,
            allow_redirects=False
        )


        execution_time = response.elapsed.total_seconds()
        logger.info(f"GET TOKEN FROM FRONT BACK execution_time: {execution_time}")

        # if response.status_code in (301, 302, 307, 308):
            # location = response.headers.get("Location")
            # if location:
            #     parsed_url = urlparse(location)
            #     query_params = parse_qs(parsed_url.query)
            #     token = query_params.get('token', [None])[0]

        if response.status_code == 200:
            token = response.json().get("token")
            if token:
                self.base_api.session.headers.update({"Authorization": f"Bearer {token}"})
                logger.debug(f"Token {token} updated successfully")
            else:
                logger.debug("Error: Token didn't find in content")

        else:
            logger.debug(f"Error:  expected status 100, but status {response.status_code}")
            logger.debug(response.text)

        return self
