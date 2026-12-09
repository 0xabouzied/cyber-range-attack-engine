
from urllib.parse import urljoin
import requests


class RequestBuilder:
    """
    Builds HTTP requests from scenario actions.
    It prepares requests but does not send them.
    """

    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/") + "/"

    def build(self, scenario, action, session_id):
        """Build and prepare one HTTP request."""

        method = action["method"].upper()

        endpoint = action["endpoint"].lstrip("/")
        url = urljoin(self.base_url, endpoint)

        headers = {
            "Cookie": f"session_id={session_id}",
            "x-simulation-mode": "vulnerable",
            "x-scenario-id": scenario["id"],
            "x-intent": scenario["intent"],
        }

        params = action.get("params", {})

        body = None
        if method not in {"GET", "HEAD"}:
            body = action.get("payload")

        request = requests.Request(
            method=method,
            url=url,
            headers=headers,
            params=params,
            data=body
        )

        return request.prepare()
