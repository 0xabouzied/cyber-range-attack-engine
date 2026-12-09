
from copy import error
import time
import requests

from uuid import uuid4
from datetime import datetime, timezone

from engine.session_manager import SessionManager
from engine.request_builder import RequestBuilder
from engine.attack_executor import AttackExecutor
from engine.response_collector import ResponseCollector
from storage.results_manager import ResultsManager
from storage.schema_validator import SchemaValidator
from integration.api_adapter import APIAdapter


class ExecutionManager:
    def __init__(self, base_url, api_url=None):
        self.session_manager = SessionManager()
        self.request_builder = RequestBuilder(base_url)
        self.attack_executor = AttackExecutor()
        self.response_collector = ResponseCollector()
        self.results_manager = ResultsManager()
        self.schema_validator = SchemaValidator()

        self.experiment_id = str(uuid4())

        self.api_url = api_url
        self.api_adapter = APIAdapter() if api_url else None



    def run_scenario(self, scenarios, scenario_id, repetitions=1):
        if isinstance(repetitions, bool) or not isinstance(repetitions, int):
            raise ValueError("Repetitions must be an integer")

        if repetitions < 1:
            raise ValueError("Repetitions must be at least 1")

        scenario = next(
            (item for item in scenarios if item["id"] == scenario_id),
            None
        )

        if scenario is None:
            raise ValueError(f"Scenario not found: {scenario_id}")

        # One session shared across all repetitions
        session_id = self.session_manager.create_session()

        all_results = []

        print(f"[+] Shared Session ID: {session_id}")

        for attempt in range(1, repetitions + 1):
            print(
                f"\n[*] Run {attempt}/{repetitions}: "
                f"{scenario['id']} - {scenario['name']}"
            )

            records = self.execute_scenario(
                scenario,
                session_id
            )

            all_results.append(records)

        print(
            f"\n[+] Finished {repetitions} runs "
            f"for scenario {scenario_id}"
        )

        return all_results



    def execute_scenario(self, scenario, session_id=None):
        if session_id is None:
            session_id = self.session_manager.create_session()

        run_id = str(uuid4())

        records = []

        for action in scenario["actions"]:
            started_at = datetime.now(timezone.utc).isoformat()
            start_timer = time.perf_counter()

            prepared_request = None
            collected_data = self.response_collector.collect(None)
            execution_error = None

            try:
                prepared_request = self.request_builder.build(
                    scenario,
                    action,
                    session_id
                )

                response = self.attack_executor.execute(
                    prepared_request
                )

                collected_data = self.response_collector.collect(
                    response
                )

            except Exception as error:
                execution_error = (
                    f"{type(error).__name__}: {str(error)}"
                )

            finished_at = datetime.now(timezone.utc).isoformat()

            duration_ms = (
                time.perf_counter() - start_timer
            ) * 1000

            response_received = collected_data["response_received"]

            # Build reproduction details
            if prepared_request is not None:
                request_body = prepared_request.body

                if isinstance(request_body, bytes):
                    request_body = request_body.decode(
                        "utf-8",
                        errors="replace"
                    )

                reproduction = {
                    "method": prepared_request.method,
                    "url": prepared_request.url,
                    "headers": dict(prepared_request.headers),
                    "body": request_body
                }

            else:
                # Fallback details if request preparation failed
                reproduction = {
                    "method": action["method"].upper(),
                    "url": (
                        self.request_builder.base_url
                        + action["endpoint"].lstrip("/")
                    ),
                    "headers": {
                        "Cookie": f"session_id={session_id}",
                        "x-simulation-mode": "vulnerable",
                        "x-scenario-id": scenario["id"],
                        "x-intent": scenario["intent"]
                    },
                    "body": action.get("payload")
                }

            record = {
                "experiment_id": self.experiment_id,
                "run_id": run_id,
                "scenario_id": scenario["id"],
                "action_id": action["action_id"],

                "timestamp": started_at,
                "duration_ms": duration_ms,

                "execution": {
                    "executed": True,
                    "status": (
                        "completed" if response_received else "failed"
                    ),
                    "started_at": started_at,
                    "finished_at": finished_at,
                    "error": execution_error
                },

                "reproduction": reproduction,

                "expected_behavior": action.get(
                    "expected_behavior",
                    scenario.get("expected_behavior")
                ),

                "evidence": {
                    "action_id": action["action_id"],
                    "status_code": collected_data["status_code"],
                    "headers": collected_data["headers"],
                    "body": collected_data["body"]
                },

                "preliminary_validation": {
                    "request_sent": response_received,
                    "response_received": response_received
                },

                "platform_validation_pending": True
            }

            records.append(record)

        # Validate every action record before saving
        self.schema_validator.validate_records(records)

        print("[+] All execution records passed schema validation")

        saved_path = self.results_manager.save(
            records,
            scenario["id"],
            run_id
        )

        print(f"[+] Scenario records saved to: {saved_path}")
        print(f"[+] Actions recorded: {len(records)}")

        # Send records to backend if API URL is configured
        if self.api_adapter:
            try:
                api_response = self.api_adapter.post_json(
                    url=self.api_url,
                    payload=records
                )

                print("[+] Records sent to API successfully")
                print(f"[+] API Status Code: {api_response['status_code']}")

            except Exception as error:
                print(f"[-] API delivery failed: {error}")
                print("[+] Local results are still محفوظة")

        return records
