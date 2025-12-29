from http import HTTPStatus

from requests import Session, Response
from common_api.base_api import BaseAPI
from context import TestContext


class DocumentAttorneyPage:
    _response1: dict
    _response2: dict

    def __init__(self, base_api: BaseAPI):
        self.base_api = base_api

    def get_consent_to_use_confidant_data(self) -> 'DocumentAttorneyPage':
        params = {"fields[]": ["consentToUseConfidantData"]}
        response = self.base_api.get(
            "contract",
            params
        )
        assert response.status_code == HTTPStatus.OK
        self._response1 = response.json()
        assert self._response1.get("contents", {}).get("consentToUseConfidantData")

        return self

    def get_attorney(self) -> 'DocumentAttorneyPage':
        response = self.base_api.get(
            "contract/uniform/document-addon"
        )
        assert response.status_code == HTTPStatus.OK
        self._response2 = response.json()
        assert self._response2.get("contents", {}).get("attorney")
        assert self._response2.get("contents", {}).get("document")

        return self

    def next(self) -> 'DocumentAttorneyPage':
        contents1 = self._response1.get("contents")
        contents2 = self._response2.get("contents")
        payload = {
            "data": {
                "attorney": {
                    "type": contents2.get("attorney", {}).get("type"),
                    "affiliation": contents2.get("attorney", {}).get("affiliation"),
                    "fullName": contents2.get("attorney", {}).get("fullName"),
                    "series": contents2.get("attorney", {}).get("series"),
                    "number": contents2.get("attorney", {}).get("number"),
                    "departmentCode": contents2.get("attorney", {}).get("departmentCode"),
                    "placeOfIssue": contents2.get("attorney", {}).get("placeOfIssue"),
                    "dateOfIssue": contents2.get("attorney", {}).get("dateOfIssue"),
                    "expirationDate": contents2.get("attorney", {}).get("expirationDate"),
                    "dateOfBirth": contents2.get("attorney", {}).get("dateOfBirth"),
                    "placeOfBirth": contents2.get("attorney", {}).get("placeOfBirth"),
                    "readOnly": contents2.get("attorney", {}).get("readOnly")
                },
                "document": {
                    "type": contents2.get("document", {}).get("type"),
                    "affiliation": contents2.get("document", {}).get("affiliation"),
                    "fullName": contents2.get("document", {}).get("fullName"),
                    "series": contents2.get("document", {}).get("series"),
                    "number": contents2.get("document", {}).get("number"),
                    "departmentCode": contents2.get("document", {}).get("departmentCode"),
                    "placeOfIssue": contents2.get("document", {}).get("placeOfIssue"),
                    "dateOfIssue": contents2.get("document", {}).get("dateOfIssue"),
                    "expirationDate": contents2.get("document", {}).get("expirationDate"),
                    "dateOfBirth": contents2.get("document", {}).get("dateOfBirth"),
                    "placeOfBirth": contents2.get("document", {}).get("placeOfBirth"),
                    "readOnly": contents2.get("document", {}).get("readOnly"),
                },
                "consentToUseConfidantData": True
            },
            "from": self.base_api.test_context.get_param("current_view")
        }

        response = self.base_api.post(
            "contract/uniform/document-addon/next",
            payload=payload

        )
        assert response.status_code == HTTPStatus.OK
        assert response.json().get("status") == "success"
        return self

    def step(self):
        return self.base_api.step()
