import pytest
from logger import logger


@pytest.fixture(scope="function")
def info_fam_conv_mono_mvno(bis_repository):
    bis_repository.set_info_fam_conv(0, 0, 0, 0)
    logger.info(f"info_fam_conv set to mono mvno response")
    yield

    try:
        bis_repository.set_info_fam_conv(0, 1, 1, 1)
        logger.info(f"info_fam_conv set to default response")

    except Exception as e:
        logger.error(f"Failed to restore default response: {e}")
        raise
