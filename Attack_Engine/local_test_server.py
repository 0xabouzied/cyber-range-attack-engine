
from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class TestServerHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        response_data = {
            "message": "Request received successfully!",
            "method": self.command,
            "path": self.path,
            "session_cookie": self.headers.get("Cookie"),
            "scenario_id": self.headers.get("x-scenario-id"),
            "intent": self.headers.get("x-intent"),
            "simulation_mode": self.headers.get("x-simulation-mode"),
        }

        response_body = json.dumps(response_data, indent=4).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response_body)))
        self.end_headers()

        self.wfile.write(response_body)

    def log_message(self, format, *args):
        print(f"[SERVER] {format % args}")


if __name__ == "__main__":
    server_address = ("127.0.0.1", 8765)

    server = HTTPServer(server_address, TestServerHandler)

    print("[+] Local Test Server is running")
    print("[+] Listening on http://127.0.0.1:8765")
    print("[+] Press CTRL+C to stop")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[!] Server stopped")
        server.server_close()
