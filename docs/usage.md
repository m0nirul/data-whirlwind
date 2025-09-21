# Data Whirlwind Usage Guide

## Real-Time Data Ingestion

Data Whirlwind supports real-time data ingestion, allowing you to visualize data as it is received. This feature is essential for monitoring live data streams and making data-driven decisions in real-time.

### Configuration

To enable real-time data ingestion, you need to configure the data source in the `config.py` file. Here is an example configuration:

```python
DATA_SOURCE = {
    'type': 'real_time',
    'url': 'http://api.example.com/data-stream',
    'interval': 5  # seconds
}
```

### Running the Application

To start the application with real-time data ingestion, run the following command:

```sh
python main.py --mode real_time
```

This will start the application in real-time mode, and you can visualize the data as it is ingested.

## Customizable Dashboards

Data Whirlwind allows you to create customizable dashboards to visualize your data in various ways. You can add different types of plots and charts to your dashboard to get insights from your data.

### Creating a Dashboard

To create a custom dashboard, you need to define the layout and the plots you want to include. Here is an example of how to create a simple dashboard:

```python
from visualization.plotter import Plotter

# Initialize the plotter
plotter = Plotter()

# Add a line plot
plotter.add_plot('line', data=line_data, x='time', y='value')

# Add a bar plot
plotter.add_plot('bar', data=bar_data, x='category', y='count')

# Display the dashboard
plotter.show()
```

## Interactive Plot Elements

Data Whirlwind supports interactive plot elements, allowing you to interact with your data directly from the dashboard. You can hover over data points, zoom in and out, and more.

### Enabling Interactivity

To enable interactive plot elements, you need to configure the plotter to use an interactive backend. Here is an example configuration:

```python
from visualization.plotter import Plotter

# Initialize the plotter with interactive backend
plotter = Plotter(backend='interactive')

# Add a scatter plot with interactive elements
plotter.add_plot('scatter', data=scatter_data, x='x', y='y', interactive=True)

# Display the dashboard
plotter.show()
```
