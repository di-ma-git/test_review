import requests

import urls
from data import Data
from data import MultipartFormData
from utils.task_ids_decorator import save_task_id_to_file


class Create:

    @staticmethod
    def create_and_cancel(data):
        mh = MultipartFormData.format(data=data, headers=Data.headers)
        url = urls.BASE_URL_DEV + urls.CREATE_TASK
        response = requests.request("POST", url, headers=Data.headers, data=mh, verify=False)
        print(f"Create response: {response.text}")
        if not response.json()["success"]:
            temp = response.json()["error"]
            url1 = url + temp['taskId'] + "/cancel?reason=OK"
            print(url1)
            requests.request("POST", url1, headers=Data.headers1, verify=False)
            mh = MultipartFormData.format(data=data, headers=Data.headers)
            url = urls.BASE_URL_DEV + urls.CREATE_TASK
            response = requests.request("POST", url, headers=Data.headers, data=mh, verify=False)
            print(f"Create response: {response.text}")
        url1 = url + response.json()["taskId"] + "/cancel?reason=OK"
        print(url1)
        requests.request("POST", url1, headers=Data.headers1, verify=False)
        return response

    @staticmethod
    def create(data):
        mh = MultipartFormData.format(data=data, headers=Data.headers)
        url = urls.BASE_URL_DEV + urls.CREATE_TASK
        response = requests.request("POST", url, headers=Data.headers, data=mh, verify=False)
        print(f"Create response: {response.text}")
        return response

    @staticmethod
    def create_and_cancel_v3(data):
        mh = MultipartFormData.format(data=data, headers=Data.headers)
        url = urls.BASE_URL_DEV + urls.CREATE_TASK_V3
        response = requests.request("POST", url, headers=Data.headers, data=mh, verify=False)
        print(f"Create response: {response.text}")
        if not response.json()["success"]:
            temp = response.json()["error"]
            url1 = url + temp['taskId'] + "/cancel?reason=OK"
            print(url1)
            requests.request("POST", url1, headers=Data.headers1, verify=False)
            mh = MultipartFormData.format(data=data, headers=Data.headers)
            url = urls.BASE_URL_DEV + urls.CREATE_TASK_V3
            response = requests.request("POST", url, headers=Data.headers, data=mh, verify=False)
            print(f"Create response: {response.text}")
        url1 = url + response.json()["taskId"] + "/cancel?reason=OK"
        print(url1)
        requests.request("POST", url1, headers=Data.headers1, verify=False)
        return response

    @staticmethod
    def create_for_e2e_v2(data):
        mh = MultipartFormData.format(data=data, headers=Data.headers)
        url = urls.BASE_URL_DEV + urls.CREATE_TASK
        response = requests.request("POST", url, headers=Data.headers, data=mh, verify=False)
        print(f"Create response: {response.text}")
        if not response.json()["success"]:
            temp = response.json()["error"]
            url1 = url + temp['taskId'] + "/cancel?reason=OK"
            print(url1)
            requests.request("POST", url1, headers=Data.headers1, verify=False)
            mh = MultipartFormData.format(data=data, headers=Data.headers)
            url = urls.BASE_URL_DEV + urls.CREATE_TASK
            response = requests.request("POST", url, headers=Data.headers, data=mh, verify=False)
            print(f"Create response: {response.text}")
        return response

    @staticmethod
    @save_task_id_to_file
    def create_for_e2e(data, poc=None):
        source = str(data['data']['source'])
        version = source.rsplit('_', 1)[1]
        url = None
        if version == 'V3':
            url = urls.BASE_URL_DEV + urls.CREATE_TASK_V3
        elif version == 'V2':
            url = urls.BASE_URL_DEV + urls.CREATE_TASK

        combined_data = {'data': data['data']}

        if poc is not None:
            combined_data['poc'] = poc['poc']

        mh = MultipartFormData.format(data=combined_data, headers=Data.headers)
        response = requests.request("POST", url=url, headers=Data.headers, data=mh, verify=False)
        print(f"Create response: {response.text}")
        task_id = response.json().get('taskId')
        print(f"Create Task Id:{task_id}")
        if not response.json()["success"]:
            temp = response.json()["error"]
            url1 = url + temp['taskId'] + "/cancel?reason=OK"
            print(url1)
            requests.request("POST", url1, headers=Data.headers1, verify=False)
            mh = MultipartFormData.format(data=data, headers=Data.headers)
            url = urls.BASE_URL_DEV + urls.CREATE_TASK_V3
            response = requests.request("POST", url, headers=Data.headers, data=mh, verify=False)
            print(f"Create response: {response.text}")
        return response

    @staticmethod
    @save_task_id_to_file
    def create_and_cancel_for_wrapper_v2(data, file_info):
        combined_data = {'data': data['data'], 'fileInfo': file_info['fileInfo']}
        mh = MultipartFormData.format(data=combined_data, headers=Data.headers)

        url = urls.BASE_URL_DEV + urls.CREATE_TASK_V2
        response = requests.request("POST", url, headers=Data.headers, data=mh, verify=False)
        print(f"Create response: {response.text}")
        task_id = response.json().get('taskId')
        print(f"Create Task Id:{task_id}")
        if not response.json()["success"]:
            temp = response.json()["error"]
            url1 = url + temp['taskId'] + "/cancel?reason=OK"
            print(url1)
            requests.request("POST", url1, headers=Data.headers1, verify=False)
            mh = MultipartFormData.format(data=combined_data, headers=Data.headers)
            url = urls.BASE_URL_DEV + urls.CREATE_TASK_V2
            response = requests.request("POST", url, headers=Data.headers, data=mh, verify=False)
            print(f"Create response: {response.text}")
        url1 = url + response.json()["taskId"] + "/cancel?reason=OK"
        print(url1)
        requests.request("POST", url1, headers=Data.headers1, verify=False)
        return response
