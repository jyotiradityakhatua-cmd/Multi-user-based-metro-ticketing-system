from database import get_connection
from config import DEFAULT_BALANCE

def create_user(name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users (name,balance) VALUES (?,?)",
        (name,DEFAULT_BALANCE)
    )
    
    conn.commit()
    user_id = cursor.lastrowid
    conn.close()

    return user_id


def get_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user= cursor.fetchone()

    conn.close()
    return user 


def get_balance(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT balance FROM users WHERE id = ?",(user_id,))
    result = cursor.fetchone()


    conn.close()
    return result[0] if result else None

def update_balance(user_id, new_balance):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET balance = ? WHERE id = ?", (new_balance,user_id,))
    conn.commit()
    conn.close()


def insert_station():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM stations")
    count = cursor.fetchone()[0]

    if count == 0:
        stations=[("Station A",0),
                  ("Station B",10),
                  ("Station C", 25),
                  ("Station D", 60),
                  ("Station E", 120)
        ]


        cursor.executemany("INSERT INTO stations (name, distance) VALUES (?,?)",stations)

    conn.commit()
    conn.close()

def get_station_distance(name):
    conn = get_connection()
    cursor= conn.cursor()


    cursor.execute("SELECT distance FROM stations WHERE name = ?",(name,))
    result= cursor.fetchone()


    conn.close()
    return result[0] if result else None


def list_stations():
    conn= get_connection()
    cursor= conn.cursor()

    cursor.execute("SELECT name FROM stations")
    stations= cursor.fetchall()

    conn.close()
    return[s[0] for s in stations]

def insert_fare():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM fares")
    count = cursor.fetchone()[0]

    if count == 0:
        fares = [
            (0, 20, 20),
            (21, 50, 50),
            (51, 100, 100),
            (101, 1000, 150)
        ]

        cursor.executemany(
            "INSERT INTO fares (min_km, max_km, price) VALUES (?,?,?)",
            fares
        )

    conn.commit()
    conn.close()


def get_fare(distance):
    conn = get_connection()
    cursor= conn.cursor()

    cursor.execute(""" SELECT price FROM fares WHERE ? BETWEEN min_km and max_km """,(distance,))

    result = cursor.fetchone()
    conn.close()

    return result[0] if result else None

def recharge_balance(user_id, amount):
    balance = get_balance(user_id)

    if balance is None:
        return "User not fund"

    new_balance = balance + amount
    update_balance(user_id, new_balance)
    
    return f"Recharge successful , New Balance : ₹{new_balance}"
    
def add_ticket(user_id, source, destination, distance, fare):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tickets (user_id, source, destination, distance, fare)
        VALUES (?, ?, ?, ?, ?)
    """, (user_id, source, destination, distance, fare))

    conn.commit()
    conn.close()

def get_ticket_history(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(""" 
        SELECT source, destination, fare, timestamp 
        FROM tickets
        WHERE user_id = ?
        ORDER BY timestamp DESC
    """, (user_id,))

    tickets = cursor.fetchall()
    conn.close()

    return tickets