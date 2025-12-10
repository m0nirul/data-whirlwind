from typing import Dict, Any
from .validators import DataValidator


class DataIngestor:
    def __init__(self, schema: Dict[str, Any]):
        self.validator = DataValidator(schema)

    def ingest(self, data: Dict[str, Any]) -> bool:
        if self.validator.validate(data):
            # Process the data
            return True
        else:
            return False