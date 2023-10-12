import os

# Configuration for real-time data ingestion
DATA_SOURCE = os.getenv('DATA_SOURCE', 'default_source')
KAFKA_TOPIC = os.getenv('KAFKA_TOPIC', 'data_topic')
KAFKA_BOOTSTRAP_SERVERS = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')

# Configuration for Flask app
FLASK_HOST = os.getenv('FLASK_HOST', '127.0.0.1')
FLASK_PORT = int(os.getenv('FLASK_PORT', 5000))