import sqlite3
from datetime import datetime


DATABASE_NAME = "healthassist.db"


def create_database():
    """Create the database and predictions table."""

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            age INTEGER,
            blood_pressure INTEGER,
            cholesterol INTEGER,
            bmi REAL,
            prediction INTEGER,
            probability REAL,
            created_at TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_prediction(
    age,
    blood_pressure,
    cholesterol,
    bmi,
    prediction,
    probability
):
    """Save a prediction to the database."""

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO predictions
        (
            age,
            blood_pressure,
            cholesterol,
            bmi,
            prediction,
            probability,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        age,
        blood_pressure,
        cholesterol,
        bmi,
        prediction,
        probability,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def get_predictions():
    """Get all prediction history."""

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            age,
            blood_pressure,
            cholesterol,
            bmi,
            prediction,
            probability,
            created_at
        FROM predictions
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records