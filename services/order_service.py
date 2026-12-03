
from datetime import datetime

from db.database import kursor, moja_baza
from services.vehicle_service import update_vehicle_status
from services.employee_service import get_employee_by_id, update_driver_status


def order_to_db(order):
   
    driver = get_employee_by_id(
        order.vehicle[6]
    )
  
    kursor.execute("""
    INSERT INTO orders(

        customer_id,
        vehicle_registration,
        driver_name,
        driver_phone,
        start_city,
        end_city,
        cargo_type,
        weight,
        travel_hours,
        start_time,
        finish_time,
        status,
        vehicle_status,
         driver_id
    )
    VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """,
    (
        
        order.customer[0],
        order.vehicle[1],
        f"{driver[1]} {driver[2]} ({driver[3]})",
        driver[3],
        order.start_city,
        order.end_city,
        order.cargo_type,
        order.weight,
        order.travel_hours,
        order.start_time,
        order.finish_time,
        order.status,
        order.vehicle_status,
        order.vehicle[6] 
    ))
    moja_baza.commit()

def update_order_status(order_id, status):
    kursor.execute(""" UPDATE orders SET status= ? WHERE id = ? """, (status,order_id))

    moja_baza.commit()

def get_all_orders():

    kursor.execute("""SELECT * FROM orders""")

    orders = kursor.fetchall()

    return orders


def get_orders_by_customer(customer_id):
   
    kursor.execute("""
    SELECT * FROM orders WHERE customer_id =? """,
    (customer_id,))

    orders = kursor.fetchall()

    return orders


def update_transport_status():

    orders = get_all_orders()

    for order in orders:

        if order[12] == "W realizacji":

            finish_time = datetime.strptime(
                order[11],
                "%Y-%m-%d %H:%M:%S.%f"
            )

            if finish_time <= datetime.now():

                update_order_status(
                    order[0],
                    "Zrealizowane"
                )

                update_vehicle_status(
                    order[2],
                    "Dostępny"
                )

                update_driver_status(
                    order[14],
                    "Dostępny"
                )
   