from typing import Any, List


class TestContext:

    def __init__(self):
        self._test_params = {}

    def set_param(self, key: str, value: Any):
        self._test_params[key] = value

    def append_param(self, key: str, value: Any):

        if key not in self._test_params:
            self._test_params[key] = []
        elif not isinstance(self._test_params[key], list):
            existing_value = self._test_params[key]
            self._test_params[key] = [existing_value, value]
            return

        self._test_params[key].append(value)

    def get_param(self, key: str, default: Any = None) -> Any:
        return self._test_params.get(key, default)

    def get_list(self, key: str) -> List:
        value = self.get_param(key)
        if value is None:
            return []
        if isinstance(value, list):
            return value

        return [value]

    def clear(self):
        self._test_params.clear()
