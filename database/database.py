import sqlite3
from pathlib import Path
from threading import Lock

DB_PATH = Path(__file__).resolve().parent / "ricetwin.db"
_lock = Lock()

def init_db():
    with sqlite3.connect(DB_PATH) as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS sensor_readings(id INTEGER PRIMARY KEY, temperature REAL, humidity REAL, soil_moisture REAL, water_level REAL, light_intensity REAL, timestamp TEXT);
        CREATE TABLE IF NOT EXISTS disease_predictions(id INTEGER PRIMARY KEY, disease TEXT, confidence REAL, image TEXT, timestamp TEXT);
        CREATE TABLE IF NOT EXISTS risk_history(id INTEGER PRIMARY KEY, environmental_risk REAL, disease_risk REAL, combined_risk REAL, risk_level TEXT, timestamp TEXT);
        CREATE TABLE IF NOT EXISTS actuator_events(id INTEGER PRIMARY KEY, actuator TEXT, state TEXT, reason TEXT, timestamp TEXT);
        """)

def execute(sql, params=()):
    with _lock, sqlite3.connect(DB_PATH) as c: c.execute(sql, params); c.commit()

def query(sql, params=()):
    with _lock, sqlite3.connect(DB_PATH) as c:
        c.row_factory=sqlite3.Row
        return [dict(r) for r in c.execute(sql, params).fetchall()]
