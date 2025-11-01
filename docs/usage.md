# Data Whirlwind Usage Guide

## Real-Time Data Ingestion

Data Whirlwind supports real-time data ingestion from various sources. To configure data ingestion, you need to update the `config.py` file with the appropriate settings.

### Configuration Example

```python
# config.py

DATA_SOURCES = [
    {
        'name': 'source1',
        'type': 'api',
        'url': 'https://api.example.com/data'
    },
    {
        'name': 'source2',
        'type': 'file',
        'path': '/path/to/data/file.csv'
    }
]
```

### Ingestion Process

1. The `data_processing/ingest.py` module handles the ingestion of data from the configured sources.
2. Data is validated using the `data_processing/validators.py` module.
3. Validated data is then transformed using the `data_processing/transformers.py` module.

## Customizable Dashboards

Data Whirlwind allows you to create customizable dashboards to visualize your data. The `visualization/plotter.py` module contains the necessary functions to generate plots and dashboards.

### Example Dashboard Configuration

```python
# main.py

from visualization.plotter import create_dashboard

def main():
    dashboard = create_dashboard()
    dashboard.show()

if __name__ == '__main__':
    main()
```

## Interactive Plot Elements

The visualization module supports interactive plot elements, allowing users to interact with the data in real-time.

### Interactive Plot Example

```python
# visualization/plotter.py

import plotly.express as px

def create_interactive_plot(data):
    fig = px.scatter(data, x='x_column', y='y_column', title='Interactive Plot')
    fig.show()
```
