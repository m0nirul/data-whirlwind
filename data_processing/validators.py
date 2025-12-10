from typing import Any, Dict


class DataValidator:
    def __init__(self, schema: Dict[str, Any]):
        self.schema = schema

    def validate(self, data: Dict[str, Any]) -> bool:
        for key, expected_type in self.schema.items():
            if not isinstance(data.get(key), expected_type):
                return False
        return True