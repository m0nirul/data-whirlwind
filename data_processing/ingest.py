from .validators import validate_data
from .transformers import transform_data
import logging

logger = logging.getLogger(__name__)

class DataIngestor:
    def __init__(self, source):
        self.source = source

    def fetch_data(self):
        try:
            raw_data = self.source.get_data()
            return raw_data
        except Exception as e:
            logger.error(f"Error fetching data: {e}")
            return None

    def process_data(self, raw_data):
        if validate_data(raw_data):
            return transform_data(raw_data)
        else:
            logger.error("Data validation failed")
            return None

    def ingest(self):
        raw_data = self.fetch_data()
        if raw_data:
            return self.process_data(raw_data)
        return None