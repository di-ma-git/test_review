from http import HTTPStatus

import requests

from config import ed_plugs_config


class EdPlugApiClient:
    def reload(self):
        url = ed_plugs_config.ed_plugs_reload_url
        response = requests.get(url)
        assert response.status_code == HTTPStatus.OK
        print(response.text)
