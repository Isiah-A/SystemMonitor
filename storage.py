import sqlite3

DB_FILE = "usage.db"

def create_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS metrics (
        timestamp REAL,
        cpu REAL,
        memory REAL,
        disk REAL,
        network_sent REAL,
        network_recv REAL
        )''')
    conn.commit()
    conn.close()

def save_usage(usage):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO usage VALUES (?, ?, ?, ?, ?, ?)",
        (usage["timestamp"], usage["cpu"], usage["memory"], usage["disk"], usage["network_sent"], usage["network_recv"]))
    conn.commit()
    conn.close()
