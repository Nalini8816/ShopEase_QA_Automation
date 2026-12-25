
import requests


class APIClient:

    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()


    def get(self, endpoint, params=None, headers=None):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return self.session.get(
            url,
            params=params,
            headers=headers,
            timeout=15
        )


    def post(self, endpoint, payload=None):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return self.session.post(
            url, json=payload, timeout=15
        )

    def put(self, endpoint, payload=None):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return self.session.put(
            url, json=payload, timeout=15
        )

    def patch(self, endpoint, payload=None):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return self.session.patch(
            url, json=payload, timeout=15
        )

    def delete(self, endpoint):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return self.session.delete(
            url, timeout=15
        )

    def close(self):
        self.session.close()
