import urls
from data import MultipartFormData
from data import Data
import requests
from requests import Response
import pytest
import helper


class Update:

    @staticmethod
    def update(task_id: str, payload) -> Response:
        url = f"{urls.BASE_URL_DEV}{urls.CREATE_TASK}/{task_id}/data"
        headers = Data.headers2
        print(f"Update payload: {payload}")
        response = requests.post(
            url=url,
            headers=headers,
            json=payload,
            verify=False,
            timeout=10
        )
        print(f"Update {response}")
        response.raise_for_status()
        return response
