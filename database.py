import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('flights.db')
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS reservations (
                id INTEGER PRIMARY KEY,
                   passenger_name TEXT,
                   flight_number TEXT,
                   departure TEXT,
                   arrival TEXT,
                   date TEXT,
                   seat TEXT 
                   )
                   ''')
    conn.commit()
    conn.close()

def add_reservation(data):
    conn = sqlite3.connect('flights.db')
    cursor = conn.cursor()
    cursor.execute('''
    INSERT INTO reservations
                   (passenger_name, flight_number, departure, arrival, date, seat)
                   VALUES (?, ?, ?, ?, ?, ?)
                  ''', data)
    conn.commit()
    conn.close()

def get_reservations():
    conn = sqlite3.connect('flights.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM reservations')
    result = cursor.fetchall()
    conn.close()
    return result

def delete_reservation(reservation_id):
    conn = sqlite3.connect("flights.db")
    cursor = conn.cursor()
    cursor.execute('DELETE FROM reservations WHERE id = ?', (reservation_id,))
    conn.commit()
    conn.close()