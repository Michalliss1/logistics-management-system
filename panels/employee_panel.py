from services.employee_service import get_all_employees
def employee_panel():

    while True:

        print("\n=== KIEROWCY ===")
        print("1. Wyświetl kierowców")
        print("2. Powrót")

        choice = input("Wybierz opcję: ")

        if choice == "1":
            employees = get_all_employees()
            for employee in employees:
                print(f"""
    Imię: {employee[1]}
    Nazwisko: {employee[2]}
    Telefon: {employee[3]}
    Pensja: {employee[4]}
    Godziny pracy: {employee[5]}
    Status: {employee[6]}
    """)

        elif choice == "2":

            break

        else:
                    print("Zła opcja")