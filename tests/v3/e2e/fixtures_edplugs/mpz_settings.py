import pytest
from logger import logger
from tests.v3.e2e.api.ed_plug_api import EdPlugApiClient

@pytest.fixture(scope="function")
def reload_ed_plug():
    return EdPlugApiClient()

@pytest.fixture(scope="function")
def get_ref_mvno(source_branch_value, edplugs_repository, reload_ed_plug):
    # tb_eissd_region_ref
    test_response_south = {
        "itemList": [
            {
                "mobileRegionId": 64,
                "regionId": "61",
                "phoneNum": 79056342181,
                "phoneAlias": None,
                "phoneColorId": 9101,
                "simImsi": "250204591450003",
                "simIccid": "89701203269004500032",
                "mobileTariffId": 276605,
                "subService": 0,
                "orgId": 2042577,
                "r12Num": None
            }
        ],
        "resultCode": 0,
        "resultComment": ""}

    test_response_north_west = {
        "itemList": [
            {
                "mobileRegionId": 39,
                "regionId": "11",
                "phoneNum": 79056342181,
                "phoneAlias": None,
                "phoneColorId": 9101,
                "simImsi": "250204591450003",
                "simIccid": "89701203269004500032",
                "mobileTariffId": 276605,
                "subService": 0,
                "orgId": 2042577,
                "r12Num": None
            }
        ],
        "resultCode": 0,
        "resultComment": ""}

    test_response_ural = {
        "itemList": [
            {
                "mobileRegionId": 1,
                "regionId": "66",
                "phoneNum": 79056342181,
                "phoneAlias": None,
                "phoneColorId": 9101,
                "simImsi": "250204591450003",
                "simIccid": "89701203269004500032",
                "mobileTariffId": 276605,
                "subService": 0,
                "orgId": 2042577,
                "r12Num": None
            }
        ],
        "resultCode": 0,
        "resultComment": ""}

    match source_branch_value[1]:
        case "10":
            edplugs_repository.set_plug_response(
                "tb_mpz_settings", "getRefMvno",
                test_response_south
            )
            reload_ed_plug.reload()
        case "56":
            edplugs_repository.set_plug_response(
                "tb_mpz_settings", "getRefMvno",
                test_response_north_west
            )
            reload_ed_plug.reload()
        case "38":
            edplugs_repository.set_plug_response(
                "tb_mpz_settings", "getRefMvno",
                test_response_ural
            )
            reload_ed_plug.reload()

    yield

    try:
        edplugs_repository.set_default_response("tb_mpz_settings", "getRefMvno")
        reload_ed_plug.reload()
    except Exception as e:
        logger.error(f"Failed to restore default response: {e}")
        raise
