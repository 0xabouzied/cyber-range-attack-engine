
import json
from pathlib import Path


class ScenarioLoader:
    """
    Responsible for loading scenarios from a JSON file
    and checking that they follow the expected structure.
    """

    REQUIRED_SCENARIO_FIELDS = {
        "id",
        "name",
        "intent",
        "actions",
    }

    REQUIRED_ACTION_FIELDS = {
        "action_id",
        "method",
        "endpoint",
        "params",
        "payload",
    }

    ALLOWED_METHODS = {
        "GET",
        "POST",
        "PUT",
        "PATCH",
        "DELETE",
        "HEAD",
        "OPTIONS",
    }

    def __init__(self, scenarios_file):
        self.scenarios_file = Path(scenarios_file)

    def load(self):
        """Read the JSON file and return its scenarios."""

        if not self.scenarios_file.exists():
            raise FileNotFoundError(
                f"Scenarios file not found: {self.scenarios_file}"
            )

        try:
            with self.scenarios_file.open("r", encoding="utf-8") as file:
                data = json.load(file)

        except json.JSONDecodeError as error:
            raise ValueError(
                f"Invalid JSON file: {error}"
            ) from error

        self._validate_root(data)

        scenarios = data["scenarios"]

        for scenario in scenarios:
            self._validate_scenario(scenario)

        # Check for duplicate Scenario IDs
        scenario_ids = [scenario["id"] for scenario in scenarios]

        if len(scenario_ids) != len(set(scenario_ids)):
            raise ValueError("Duplicate scenario IDs found.")

        return scenarios

    def _validate_root(self, data):
        """Check the top-level JSON structure."""

        if not isinstance(data, dict):
            raise ValueError("The JSON root must be an object.")

        if "scenarios" not in data:
            raise ValueError("Missing 'scenarios' field.")

        if not isinstance(data["scenarios"], list):
            raise ValueError("'scenarios' must be a list.")

    def _validate_scenario(self, scenario):
        """Check one scenario and all its actions."""

        if not isinstance(scenario, dict):
            raise ValueError("Each scenario must be an object.")

        missing_fields = self.REQUIRED_SCENARIO_FIELDS - scenario.keys()

        if missing_fields:
            raise ValueError(
                f"Scenario is missing fields: {missing_fields}"
            )

        # Validate Scenario ID, Name, and Intent
        for field in ("id", "name", "intent"):
            if not isinstance(scenario[field], str) or not scenario[field].strip():
                raise ValueError(
                    f"Scenario field '{field}' must be a non-empty string."
                )

        if not isinstance(scenario["actions"], list):
            raise ValueError(
                f"Actions in {scenario['id']} must be a list."
            )

        if not scenario["actions"]:
            raise ValueError(
                f"Scenario {scenario['id']} has no actions."
            )

        for action in scenario["actions"]:
            self._validate_action(action, scenario["id"])

    def _validate_action(self, action, scenario_id):
        """Check one action before execution."""

        if not isinstance(action, dict):
            raise ValueError(
                f"An action in {scenario_id} must be an object."
            )

        missing_fields = self.REQUIRED_ACTION_FIELDS - action.keys()

        if missing_fields:
            raise ValueError(
                f"Action in {scenario_id} is missing: {missing_fields}"
            )

        # Validate Action ID
        if not isinstance(action["action_id"], str) or not action["action_id"].strip():
            raise ValueError(
                f"Action ID in {scenario_id} must be a non-empty string."
            )

        # Validate HTTP Method
        if not isinstance(action["method"], str):
            raise ValueError(
                f"HTTP method in {scenario_id} must be a string."
            )

        method = action["method"].upper()

        if method not in self.ALLOWED_METHODS:
            raise ValueError(
                f"Unsupported HTTP method in {scenario_id}: {method}"
            )

        # Validate Endpoint
        if not isinstance(action["endpoint"], str) or not action["endpoint"].strip():
            raise ValueError(
                f"Endpoint in {scenario_id} must be a non-empty string."
            )

        # Validate Params
        if not isinstance(action["params"], dict):
            raise ValueError(
                f"Params in {scenario_id} must be an object."
            )
