def validate_data_type(data, expected_type):
    if not isinstance(data, expected_type):
        raise ValueError(f'Expected {expected_type} but got {type(data)}')


def validate_non_empty(data):
    if not data:
        raise ValueError('Data cannot be empty')