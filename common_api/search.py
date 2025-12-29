from dataclasses import dataclass
from typing import Optional, List, Dict, Any

import requests
from requests import Response

import urls
from data import Data

@dataclass
class OutParams:
    identificationValue: Optional[str] = None
    taskId: Optional[str] = None
    status: Optional[str] = None
    reason: Optional[str] = None
    type: Optional[str] = None
    source: Optional[str] = None
    branch: Optional[str] = None
    installerCode: Optional[str] = None
    equipment: Optional[Dict] = None
    installationAddress: Optional[Dict] = None
    transfer: Optional[Dict] = None
    domain: Optional[str] = None

@dataclass
class SearchParams:
    identification_value: Optional[str] = None
    task_id: Optional[str] = None
    account: Optional[str] = None
    order: Optional[str] = None
    type: Optional[List[str]] = None
    status: Optional[List[str]] = None
    reason: Optional[List[str]] = None
    source: Optional[List[str]] = None
    rd: Optional[List[str]] = None
    domain: Optional[str] = None
    out: Optional[List[str]] = None




class SearchV8Client:

    def __init__(self):
        self.url = f"{urls.BASE_URL_DEV}{urls.SEARCH_V8}"
        self.headers = Data.headers1

    def search(self, params: SearchParams) -> Response:
        payload = self._build_payload(params)
        print(f"Request params: {payload}")
        response = requests.post(
            url=self.url,
            headers=self.headers,
            json=payload

        )
        print(f"Search response: {response.text}")
        return response

    def _build_payload(self, params: SearchParams) -> Dict[str, Any]:
        payload = {}

        if params.identification_value:
            payload["identificationValue"] = params.identification_value
        elif params.task_id:
            payload["taskId"] = params.task_id
        elif params.account:
            payload["account"] = params.account
        elif params.order:
            payload["order"] = params.order

        if params.type:
            payload["type"] = params.type
        if params.status:
            payload["status"] = params.status
        if params.reason:
            payload["reason"] = params.reason
        if params.source:
            payload["source"] = params.source
        if params.rd:
            payload["rd"] = params.rd
        if params.domain:
            payload["domain"] = params.domain

        if params.out:
            payload["out"] = params.out
        else:
            payload["out"] = [
                "identificationValue",
                "taskId",
                "status",
                "reason",
                "type",
                "source",
                "branch",
                "installerCode",
                "equipment",
                "installationAddress",
                "transfer",
                "domain"
            ]

        return payload

# Метод POST /edogovor/v8/task/search

# Условно обязательные входные параметры - группа параметров, один из которых обязательно должен присутствовать в вызове (информация) Каждый из параметров содержит одно значение.
# identificationValue - Значение параметра идентификации. В конкретном случае телефона - можем найти несколько задач
# taskId - идентификатор задачи из tb_tasks  - уникальный - 1 задача
# account - номер лицевого счёта
# order - номер наряда WFM - уникальный?
# Необязательные входные параметры - группа параметров, которые служат дополнительным фильтром к первоначальной выборке по Условно обязательным параметрам. (информация) Каждый из параметров является массивом соответствующих значений.
# type - тип задачи/БП.
# status - статус задачи. Значение из tb_tasks
# reason - причина завершения процесса ЭД. Значение из tb_tasks.
# source - источник БП.
# rd - значение из справочника региональных дирекций, для дальнейшего маппинга на значения в Edogovor
# domain - домен с которого пришел запрос (не массив)

# Выходные (ожидаемые) параметры (возможные параметры в out-параметре запроса на поиск) - массив перечисленных через запятую параметров, значения которых ожидает получить вызывающая система при передачи условий поиска.
# identificationValue - Значение параметра идентификации. В конкретном случае телефона
# taskId - идентификатор задачи из tb_tasks
# status - статус задачи. Значение из tb_tasks
# reason - причина завершения процесса ЭД. Значение из tb_tasks.
# type - тип задачи/БП. Значение из структуры data
# source - источник БП. Значение из структуры data
# branch - филиал в системе ЭД. Значение из структуры data
# installerCode - код подтверждения инсталлятора
# equipment - структура оборудования из data
# installationAddress - cтруктура адреса установки оборудования из data
# transfer - структура объекта data.content.transfer
# domain - домен (не массив)
