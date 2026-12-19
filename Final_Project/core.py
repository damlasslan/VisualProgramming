"""Shared application logic: no GUI imports (Weeks 4-6, 11, 13)."""
from datetime import datetime, timezone  # tools for the current date and time
import os  # helpers for file paths
import random  # random numbers for the simulated sensor
import sqlite3  # Python's built-in SQLite database (Week 11)

DEFAULT_DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "readings.db")  # readings.db next to this file


class Reading:  # one measurement: time, temperature and humidity (Week 5)
    def __init__(self, timestamp, temperature, humidity):  # runs when a Reading is created
        self.timestamp = timestamp  # ISO text such as 2027-03-01T10:00:00+00:00
        self.temperature = temperature  # degrees Celsius
        self.humidity = humidity  # percent

    def to_dict(self):  # a dictionary version, handy for pandas tables
        return {"timestamp": self.timestamp, "temperature": self.temperature, "humidity": self.humidity}  # key: value pairs

    def __eq__(self, other):  # two readings are equal when all their values are equal
        return isinstance(other, Reading) and self.to_dict() == other.to_dict()  # compare the dictionaries

    def __repr__(self):  # how the reading looks when printed inside a list
        return f"Reading({self.timestamp!r}, {self.temperature}, {self.humidity})"  # !r adds quotes around the text


class Sensor:  # a simulated sensor: no hardware needed
    def __init__(self, seed=None):  # the same seed always gives the same numbers
        self.rng = random.Random(seed)  # this sensor's own random number generator

    def read(self, unusual=False):  # make one new reading; unusual=True adds a spike
        now = datetime.now(timezone.utc).isoformat()  # current time as text
        temperature = round(self.rng.gauss(24, 1) + (12 if unusual else 0), 2)  # about 24 C, or about 36 C for a spike
        humidity = round(self.rng.gauss(55, 3), 2)  # about 55 %
        return Reading(now, temperature, humidity)  # simulated values, not real measurements


class Store:  # saves readings in an SQLite database file (Week 11)
    def __init__(self, path=None):  # path=None means: use readings.db next to this file
        self.path = path if path is not None else DEFAULT_DB  # remember which file to use
        with sqlite3.connect(self.path) as db:  # open (or create) the database file
            db.execute("CREATE TABLE IF NOT EXISTS readings (id INTEGER PRIMARY KEY, timestamp TEXT, temperature REAL, humidity REAL)")  # make the table on the first run

    def add(self, reading):  # save one reading
        with sqlite3.connect(self.path) as db:  # with saves the change when the block ends
            db.execute("INSERT INTO readings(timestamp, temperature, humidity) VALUES (?, ?, ?)",  # ? placeholders keep values out of the SQL text
                       (reading.timestamp, reading.temperature, reading.humidity))  # the three values for the placeholders

    def history(self):  # return every saved reading, oldest first
        with sqlite3.connect(self.path) as db:  # open the database
            rows = db.execute("SELECT timestamp, temperature, humidity FROM readings ORDER BY id").fetchall()  # list of tuples
        return [Reading(*row) for row in rows]  # *row unpacks each tuple into the three arguments


def threshold_alert(reading):  # the simple rule (Week 2): too hot or too humid
    return reading.temperature > 30 or reading.humidity > 70  # True means alert


class AnomalyDetector:  # a ready-made AI model used as a black box (Week 13)
    def __init__(self):  # train the model once when the detector is created
        from sklearn.ensemble import IsolationForest  # import here so the rest works even without scikit-learn
        sensor = Sensor(seed=42)  # a fixed seed gives the same training data every time
        training = [sensor.read() for _ in range(300)]  # 300 normal simulated readings, not the live history
        self.model = IsolationForest(random_state=42, contamination=0.03)  # expect about 3 % unusual points
        self.model.fit([[r.temperature, r.humidity] for r in training])  # learn from rows of two features

    def unusual(self, reading):  # ask the model about one reading
        answer = self.model.predict([[reading.temperature, reading.humidity]])[0]  # one row, two features; 1 normal, -1 anomaly
        return bool(answer == -1)  # True when the model calls it an anomaly
