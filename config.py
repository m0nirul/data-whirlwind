import os

# Data ingestion configuration
DATA_SOURCE = os.getenv('DATA_SOURCE', 'default_source')
DATA_UPDATE_INTERVAL = int(os.getenv('DATA_UPDATE_INTERVAL', 60))

# Dashboard configuration
DASHBOARD_TITLE = os.getenv('DASHBOARD_TITLE', 'Data Whirlwind Dashboard')
DASHBOARD_REFRESH_INTERVAL = int(os.getenv('DASHBOARD_REFRESH_INTERVAL', 5))

# Interactive plot elements
PLOT_ELEMENTS = os.getenv('PLOT_ELEMENTS', 'line,bar,pie').split(',')