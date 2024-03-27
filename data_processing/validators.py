from typing import Any, Dict, Union

class DataValidator:
    def __init__(self):
        pass
    
    def validate(self, data: Dict[str, Any]) -> Union[bool, str]:
        """Validate the data structure and contents.

        Args:
            data (Dict[str, Any]): The data to validate.

        Returns:
            bool: True if data is valid, False otherwise.
            str: Error message if data is invalid.
        """
        if not isinstance(data, dict):
            return 'Data must be a dictionary'
        
        # Add more validation logic as needed
        return True