from dataclasses import dataclass
from typing import Optional, List

import allure
import pytest

from common_api.search import SearchParams


@dataclass
class TaskTypeSource:
    type: str
    source: str
    provider: Optional[str] = None


class TestSearchV8Positive:
    TASK_TYPE_SOURCES = [TaskTypeSource(type='CONTRACT', source='CRM_VOLGA_V2'),
                         TaskTypeSource(type='CONTRACT_EFD', source='CRM_SOUTH_V3')]
    IN_PARAMS = [
        {"identificationValue": True},
        {"taskId": True},
        {"taskId": True, "rd": True},
        {"order": True, "rd": True},
        {"domain": True, "identificationValue": True, "status": ['ACTIVE', 'GENERATE', 'SIGNED']},
        {"domain": True, "identificationValue": True, "rd": True, "source": True},
        {"domain": True, "taskId": True}
    ]
    OUT_PARAMS = [
        ['taskId'],
        ['installerCode'],
        ['identificationValue'],
        ['taskId', 'status', 'reason', 'type', 'source', 'installerCode'],
        ['domain'],
        ['installationAddress'],
        ['identificationValue', 'taskId', 'status', 'reason', 'type', 'source', 'branch', 'installerCode', 'equipment',
         'installationAddress', 'transfer', 'domain'],
        ['identificationValue', 'taskId', 'status', 'reason', 'type', 'branch', 'installerCode', 'equipment',
         'installationAddress', 'transfer', 'domain'],
    ]

    @allure.title("{task_type_source.type}:{task_type_source.source}")
    @pytest.mark.parametrize('out_params', OUT_PARAMS, ids=lambda out: f"out_params: {out}")
    @pytest.mark.parametrize('in_params', IN_PARAMS, ids=lambda in_params: f"in_params: {in_params}")
    @pytest.mark.parametrize('task_type_source', TASK_TYPE_SOURCES, ids=lambda tc: f"{tc.type}:{tc.source}")
    def test_search_v8_installer_code_by_identification_value(self, process_checker,
                                                              test_context,
                                                              search_v8_client,
                                                              in_params,
                                                              out_params,
                                                              create_task):

        # TODO добавить проверку поиска mainTaskId для CONTRACT_SIM_SELF
        # Given
        params = self._build_in_params(in_params, test_context)
        params.out = out_params

        # When
        response = search_v8_client.search(params)
        data = response.json()

        # Then
        assert response.status_code == 200
        assert data['success'] is True
        assert len(data['searchResults']) > 0
        requested_fields = params.out
        first_result = data['searchResults'][0]
        process_checker.check_search_first_results(first_result, requested_fields)

    def _build_in_params(self, in_params, test_context):
        search_params = SearchParams()
        data = test_context.get_param('data').get('data')

        for param_name, param_value in in_params.items():

            if param_name == 'identificationValue':
                search_params.identification_value = data.get('identificationValue')

            elif param_name == 'taskId':
                search_params.task_id = test_context.get_param('task_id')

            elif param_name == 'account':
                search_params.account = data['content']['contract'].get('account')

            elif param_name == 'order':
                search_params.order = data['content']['wfm'].get('order')

            elif param_name == 'rd':
                source = data.get('source')
                if source:
                    rd = self._build_rd(source)
                    search_params.rd = rd

            elif param_name == 'status':
                if isinstance(param_value, list):
                    search_params.status = param_value

            elif param_name == 'type':
                if isinstance(param_value, list):
                    search_params.type = param_value
                else:
                    search_params.type = list(data.get('type'))

            elif param_name == 'source':
                if isinstance(param_value, list):
                    search_params.source = param_value
                else:
                    search_params.source = [data.get('source')]

            elif param_name == 'domain':
                search_params.domain = test_context.get_param('domain')

        return search_params

    def _build_rd(self, source) -> List[str]:
        source_without_version = source.rsplit("_", 1)[0]

        mapping = {
            "CRM_VOLGA": ["volga"],
            "CRM_SOUTH": ["south"],
            "CRM_SIBERIA": ["siberia"],
            "CRM_NORTH_WEST": ["north-west"],
            "CRM_URAL": ["ural"],
            "CRM_FAR_EAST": ["far-east"],
            "CRM_CENTER": ["center"],
            "CRM_MOSCOW": ["moscow"],
        }

        return mapping.get(source_without_version, [])
