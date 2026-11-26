import sqlite3

conn = sqlite3.connect("weather.db")
c = conn.cursor()
c.execute("SELECT * from weather")
rows = c.fetchall()

for row in rows:
    print(row)

conn.close