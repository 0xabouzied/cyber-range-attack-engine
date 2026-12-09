
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

from engine.scenario_loader import ScenarioLoader
from engine.execution_manager import ExecutionManager



class TestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        # Read the Cookie sent by the Attack Engine
        received_cookie = self.headers.get("Cookie")

        print("\n[SERVER] Received Request")
        print("[SERVER] Path:", self.path)
        print("[SERVER] Cookie:", received_cookie)

        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()

        self.wfile.write(b"Local Cyber Range Test Server: OK")

    def log_message(self, format, *args):
        pass



server = HTTPServer(("127.0.0.1", 8765), TestHandler)
thread = Thread(target=server.serve_forever, daemon=True)
thread.start()

try:
    # Step 1: Load scenarios from JSON
    loader = ScenarioLoader("scenarios/scenarios.json")
    scenarios = loader.load()

    print(f"Loaded {len(scenarios)} scenarios")

    # Step 2: Create Execution Manager
    manager = ExecutionManager("http://127.0.0.1:8765")

    # Step 3: Execute each scenario
    for scenario in scenarios:
        print(f"\nExecuting: {scenario['id']} - {scenario['name']}")

        results = manager.execute_scenario(scenario)

        for result in results:
            print(result)

finally:
    server.shutdown()
    server.server_close()
