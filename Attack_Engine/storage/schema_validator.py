
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


class SchemaValidator:
    def __init__(self, schema_file="config/validation_schema.json"):
        self.schema_file = Path(schema_file)

        with self.schema_file.open("r", encoding="utf-8") as file:
            schema = json.load(file)

        Draft202012Validator.check_schema(schema)

        self.validator = Draft202012Validator(
            schema,
            format_checker=FormatChecker()
        )

    def validate_records(self, records):
        for record in records:
            errors = sorted(
                self.validator.iter_errors(record),
                key=lambda error: list(error.absolute_path)
            )

            if errors:
                action_id = record.get("action_id", "Unknown")
                messages = []

                for error in errors:
                    field = ".".join(
                        str(part) for part in error.absolute_path
                    ) or "root"

                    messages.append(f"{field}: {error.message}")

                raise ValueError(
                    f"Schema validation failed for {action_id}:\n"
                    + "\n".join(messages)
                )

        return True
