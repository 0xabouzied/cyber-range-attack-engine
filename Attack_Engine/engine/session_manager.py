
from uuid import uuid4


class SessionManager:
    """
    Generates unique session IDs for scenario executions.
    """

    def create_session(self):
        """Generate and return a new UUID session ID."""

        session_id = str(uuid4())

        return session_id
