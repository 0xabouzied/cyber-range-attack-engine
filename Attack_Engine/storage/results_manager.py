
import json
from pathlib import Path
from datetime import datetime, timezone


class ResultsManager:
    def __init__(self, results_dir="results"):
        self.results_dir = Path(results_dir)
        self.results_dir.mkdir(parents=True, exist_ok=True)

    def save(self, records, scenario_id, run_id):
        timestamp = datetime.now(timezone.utc).strftime(
            "%Y%m%dT%H%M%S%fZ"
        )

        filename = f"{scenario_id}_{run_id}_{timestamp}.json"
        file_path = self.results_dir / filename

        with file_path.open("w", encoding="utf-8") as file:
            json.dump(
                records,
                file,
                indent=4,
                ensure_ascii=False
            )

        return file_path
