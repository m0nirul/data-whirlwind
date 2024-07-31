import logging

from .validators import validate_data
from .transformers import transform_data


class DataIngestor:
    def __init__(self, source):
        self.source = source
        self.logger = logging.getLogger(__name__)

    def ingest(self):
        raw_data = self._fetch_data()
        if not validate_data(raw_data):
            self.logger.error('Invalid data received')
            return None
        processed_data = transform_data(raw_data)
        return processed_data

    def _fetch_data(self):
        self.logger.info('Fetching data from %s', self.source)
        # Simulate data fetching
        return {'key': 'value'}
