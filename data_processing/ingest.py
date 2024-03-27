from typing import Dict, Any
from .validators import DataValidator


class DataIngestor:
    def __init__(self):
        self.validator = DataValidator()
    
    def ingest(self, data: Dict[str, Any]) -> Union[bool, str]:
        """Ingest and validate data.

        Args:
            data (Dict[str, Any]): The data to ingest.

        Returns:
            bool: True if data is ingested and valid, False otherwise.
            str: Error message if data is invalid.
        """
        validation_result = self.validator.validate(data)
        if validation_result is not True:
            return validation_result
        
        # Add data ingestion logic here
        return True