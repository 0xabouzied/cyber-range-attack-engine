
from engine.execution_manager import ExecutionManager


scenario = {
    "id": "SCN-ERROR-TEST",
    "name": "Connection Error Test",
    "intent": "attack",
    "actions": [
        {
            "action_id": "ACT-001",
            "method": "GET",
            "endpoint": "/first",
            "params": {},
            "payload": None
        },
        {
            "action_id": "ACT-002",
            "method": "GET",
            "endpoint": "/second",
            "params": {},
            "payload": None
        }
    ]
}

# Use a port where no local server is running
manager = ExecutionManager("http://127.0.0.1:9999")

results = manager.execute_scenario(scenario)

for result in results:
    print("\nAction:", result["action_id"])
    print("Response received:", result["response"]["response_received"])
    print("Execution error:", result["execution_error"])

print("\nTotal actions:", len(results))
