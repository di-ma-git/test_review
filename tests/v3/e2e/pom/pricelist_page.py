from http import HTTPStatus

from common_api.base_api import BaseAPI


class PricelistPage:
    _response: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api
        self.type = None

    def get_payment(self) -> 'PricelistPage':
        path = f"contract/payment"
        response = self.base_api.get(
            path=path
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents")

        return self

    def get_price_list(self) -> 'PricelistPage':
        self.type = self.base_api.test_context.get_param("type")
        if self.type == 'RENEWAL':
            path = f"contract/{self.base_api.path}/renewal-efd/price-list"
        else:
            path = f"contract/{self.base_api.path}/price-list"

        response = self.base_api.get(
            path=path
        )
        assert response.status_code == HTTPStatus.OK
        self._response = response.json()
        assert self._response.get("contents").get("priceList")

        return self

    def next(self) -> 'PricelistPage':
        if self.type == 'RENEWAL':
            path = f"contract/{self.base_api.path}/renewal-efd/price-list/next"
        else:
            path = f"contract/{self.base_api.path}/price-list/next"
        payload = {
            "from": self.base_api.test_context.get_param("current_view")
        }
        response = self.base_api.post(
            path=path,
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"
        return self

    def step(self):
        return self.base_api.step()
