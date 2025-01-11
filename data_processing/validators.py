from typing import Any, Dict


def validate_data(data: Dict[str, Any]) -> bool:
    """Validate the structure and content of the incoming data.

    Args:
        data (Dict[str, Any]): The data to be validated.

    Returns:
        bool: True if data is valid, False otherwise.
    """
    required_fields = ['timestamp', 'value', 'source']
    for field in required_fields:
        if field not in data:
            return False
        if not data[field]:
            return False
    return True


def validate_timestamp(timestamp: str) -> bool:
    """Validate the timestamp format.

    Args:
        timestamp (str): The timestamp to be validated.

    Returns:
        bool: True if timestamp is valid, False otherwise.
    """
    try:
        from datetime import datetime
        datetime.strptime(timestamp, '%Y-%m-%dT%H:%M:%S')
        return True
    except ValueError:
        return False