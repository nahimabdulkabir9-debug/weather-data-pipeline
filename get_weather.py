import requests
import sqlite3
import schedule
import time
def run_pipeline():
#Extract
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 7.38,
        "longitude": 3.95,
        "current": "temperature_2m,precipitation",
    }

    response = requests.get(url, params=params)
    data = response.json()
    current = data["current"]

    clean = {"time": current["time"],
            "temperature": current["temperature_2m"],
            "rain": current["precipitation"]
    }

    conn = sqlite3.connect("weather.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS weather(
        time TEXT,
        temperature REAL,
        rain REAL
        )
    """)
    c.execute(
        "INSERT INTO weather(time, temperature, rain) VALUES (?,?,?)",
        (clean["time"], clean["temperature"], clean["rain"])
    )

    conn.commit()
    conn.close()

    print("Saved", clean)

schedule.every(16).minutes.do(run_pipeline)
run_pipeline()

while True:
    schedule.run_pending()
    time.sleep(1)