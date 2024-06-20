from abc import ABC, abstractmethod

class DataTransformer(ABC):
    """Abstract base class for data transformers. """
    @abstractmethod
    def transform(self, data):
        """Transform the input data."""
        pass


class ExampleTransformer(DataTransformer):
    """Example implementation of a data transformer. """
    def transform(self, data):
        """Transform the input data by adding a new field. """
        transformed_data = []
        for item in data:
            item['new_field'] = 'example'
            transformed_data.append(item)
        return transformed_data