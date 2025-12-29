import urls
from data import MultipartFormData
from data import Data
from requests import Request, Response
import requests
import pytest
import helper


class Cancel:
    @staticmethod
    def cancel(task_id: str, reason: str = None) -> Response:
            url = f"{urls.BASE_URL_DEV}{urls.EDOGOVOR}task/{task_id}/cancel"
            reason = 'CANCELED'
            params = {"reason": f"{reason}"}
            response_cancel = requests.post(url,
                                            headers=Data.headers1,
                                            params=params,
                                            verify=False)
            print(response_cancel)
            response_cancel.raise_for_status()
            return response_cancel
