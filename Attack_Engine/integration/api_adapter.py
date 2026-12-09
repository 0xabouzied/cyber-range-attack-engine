
import requests


class APIAdapter:
    def __init__(self, timeout=10):
        self.session = requests.Session()
        self.timeout = timeout

    def post_json(self, url, payload, headers=None):
        if not url:
            raise ValueError("API URL is required")

        if not isinstance(payload, (dict, list)):
            raise TypeError("Payload must be a dictionary or list")

        response = self.session.post(
            url,
            json=payload,
            headers=headers,
            timeout=self.timeout
        )

        response.raise_for_status()

        return {
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "body": response.text
        }

    def close(self):
        self.session.close()
