import json
import random
from http import HTTPStatus

from common_api.base_api import BaseAPI
from logger import logger


class MvnoPage:
    _response: dict
    DEFAULT_SIM_ICCID = "89701203269004500032"

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def get_msisdn_iccid(self) -> 'MvnoPage':
        params = {
            "fields[]": [
                "msisdn",
                "simIccid"
            ]
        }

        response = self.base_api.get(
            path="contract",
            params=params
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents")
        self._response = response.json()

        return self

    def next(self) -> 'MvnoPage':
        contents = self._response.get("contents", {})

        msisdn = contents.get("msisdn", {}).get("value")
        if msisdn is None:
            msisdn = f"9{random.randint(0, 999_999_999):09}"
        logger.info(f"Using MSISDN: {msisdn}")
        self.base_api.test_context.set_param("msisdn", msisdn)

        simIccid = contents.get("simIccid", {}).get("value")
        if simIccid is None:
            simIccid = self.DEFAULT_SIM_ICCID
        logger.info(f"Using SIM ICCID: {simIccid}")

        payload = {
            "data": {
                "msisdn": msisdn,
                "simIccid": simIccid
            },
            "from": self.base_api.test_context.get_param("current_view")
        }
        payload_str = json.dumps(payload, ensure_ascii=False)
        response = self.base_api.post(
            f"contract/{self.base_api.path}/msisdn-iccid/next",
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"

        return self

    def step(self):
        return self.base_api.step()
