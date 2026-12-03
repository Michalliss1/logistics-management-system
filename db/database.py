import sqlite3

moja_baza =  sqlite3.connect("logistics.db")

kursor = moja_baza.cursor()


def create_customers_tables():

    kursor.execute("""
    CREATE TABLE IF NOT EXISTS customers(
        id INTEGER PRIMARY KEY,
        company_name TEXT,
        contact_person TEXT,
        phone TEXT,
        city TEXT,
        login TEXT UNIQUE,
        password TEXT 
    )
        
    """)
    moja_baza.commit()

create_customers_tables()


def create_employees_table():
    kursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT,
        last_name TEXT,
        phone TEXT,
        salary REAL,
        working_hours INTEGER,
        status TEXT
    )
    """)

    moja_baza.commit()


create_employees_table()

def create_vehicles_table():
    kursor.execute("""
    CREATE TABLE IF NOT EXISTS vehicles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        registration TEXT,
        brand TEXT,
        model TEXT,
        capacity INTEGER,
        status TEXT,
        driver_id INTEGER
    )
    """)

    moja_baza.commit()

create_vehicles_table()

def create_orders_table():


    kursor.execute("""

    CREATE TABLE IF NOT EXISTS orders(
        id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        vehicle_registration TEXT,
        driver_name TEXT,
        driver_phone TEXT,
        start_city TEXT,
        end_city TEXT,
        cargo_type TEXT,
        weight INTEGER,
        travel_hours INTEGER,
        start_time TEXT,
        finish_time TEXT,
        status TEXT,
        vehicle_status TEXT,
        driver_id INTEGER
    )

    """)

    moja_baza.commit()

create_orders_table()





