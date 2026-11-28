
import sqlite3
import pandas as pd


# Connect to SQLite database
def get_connection():
    conn = sqlite3.connect("maintenance.db")
    return conn


# Create machines table
def create_table():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS machines (
            machine_id TEXT PRIMARY KEY,
            machine_name TEXT,
            department TEXT,
            temperature REAL,
            vibration REAL,
            pressure REAL,
            rpm INTEGER,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()


# Save machine data
def save_machines(df):
    conn = get_connection()

    for _, row in df.iterrows():
        conn.execute("""
            INSERT OR REPLACE INTO machines
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            row["Machine ID"],
            row["Machine Name"],
            row["Department"],
            row["Temperature (°C)"],
            row["Vibration (mm/s)"],
            row["Pressure (bar)"],
            row["RPM"],
            row["Status"]
        ))

    conn.commit()
    conn.close()


# Read machine data from database
def get_saved_machines():
    conn = get_connection()

    df = pd.read_sql_query(
        "SELECT * FROM machines", conn
    )

    conn.close()
    return df
