
class ResponseCollector:
    """
    Collects useful information from an HTTP response.
    It does not decide whether an attack succeeded.
    """

    def collect(self, response):
        """Extract response data into a structured dictionary."""

        if response is None:
            return {
                "response_received": False,
                "status_code": None,
                "headers": {},
                "body": None,
                "duration_ms": None,
            }

        return {
            "response_received": True,
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "body": response.text,
            "duration_ms": response.elapsed.total_seconds() * 1000,
        }
