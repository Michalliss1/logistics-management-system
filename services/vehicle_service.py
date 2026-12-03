from db.database import kursor, moja_baza



def get_all_vehicles():
    kursor.execute(
        "SELECT * FROM vehicles"
    )

    vehicles = kursor.fetchall()
    return vehicles
    
    

def update_vehicle_status(registration, status):
    kursor.execute(
        """
        UPDATE vehicles
        SET status = ?
        WHERE registration = ?
        """,
        (status, registration)
    )

    moja_baza.commit()



def get_available_vehicles():
    kursor.execute(
        """
        SELECT * FROM vehicles
        WHERE status = ?
        """,
        ("Dostępny",)
    )

    vehicles = kursor.fetchall()
    return vehicles

def get_vehicle_by_registration(registration):
    kursor.execute(
        """
        SELECT * FROM vehicles
        WHERE registration = ?
        """,
        (registration,)
    )

    vehicle = kursor.fetchone()
    return vehicle