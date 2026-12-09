
from integration.api_adapter import APIAdapter


adapter = APIAdapter()

test_payload = {
    "scenario_id": "SCN-026",
    "run_id": "test-run-001",
    "execution_status": "completed",
    "evidence": {
        "status_code": 200,
        "response_received": True
    }
}

try:
    result = adapter.post_json(
        url="http://127.0.0.1:8000/execute",
        payload=test_payload
    )

    print("\n[+] API Response:")
    print(result)

except Exception as error:
    print(f"[-] API Request Failed: {error}")

finally:
    adapter.close()
