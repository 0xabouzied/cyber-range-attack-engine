
from engine.scenario_loader import ScenarioLoader
from engine.execution_manager import ExecutionManager

BASE_URL = "http://127.0.0.1:8765"

# Temporary local Mock API endpoint
API_URL = "http://127.0.0.1:8000/execute"

SCENARIOS_FILE = "scenarios/scenarios.json"


def main():
    # Load available scenarios
    loader = ScenarioLoader(SCENARIOS_FILE)
    scenarios = loader.load()

    execution_manager = ExecutionManager(
        BASE_URL,
        api_url=API_URL
    )

    print("\n========== CYBER RANGE ATTACK ENGINE ==========")

    # Display available scenarios
    print("\nAvailable Scenarios:")

    for scenario in scenarios:
        print(
            f"{scenario['id']} - {scenario['name']}"
        )

    # Get scenario selection
    scenario_id = input(
        "\nEnter Scenario ID: "
    ).strip()

    # Get repetitions
    try:
        repetitions = int(
            input("Enter number of repetitions: ")
        )
    except ValueError:
        print("[-] Repetitions must be a valid integer")
        return

    # Execute selected scenario
    try:
        execution_manager.run_scenario(
            scenarios=scenarios,
            scenario_id=scenario_id,
            repetitions=repetitions
        )

    except ValueError as error:
        print(f"[-] Error: {error}")

    print("\n========== EXECUTION FINISHED ==========")


if __name__ == "__main__":
    main()
