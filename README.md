# Weather Data Pipeline

An ETL pipeline in Python that collects live weather data.

## What it does
- **Extract:** fetches current temperature and rainfall from the Open-Meteo API
- **Transform:** keeps only the fields needed and renames them
- **Load:** saves each reading into a SQLite database
- Runs automatically every 16 minutes and skips duplicate readings

## Tech
Python, requests, SQLite, schedule

## How to run
1. Install the libraries: `pip install requests schedule`
2. Run the pipeline: `python get_weather.py`
3. View the saved data: `python check_weather.py`
