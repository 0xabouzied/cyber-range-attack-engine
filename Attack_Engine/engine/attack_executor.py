 
import requests


class AttackExecutor:
    """
    Responsible for sending prepared HTTP requests
    and returning the server responses.
    """

    def __init__(self, timeout=10):
        self.session = requests.Session()
        self.timeout = timeout

    def execute(self, prepared_request):
        """
        Send a prepared request and return its response.
        """

        response = self.session.send(
            prepared_request,
            timeout=self.timeout
        )

        return response
