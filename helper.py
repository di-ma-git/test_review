import copy

import random
import uuid


class ChangeTestDataHelper:
    @staticmethod
    def modify_payload_body(body, source_value, type_task, **kwargs):
        use_black_list = kwargs.get('use_black_list', False)
        clean_email = kwargs.get('clean_email', False)

        if use_black_list:
            body_new = copy.deepcopy(body)
            body_new = ChangeTestDataHelper._black_list(body_new)
        else:
            body_new = copy.deepcopy(body)
        body_new["data"]["key"] = str(random.randint(1000, 1000000))
        body_new["data"]["identificationValue"] = "9" + str(random.randint(100000000, 999999999))
        body_new["data"]["source"] = source_value
        body_new["data"]["type"] = type_task
        body_new["data"]["branch"] = random_branch_by_source(source_value)
        if type_task != "RENEWAL":
            body_new["data"]["content"]["wfm"]["order"] = str(random.randint(100000, 9999999999))
        if clean_email:
            body_new["data"]["content"]["client"]["email"] = ''

        return body_new

    @staticmethod
    def modify_payload_body_convergent(body, source_value_branch, type_task, **kwargs):
        use_black_list = kwargs.get('use_black_list', False)
        clean_email = kwargs.get('clean_email', False)
        main_task_id = kwargs.get('main_task_id', None)
        if use_black_list:
            body_new = copy.deepcopy(body)
            body_new = ChangeTestDataHelper._black_list(body_new)
        else:
            body_new = copy.deepcopy(body)

        body_new["data"]["key"] = str(random.randint(1000, 1000000))
        body_new["data"]["identificationValue"] = "9" + str(random.randint(100000000, 999999999))
        body_new["data"]["source"] = source_value_branch[0]
        body_new["data"]["type"] = type_task
        body_new["data"]["branch"] = source_value_branch[1]
        if main_task_id:
            body_new["data"]["mainTaskId"] = main_task_id
            body_new["data"]["content"]["contract"]["account"] = None
            body_new["data"]["content"]["contract"]["paymentMethod"] = None
            body_new["data"]["content"]["payment"] = None
        if clean_email:
            body_new["data"]["content"]["client"]["email"] = ''

        return body_new

    @staticmethod
    def modify_payload_body_sim_self(body):
        body_new = body.copy()

        body_new["data"]["key"] = str(random.randint(1000, 1000000))

        return body_new

    @staticmethod
    def modify_payload_fvno(body, source_value, type_task, provider_value):
        body_new = body.copy()
        body_new["data"]["key"] = str(random.randint(1000, 1000000))
        body_new["data"]["identificationValue"] = "9" + str(random.randint(100000000, 999999999))
        body_new["data"]["source"] = source_value
        body_new["data"]["type"] = type_task
        body_new["data"]["provider"] = provider_value
        body_new["data"]["branch"] = random_branch_by_source(source_value)

        return body_new
    @staticmethod
    def modify_payload_body_wrapper_v2(body, source_value, type_task):
        body_new = body.copy()

        body_new["data"]["key"] = str(random.randint(1000, 1000000))
        body_new["data"]["identificationValue"] = "9" + str(random.randint(100000000, 999999999))
        body_new["data"]["source"] = source_value
        body_new["data"]["type"] = type_task
        body_new["data"]["branch"] = random_branch_by_source(source_value)

        return body_new
    @staticmethod
    def modify_payload_body_file_info(file_info, file_type):
        file_info_new = file_info.copy()
        for item in file_info_new["fileInfo"]["info"]:
            item["fileType"] = file_type
        for item in file_info_new["fileInfo"]["info"]:
            item["idMrf"] = str(uuid.uuid4())

        return file_info_new

    @staticmethod
    def modify_payload_body_for_client_validation(body, source_value, type_task, field, value):
        body_new = body.copy()
        body_new["data"]["key"] = str(random.randint(1000, 1000000))
        body_new["data"]["source"] = source_value
        body_new["data"]["type"] = type_task
        body_new["data"]["content"]["client"][field] = value

        return body_new

    @staticmethod
    def modify_payload_body_for_validation(body: dict, source_value: str, type_task: str, path_value: dict) -> dict:
        body_new = copy.deepcopy(body)
        body_new["data"]["key"] = str(random.randint(1000, 1000000))
        body_new["data"]["source"] = source_value
        body_new["data"]["type"] = type_task
        body_new["data"]["identificationValue"] = "9" + str(random.randint(100000000, 999999999))
        for field_path, value in path_value.items():
            keys = field_path.split(".")
            current = body_new["data"]

            for key in keys[1:-1]:
                if key not in current:
                    current[key] = {}
                current = current[key]

            if value == "отсутствует":
                if keys[-1] in current:
                    del current[keys[-1]]
            else:
                current[keys[-1]] = value

            return body_new
    @staticmethod
    def _black_list(body):
        body["data"]["content"]["client"]["name"] = "МУРАТ"
        body["data"]["content"]["client"]["surname"] = "ДЕУНЕЖЕВ"
        body["data"]["content"]["client"]["middleName"] = "РУСЛАНОВИЧ"
        body["data"]["content"]["documents"][0]["series"] = "8308"
        body["data"]["content"]["documents"][0]["number"] = "920110"
        body["data"]["content"]["documents"][0]["placeOfIssue"] = "2 ТП УФМС РОССИИ ПО КАБАРДИНО-БАЛКАРСКОЙ РЕСПУБЛИКЕ В ЛЕСКЕНСКОМ РАЙОНЕ"
        body["data"]["content"]["documents"][0]["dateOfIssue"] = "06.04.2015"
        body["data"]["content"]["documents"][0]["placeOfBirth"] = "25.09.1988"

        return body


def random_branch_by_source(source_value: str) -> int:
    volga_values = [78, 79, 80, 81, 77, 76, 75, 74, 73, 72, 85, 70, 71]
    south_values = [10, 11, 12, 133, 2, 3, 4, 5, 6, 7, 8, 9]
    siberia_values = [47, 48, 49, 46, 45, 44, 43, 42, 41, 50, 40]
    north_west_values = [52, 53, 54, 55, 84, 57, 58, 59, 60, 56]
    ural_values = [33, 32, 38, 37, 36, 35, 34]
    far_east_values = [63, 62, 1110, 64, 67, 66, 65, 68]
    moscow_values = [82]
    center_values = [16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 15, 14]
    fed_values = [None]
    default_values = [10]

    source_without_version = source_value.rsplit("_", 1)[0]

    match source_without_version:
        case "CRM_VOLGA":
            return random.choice(volga_values)
        case "CRM_SOUTH":
            return random.choice(south_values)
        case "CRM_SIBERIA":
            return random.choice(siberia_values)
        case "CRM_NORTH_WEST":
            return random.choice(north_west_values)
        case "CRM_URAL":
            return random.choice(ural_values)
        case "CRM_FAR_EAST":
            return random.choice(far_east_values)
        case "CRM_MOSCOW":
            return random.choice(moscow_values)
        case "CRM_CENTER":
            return random.choice(center_values)
        case "CRM_FED":
            return random.choice(fed_values)
        case _:
            return random.choice(default_values)
