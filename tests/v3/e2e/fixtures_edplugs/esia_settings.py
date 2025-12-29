import pytest

from logger import logger
from tests.v3.e2e.api.ed_plug_api import EdPlugApiClient


@pytest.fixture(scope="function")
def reload_ed_plug():
    return EdPlugApiClient()


@pytest.fixture(scope="function")
def esia_person_black_list(source_branch_value, edplugs_repository, reload_ed_plug):
    esia_json = {
        "Person": {
            "stateFacts": [
                "EntityRoot"
            ],
            "firstName": "МУРАТ",
            "lastName": "ДЕУНЕЖЕВ",
            "middleName": "РУСЛАНОВИЧ",
            "birthDate": "25.09.1988",
            "birthPlace": "Республика Адыгея Краснодарский край г.Майкоп",
            "gender": "M",
            "trusted": True,
            "citizenship": "RUS",
            "snils": "114-041-652 99",
            "inn": "525820271600",
            "updatedOn": 1695929397,
            "rfgUOperatorCheck": False,
            "status": "REGISTERED",
            "verifying": False,
            "rIdDoc": 144407036,
            "containsUpCfmCode": False,
            "eTag": "9C2C4440040BA69C7AE4C3F43411C2B065FBD320"
        },
        "Document": {
            "stateFacts": [
                "EntityRoot"
            ],
            "id": 144407036,
            "type": "RF_PASSPORT",
            "vrfStu": "VERIFIED",
            "series": "8308",
            "number": "920110",
            "issueDate": "06.11.2008",
            "issueId": "520003",
            "issuedBy": "2 ТП УФМС РОССИИ ПО КАБАРДИНО-БАЛКАРСКОЙ РЕСПУБЛИКЕ В ЛЕСКЕНСКОМ РАЙОНЕ",
            "eTag": "1175BEFAF2EA982ECCA8E4DB6E3ABAEAD355EA13"
        },
        "PRG_Address": {
            "stateFacts": [
                "Identifiable"
            ],
            "id": 170593353,
            "type": "PRG",
            "addressStr": "г Санкт-Петербург, г Красное Село, Krasnogorodskaya",
            "fiasCode": "bdcaa4f5-b33d-4aae-b573-c319210ccd48",
            "additionArea": "г Санкт-Петербург",
            "countryId": "RUS",
            "area": "г Красное Село",
            "frame": "60",
            "zipCode": "198301",
            "settlement": "ул Красногородская",
            "building": "1",
            "house": "13",
            "street": "11",
            "eTag": "10EB961F6E16EE4E9E0F8C0CAA1A717C12D90720"
        },
        "PLV_Address": {
            "stateFacts": [
                "Identifiable"
            ],
            "id": 145005,
            "type": "PLV",
            "countryId": "RUS",
            "addressStr": "Нижегородская область, г Нижний Новгород, ул Белинского 15, кв 20",
            "fiasCode": "d0073309-43f4-48b1-a9f8-4b523dad1607",
            "zipCode": "603105",
            "region": "Нижегородский",
            "city": "Нижний Новгород",
            "street": "Белинского",
            "house": "15",
            "flat": "20",
            "eTag": "188136571D4170C10B13A84390438C1926441F36"
        },
        "EML_Contact": {
            "stateFacts": [
                "Identifiable"
            ],
            "id": 201916295,
            "type": "EML",
            "vrfStu": "VERIFIED",
            "value": "fed@rt.ru",
            "otpCodeLength": 4,
            "vkSafetyEmail": False,
            "eTag": "D47C34E49849BF93D16349CED08CDD372640994F"
        },
        "MBT_Contact": {
            "stateFacts": [
                "Identifiable"
            ],
            "id": 201916294,
            "type": "MBT",
            "vrfStu": "VERIFIED",
            "value": "+7(952)7820408",
            "otpCodeLength": 4,
            "vkSafetyEmail": None,
            "eTag": "25A2564EEB801A5A832326DE8BCCDFB89B8CE48C"
        },
        "Return_Address": [
            "PLV_Address",
            "PRG_Address"
        ],
        "Return_Contacts": [
            "EML_Contact",
            "MBT_Contact"
        ]
    }

    edplugs_repository.set_plug_response("tb_esia_settings", "esiaJson", esia_json)
    reload_ed_plug.reload()

    yield

    try:
        edplugs_repository.set_default_response("tb_esia_settings", "esiaJson")
        reload_ed_plug.reload()
    except Exception as e:
        logger.error(f"Failed to restore default response: {e}")
        raise
