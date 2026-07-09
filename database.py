import sqlite3
import os
from datetime import datetime

DB_PATH = "database/poultry.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_path TEXT,
            disease TEXT,
            confidence REAL,
            severity TEXT,
            humidity REAL,
            temperature REAL,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_prediction(image_path, disease, confidence, severity, humidity=None, temperature=None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        INSERT INTO predictions (image_path, disease, confidence, severity, humidity, temperature, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (
        image_path,
        disease,
        confidence,
        severity,
        humidity,
        temperature,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))
    conn.commit()
    conn.close()

def get_all_predictions():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM predictions ORDER BY timestamp DESC")
    rows = c.fetchall()
    conn.close()
    return rows

def get_stats():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("SELECT COUNT(*) FROM predictions")
    total = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM predictions WHERE disease = 'healthy'")
    healthy = c.fetchone()[0]

    infected = total - healthy

    c.execute("SELECT disease, COUNT(*) as cnt FROM predictions GROUP BY disease ORDER BY cnt DESC LIMIT 1")
    row = c.fetchone()
    most_common = row[0].capitalize() if row else "N/A"

    conn.close()
    return {
        "total": total,
        "healthy": healthy,
        "infected": infected,
        "most_common": most_common
    }

def get_disease_counts():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT disease, COUNT(*) FROM predictions GROUP BY disease")
    rows = c.fetchall()
    conn.close()
    return {row[0]: row[1] for row in rows}

def get_weekly_trends():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        SELECT date(timestamp) as day, COUNT(*) as count
        FROM predictions
        GROUP BY day
        ORDER BY day DESC
        LIMIT 7
    """)
    rows = c.fetchall()
    conn.close()
    return rows
