from http import HTTPStatus

from common_api.base_api import BaseAPI


class OfferPage:

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def get_consent(self) -> 'OfferPage':
        params = {
            "fields[]": [
                "consentToUseSubscriberData"
            ]
        }
        response = self.base_api.get(
            path="contract",
            params=params
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents", {})

        return self

    def settings(self) -> 'OfferPage':
        response = self.base_api.get(
            "contract/settings",
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("contents", {}).get("success") is True

        return self

    def next(self) -> 'OfferPage':
        payload = {"from": self.base_api.test_context.get_param("current_view")}
        response = self.base_api.post(
            f"contract/{self.base_api.path}/offer/next",
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"

        return self

    def next_consent(self) -> 'OfferPage':
        payload = {
            "data": {"consentToUseSubscriberData": True},
            "from": self.base_api.test_context.get_param("current_view")
        }
        response = self.base_api.post(
            f"contract/{self.base_api.path}/offer/next",
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"

        return self

    def next_consent_renewal(self) -> 'OfferPage':
        payload = {
            "data": {"consentToUseSubscriberData": True},
            "from": self.base_api.test_context.get_param("current_view")
        }
        response = self.base_api.post(
            f"contract/{self.base_api.path}/renewal/offer/next",
            payload=payload
        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"

        return self

    def step(self) -> dict:
        return self.base_api.step()
