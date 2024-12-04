from typing import Any, Dict, Union


class DataValidator:
    def __init__(self, schema: Dict[str, Any]):
        self.schema = schema

    def validate(self, data: Dict[str, Any]) -> bool:
        for key, value in data.items():
            if key not in self.schema:
                return False
            expected_type = self.schema[key]
            if not isinstance(value, expected_type):
                return False
        return True

    def validate_type(self, value: Any, expected_type: Union[type, tuple]) -> bool:
        if isinstance(expected_type, tuple):
            return any(isinstance(value, t) for t in expected_type)
        return isinstance(value, expected_type)
