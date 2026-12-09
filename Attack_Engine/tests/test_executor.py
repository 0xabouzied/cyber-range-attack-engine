
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

from engine.attack_executor import AttackExecutor
from engine.request_builder import RequestBuilder
from engine.session_manager import SessionManager


class TestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()

        self.wfile.write(b"Cyber Range Test Server: OK")

    def log_message(self, format, *args):
        pass


server = HTTPServer(("127.0.0.1", 8765), TestHandler)

thread = Thread(target=server.serve_forever, daemon=True)
thread.start()

try:
    session_id = SessionManager().create_session()

    scenario = {
        "id": "SCN-029",
        "intent": "attack"
    }

    action = {
        "method": "GET",
        "endpoint": "/",
        "params": {},
        "payload": None
    }

    builder = RequestBuilder("http://127.0.0.1:8765")
    prepared_request = builder.build(
        scenario,
        action,
        session_id
    )

    executor = AttackExecutor()

    response = executor.execute(prepared_request)

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)
    print("Session Cookie:", response.request.headers.get("Cookie"))

finally:
    server.shutdown()
    server.server_close()
