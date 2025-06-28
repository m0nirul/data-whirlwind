# Data Whirlwind

A dynamic data visualization tool for real-time insights.

## Features
- Real-time data ingestion
- Customizable dashboards
- Interactive plot elements

## Project Structure
- `main.py`: Entry point of the application.
- `config.py`: Configuration settings.
- `data_processing/`: Module for data ingestion, validation, and transformation.
  - `ingest.py`: Handles real-time data ingestion.
  - `validators.py`: Contains data validation logic.
  - `transformers.py`: Transforms data into a suitable format.
- `visualization/`: Module for creating visualizations.
  - `plotter.py`: Handles the creation of interactive plots.

## Installation

To install the project, run:

```bash
pip install -r requirements.txt
```

## Usage

To run the application, execute:

```bash
python main.py
```
