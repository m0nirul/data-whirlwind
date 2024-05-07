from .validators import validate_data_type, validate_non_empty


def ingest_data(data):
    validate_non_empty(data)
    validate_data_type(data, dict)
    # Process data
    return data