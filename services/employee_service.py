
from db.database import kursor, moja_baza



def get_all_employees():
    kursor.execute(
        "SELECT * FROM employees"
    )
    employees = kursor.fetchall()
    return employees



def update_driver_status(employee_id, status):
    kursor.execute(
        """
        UPDATE employees
        SET status = ?
        WHERE id = ?
        """,
        (status, employee_id)
    )

    moja_baza.commit()


def get_employee_by_id(employee_id):
    kursor.execute(
        """
        SELECT * FROM employees
        WHERE id = ?
        """,
        (employee_id,)
    )

    employee = kursor.fetchone()

    return employee


def get_available_drivers():
    kursor.execute(
        """
        SELECT * FROM employees
        WHERE status = ?
        """,
        ("Dostępny",)
    )
    employees = kursor.fetchall()
    return employees



