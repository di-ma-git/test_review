import time
from datetime import datetime
from http import HTTPStatus
from typing import List, Any

from common_api.camunda_api import CamundaAPI
from context import TestContext
from logger import logger


class CamundaChecker:

    def __init__(self, context: TestContext):
        self.context = context

    def check_history_activities(self, check_sequence: bool = True) -> bool:
        response = CamundaAPI.get_history_new(self.context.get_param("instance_id"))
        logger.debug(f"Camunda get history response: {response.text}")
        assert response.status_code == HTTPStatus.OK
        activities = response.json()
        sorted_activities = sorted(
            activities,
            key=lambda x: datetime.strptime(x["startTime"], "%Y-%m-%dT%H:%M:%S.%f%z")
        )
        actual_activities = [activity.get("activityId") for activity in sorted_activities]
        key_path_activities = list(self.context.get_param("camunda_path"))

        if check_sequence:
            assert is_subsequence(key_path_activities,
                                  actual_activities) is True, f"Actual token path doesn't match expected path"
        else:
            assert is_subset(key_path_activities,
                             actual_activities) is True, f"Actual token path doesn't match expected path"

        return True

    def check_single_activity(self, activity_id: str) -> bool:
        result_activity_id = CamundaAPI.get_activity_by_instance_id(self.context.get_param("instance_id"))
        return activity_id == result_activity_id


def is_subsequence(subsequence: List[any], sequence: List[any]) -> bool:
    seq_it = iter(sequence)

    logger.debug(f"Initial sequence: {sequence}")

    for i, item in enumerate(subsequence):
        # time.sleep(0.1)
        if not any(item == remaining for remaining in seq_it):
            logger.debug(f"Element '{item}' (position {i + 1}) not found in remaining {sequence}")
            return False
    return True


def is_subsequence2(subsequence: List[Any], sequence: List[Any]) -> bool:
    if not subsequence:
        return True

    seq_iter = iter(sequence)

    try:
        for expected_item in subsequence:
            for actual_item in seq_iter:
                if actual_item == expected_item:
                    break
            else:
                logger.debug(f"Element '{expected_item}' not found in sequence")
                return False
        return True
    except Exception as e:
        logger.error(f"Error checking subsequence: {e}")
        return False

def is_subset(subset: List[any], superset: List[any]) -> bool:
    if not subset:
        return False

    s = set(superset)
    for elem in subset:
        if elem not in s:
            logger.debug(f"Element {elem} not found in superset {s}")
            return False

    return True
