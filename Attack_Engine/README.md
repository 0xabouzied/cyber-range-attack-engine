# Attack Automation Engine
### Cyber Range Project – Technical Overview

## 1. Project Overview

The **Attack Automation Engine** is responsible for executing predefined attack scenarios against the Cyber Range environment and collecting structured execution evidence.

Its main responsibilities are:
- Load and manage attack scenarios.
- Generate unique session and execution identifiers.
- Build and send HTTP requests based on scenario actions.
- Collect response data, execution status, timing, and errors.
- Validate execution records against the defined JSON schema.
- Save execution results locally in JSON format.
- Prepare results for communication with the Cyber Range Platform through the API Adapter.

> **Note:** The final integration with the Platform API is pending the official API endpoints and data contract.

## 2. Project Structure

```text
attack-engine/
│
├── main.py
├── requirements.txt
│
├── config/
│   └── validation_schema.json
│
├── scenarios/
│   └── scenarios.json
│
├── engine/
│   ├── scenario_loader.py
│   ├── session_manager.py
│   ├── request_builder.py
│   ├── attack_executor.py
│   ├── response_collector.py
│   └── execution_manager.py
│
├── integration/
│   └── api_adapter.py
│
└── storage/
    ├── results_manager.py
    └── schema_validator.py
```

## 3. File Responsibilities

| File | Responsibility |
|---|---|
| `main.py` | Application entry point. Loads scenarios, accepts the scenario ID and repetition count, and starts execution. |
| `requirements.txt` | Lists the external Python dependencies required by the project. |
| `config/validation_schema.json` | Defines the expected structure and data types of execution records. |
| `scenarios/scenarios.json` | Stores the available attack scenarios and their actions. |
| `engine/scenario_loader.py` | Loads scenarios and validates their structure before execution. |
| `engine/session_manager.py` | Generates unique UUID session identifiers. |
| `engine/request_builder.py` | Converts scenario actions into prepared HTTP requests, including headers, parameters, and payloads. |
| `engine/attack_executor.py` | Sends the prepared HTTP requests to the target environment. |
| `engine/response_collector.py` | Collects HTTP response details such as status code, headers, body, and response timing. |
| `engine/execution_manager.py` | Coordinates the complete execution workflow, manages repetitions, creates execution records, validates them, and saves results. |
| `integration/api_adapter.py` | Provides the HTTP communication layer for exchanging JSON data with the Cyber Range Platform. |
| `storage/results_manager.py` | Saves execution records as JSON files locally. |
| `storage/schema_validator.py` | Validates generated execution records against the JSON schema. |

## 4. Identifier (ID) Management

The engine uses several identifiers to organize and track scenario executions.

| Identifier | Purpose |
|---|---|
| `experiment_id` | Identifies the Engine experiment instance. Generated once when the `ExecutionManager` is initialized and reused across its executions. |
| `session_id` | Identifies the target environment session. Generated as a UUID and sent through the `session_id` Cookie. The same session is shared across repetitions of a scenario execution request. |
| `run_id` | Identifies one individual scenario run. A new UUID is generated for each repetition. |
| `scenario_id` | Identifies the selected attack scenario, for example `SCN-026` or `SCN-029`. |
| `action_id` | Identifies an individual action within a scenario, for example `ACT-001`. |
| `timestamp` | Records when an action execution starts. |
| `started_at` / `finished_at` | Record the start and completion times of an action. |

### Identifier Relationship

```text
Experiment
  └── experiment_id
       │
       └── Scenario
            ├── scenario_id
            └── Shared session_id
                 │
                 ├── Run 1 → run_id
                 │    ├── ACT-001
                 │    └── ACT-002
                 │
                 ├── Run 2 → run_id
                 │    ├── ACT-001
                 │    └── ACT-002
                 │
                 └── Run 3 → run_id
                      ├── ACT-001
                      └── ACT-002
```

Each run produces its own execution records file containing all actions performed during that run.

## 5. Execution Workflow

1. **Scenario Loading:** The engine loads the available scenarios and validates their structure.
2. **Scenario Selection:** The user selects a scenario and specifies the number of repetitions.
3. **Session Creation:** A unique session ID is generated and reused across the selected scenario's repetitions.
4. **Request Building:** Each scenario action is converted into an HTTP request.
5. **Attack Execution:** The request is sent to the target environment.
6. **Response Collection:** The engine collects the available response evidence and execution details.
7. **Record Generation:** Structured execution records are generated for each action.
8. **Schema Validation:** Records are checked against the defined validation schema.
9. **Local Storage:** All action records belonging to one run are saved in a JSON file.
10. **Platform Integration:** Records are prepared for submission to the Cyber Range Platform through the API Adapter.

## 6. Execution Records

Each action produces a structured record containing:

- Experiment, run, scenario, and action identifiers.
- Execution timestamps and duration.
- Execution status and any encountered errors.
- Request reproduction details (method, URL, headers, and body).
- Expected behavior, when provided by the scenario.
- Response evidence (status code, headers, and body).
- Preliminary request and response validation indicators.
- Platform validation status.

**Important:** The engine collects execution evidence; it does not independently determine whether an attack successfully exploited a vulnerability. Final validation belongs to the platform.

## 7. Current Implementation Status

| Component | Status |
|---|---|
| Scenario Loading & Validation | Implemented |
| Session Management | Implemented |
| HTTP Request Building | Implemented |
| Attack Execution | Implemented |
| Response Collection | Implemented |
| Execution & Repetition Management | Implemented |
| JSON Schema Validation | Implemented |
| Local Results Storage | Implemented |
| API Adapter | Implemented as a preliminary communication module |
| Final Platform API Integration | Pending official API contract |

### Current Scenario Coverage

The current prototype includes:
- `SCN-026`
- `SCN-029`

Additional scenarios can be added through the scenario configuration file, following its defined structure.

## 8. Dependencies

The project currently requires:

```txt
requests==2.32.5
jsonschema==4.26.0
```

Install dependencies using:

```bash
pip install -r requirements.txt
```

---

**Project:** Cyber Range – Attack Automation Engine  
**Purpose:** Automated attack scenario execution, evidence collection, and structured result generation.