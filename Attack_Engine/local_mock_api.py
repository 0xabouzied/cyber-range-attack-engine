
from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class MockAPIHandler(BaseHTTPRequestHandler):

    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        raw_data = self.rfile.read(content_length)

        try:
            payload = json.loads(raw_data.decode("utf-8"))

            print("\n[+] Received POST Request")
            print(f"[+] Endpoint: {self.path}")
            print("[+] Received Payload:")
            print(json.dumps(payload, indent=4))

            response = {
                "status": "success",
                "message": "Execution records received",
                "received": True
            }

            response_data = json.dumps(response).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response_data)))
            self.end_headers()
            self.wfile.write(response_data)

        except json.JSONDecodeError:
            self.send_error(400, "Invalid JSON")


server = HTTPServer(("127.0.0.1", 8000), MockAPIHandler)

print("[+] Mock API running at http://127.0.0.1:8000")

server.serve_forever()
