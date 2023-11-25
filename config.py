import configparser

# Initialize the config parser
config = configparser.ConfigParser()

# Read the configuration file
config.read('config.ini')

# Example configuration
config['DATA_SOURCES'] = {
    'source1': {
        'type': 'api',
        'url': 'https://api.example.com/data',
        'api_key': 'your_api_key_here'
    },
    'source2': {
        'type': 'file',
        'path': '/path/to/data.csv'
    }
}