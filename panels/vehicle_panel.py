from services.vehicle_service import get_all_vehicles

def vehicle_panel():

    while True:

        print("\n=== POJAZDY ===")
        print("1. Wyświetl pojazdy")
        print("2. Powrót")

        choice = input("Wybierz opcję: ")

        if choice == "1":

            vehicles = get_all_vehicles()

            if not vehicles:
                print("Brak pojazdów w bazie danych.")

            else:
                print("\nLista pojazdów:")

                for vehicle in vehicles:

                    print(f"""
        Rejestracja: {vehicle[1]}
        Marka: {vehicle[2]}
        Model: {vehicle[3]}
        Ładowność: {vehicle[4]}
        Status: {vehicle[5]}
        """)
                
               
                

        elif choice == "2":
            break

        else:
            print("Zła opcja")