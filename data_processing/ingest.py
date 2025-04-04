import logging

import pandas as pd

from .validators import validate_data
from .transformers import transform_data


logger = logging.getLogger(__name__)


class DataIngestor:
    def __init__(self, source):
        self.source = source

    def ingest(self):
        try:
            logger.info('Starting data ingestion from %s', self.source)
            raw_data = pd.read_csv(self.source)
            if validate_data(raw_data):
                transformed_data = transform_data(raw_data)
                logger.info('Data ingestion and transformation successful')
                return transformed_data
            else:
                logger.error('Data validation failed')
                raise ValueError('Invalid data')
        except Exception as e:
            logger.error('Error during data ingestion: %s', str(e))
            raise
