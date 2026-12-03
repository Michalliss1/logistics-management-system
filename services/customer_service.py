from db.database import kursor, moja_baza
import sqlite3
def add_customer_to_db(customer):
    try:
        kursor.execute("""
        INSERT INTO customers(
            
            company_name,
            contact_person,
            phone,
            city,
            login,
            password

        )

        VALUES(?,?,?,?,?,?)

        """, 
        (
            customer.company_name,
            customer.contact_person,
            customer.phone,
            customer.city,
            customer.login,
            customer.password
        ))
        moja_baza.commit()
        return True
    except sqlite3.IntegrityError:

        print("Błąd: Login już istnieje. Wybierz inny login.")
        return False
   

def get_all_customers():

    kursor.execute("""
    SELECT * FROM customers
    """)
    customers = kursor.fetchall()

    return customers

def get_customer_by_name(company_name):
    kursor.execute("""
    SELECT * FROM customers where company_name = ?
    """,

    (company_name,)
    )

    customers = kursor.fetchall()
    return customers


def get_customer_by_id(customer_id):
    kursor.execute("""
    SELECT * FROM customers where id = ?
    """,

    (customer_id,)
    )

    customer = kursor.fetchone()
    return customer


def customer_login(login,password):

    kursor.execute("""
    SELECT * FROM customers WHERE login = ? AND password = ?

    """,

    (
        login,
        password

    ))

    customer = kursor.fetchone()

    return customer
                   
                   
    




