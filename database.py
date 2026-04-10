import sqlite3

def get_connection():
    return sqlite3.connect('metro_ticketing_system.db')


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT,
                        balance INTEGER NOT NULL
                    )''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS stations (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT UNIQUE ,
                        distance REAL NOT NULL
                    )''')


    cursor.execute('''CREATE TABLE IF NOT EXISTS fares (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        min_km REAL NOT NULL,
                        max_km REAL NOT NULL,
                        price INTEGER NOT NULL
                    )''')

    cursor.execute(""" CREATE TABLE IF NOT EXISTS tickets (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        user_id INTEGER,
                        source TEXT,
                        destination TEXT,
                        distance REAL,
                        fare INTEGER,
                        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)""")


    conn.commit()
    conn.close()



