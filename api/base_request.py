import json as jsonlib
import logging

import allure
import requests

logger = logging.getLogger(__name__)

BASE_URL_PETSTORE = "https://petstore.swagger.io/v2"


class BaseRequest:
    def __init__(self, base_url, timeout=20):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def url(self, path):
        return f"{self.base_url}/{path.lstrip('/')}"

    def request(self, method, path, params=None, json=None, data=None, expected_status=(200,)):
        url = self.url(path)

        with allure.step(f"{method} {url}"):
            if json is not None:
                allure.attach(
                    jsonlib.dumps(json, ensure_ascii=False, indent=2),
                    name="тело запроса",
                    attachment_type=allure.attachment_type.JSON,
                )

            response = self.session.request(
                method=method,
                url=url,
                params=params,
                json=json,
                data=data,
                timeout=self.timeout,
            )

            allure.attach(
                f"{response.status_code} {response.reason}",
                name="код ответа",
            )

            if response.text:
                allure.attach(
                    response.text[:4000],
                    name="тело ответа",
                    attachment_type=allure.attachment_type.JSON,
                )

            logger.info("%s %s -> %s", method, response.url, response.status_code)

            if expected_status is not None and response.status_code not in expected_status:
                raise AssertionError(
                    f"{method} {response.url}: ожидали статус {expected_status}, "
                    f"получили {response.status_code}. Тело ответа: {response.text[:300]}"
                )

            return response

    def get(self, path, params=None, expected_status=(200,)):
        return self.request("GET", path, params=params, expected_status=expected_status)

    def post(self, path, json=None, data=None, expected_status=(200,)):
        return self.request("POST", path, json=json, data=data, expected_status=expected_status)

    def put(self, path, json=None, expected_status=(200,)):
        return self.request("PUT", path, json=json, expected_status=expected_status)

    def delete(self, path, expected_status=(200,)):
        return self.request("DELETE", path, expected_status=expected_status)
