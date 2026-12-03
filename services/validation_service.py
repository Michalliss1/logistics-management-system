from services.vehicle_service import get_all_vehicles
from db.database import kursor
def validate_empty_field(value):
    if not value.strip():
        raise ValueError("Pole nie może być puste.")

def validate_route_choice(route_choice):
    if route_choice not in ["1", "2", "3", "4", "5"]:
        raise ValueError("Nieprawidłowy wybór trasy. Wybierz od 1 do 5.")

def validate_phone_number(phone):

    validate_empty_field(phone)

    if not phone.isdigit():
        raise ValueError("Numer telefonu musi zawierać tylko cyfry.")
    if len(phone) < 9 :
        raise ValueError("Numer telefonu musi mieć co najmniej 9 cyfr.")


def validate_login(login):
    validate_empty_field(login)

    if len(login) < 5:
        raise ValueError("Login musi mieć co najmniej 5 znaków.")

    kursor.execute("""SELECT * FROM customers WHERE login = ?""", (login,))
    if kursor.fetchone():
        raise ValueError("Login już istnieje. Wybierz inny login.")

def validate_password(password):
    validate_empty_field(password)

    if len(password) < 5:
        raise ValueError("Hasło musi mieć co najmniej 5 znaków.")
    if not any(char.isalpha() for char in password):
        raise ValueError("Hasło musi zawierać co najmniej jedną literę.")
    if not any(char.isdigit() for char in password):
        raise ValueError("Hasło musi zawierać co najmniej jedną cyfrę.")
    if not any(not char.isalnum() for char in password):
        raise ValueError("Hasło musi zawierać co najmniej jeden znak specjalny.")


def validate_weight(weight):
    try:
        weight = int(weight)

    except ValueError:
        raise ValueError("Waga musi być liczbą.")
    max_capacity = 0

    vehicles = get_all_vehicles()
    for vehicle in vehicles:
        if vehicle[4] > max_capacity:
            max_capacity = vehicle[4]
            
    if weight <= 0:
        raise ValueError("Waga musi być większa od zera.")
    if weight > max_capacity:
        raise ValueError("Waga przekracza maksymalną pojemność.")


def get_valid_input(prompt, validator):
    while True:
        try:
            value = input(prompt)
            validator(value)
            return value
        except ValueError as error: 
            print(error)
