"""Shared application logic: no GUI imports (Weeks 4–6, 11, 14)."""
from dataclasses import dataclass
from datetime import datetime, timezone
import random
import sqlite3
from pathlib import Path

@dataclass
class Reading:
    timestamp: str
    temperature: float
    humidity: float

class Sensor:
    def __init__(self, seed=None):
        self.rng = random.Random(seed)

    def read(self, unusual=False):
        # Simulated values, not measurements from physical hardware.
        return Reading(datetime.now(timezone.utc).isoformat(),
                       round(self.rng.gauss(24, 1) + (12 if unusual else 0), 2),
                       round(self.rng.gauss(55, 3), 2))

class Store:
    def __init__(self, path=None):
        self.path = path if path is not None else Path(__file__).with_name('readings.db')
        with sqlite3.connect(self.path) as db:
            db.execute('CREATE TABLE IF NOT EXISTS readings (id INTEGER PRIMARY KEY, timestamp TEXT, temperature REAL, humidity REAL)')

    def add(self, reading):
        # Placeholders keep values separate from SQL commands.
        with sqlite3.connect(self.path) as db:
            db.execute('INSERT INTO readings(timestamp, temperature, humidity) VALUES (?, ?, ?)',
                       (reading.timestamp, reading.temperature, reading.humidity))

    def history(self):
        with sqlite3.connect(self.path) as db:
            return [Reading(*row) for row in db.execute('SELECT timestamp, temperature, humidity FROM readings ORDER BY id')]

def threshold_alert(reading):
    return reading.temperature > 30 or reading.humidity > 70

class AnomalyDetector:
    def __init__(self):
        from sklearn.ensemble import IsolationForest
        sensor = Sensor(seed=42)
        # Train on synthetic normal readings only, not the live history.
        training = [sensor.read() for _ in range(300)]
        self.model = IsolationForest(random_state=42, contamination=0.03)
        self.model.fit([[r.temperature, r.humidity] for r in training])

    def unusual(self, reading):
        # sklearn expects a matrix: one row, two features.
        return bool(self.model.predict([[reading.temperature, reading.humidity]])[0] == -1)
