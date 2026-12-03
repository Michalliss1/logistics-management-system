from datetime import datetime

from models.order import Order

from services.order_service import order_to_db, get_orders_by_customer, update_transport_status

from services.time_service import order_time, get_transport_time, get_reamaining_time

from services.validation_service import *

from services.employee_service import get_employee_by_id, update_driver_status

from services.vehicle_service import update_vehicle_status, get_available_vehicles

def customer_account_panel(user):


    while True:

        print("\n=== KONTO KLIENTA ===")

        print("1. Moje dane")
        print("2. Moje zamówienia")
        print("3. Złóż zamówienie")
        print("4. Wyloguj")

        customer_panel_choice = input("Wybierz opcję: ")

        if customer_panel_choice == "1":

            print(f"""
Firma: {user[1]}
Osoba kontaktowa: {user[2]}
Telefon: {user[3]}
Miasto: {user[4]}
Login: {user[5]}
""")

        elif customer_panel_choice == "2":

            while True:

                print("\n=== MOJE ZAMÓWIENIA ===")
                print("1. W realizacji")
                print("2. Zrealizowane")     
                print("3. Powrót")

                order_choice = input("Wybierz opcję: ")
                update_transport_status()
                if order_choice == "1":
                    
                    orders = get_orders_by_customer(user[0])

                    if len(orders) == 0:
                    
                        print("Brak zamówień")

                    else:
                        active_order_found = False

                        for index, order in enumerate(orders, start=1):
                            if order[12] != "W realizacji":
                                continue

                            finish_time = order[11]

                            finish_time = datetime.strptime(
                                finish_time,
                                "%Y-%m-%d %H:%M:%S.%f"
                            )

                        
                            reamaining_time = get_reamaining_time(finish_time)

                            active_order_found = True
                            
                            print(f"""
 
                 
 
     === ZAMÓWIENIE NR {index} ===
 

 Pojazd: {order[2]}
 
 Kierowca: {order[3]}
 
 Telefon kierowcy: {order[4]}
 
 Trasa: {order[5]} -> {order[6]}
 
 Ładunek: {order[7]}
 
 Waga: {order[8]} kg
 
 Czas transportu: {order[9]} h
 
 Rozpoczęto: {str(order[10]).split(".")[0]}
 
 Zakończy się: {str(order[11]).split(".")[0]}
 
 Pozostało: {reamaining_time} h
 
 Status: {order[12]}
 
 
""")
                        if active_order_found == False:
                            print("Brak zamówień w realizacji")
                    

                elif order_choice == "2":
                   

                    print("=== ZREALIZOWANE ZAMÓWIENIA ===")
              
                    orders =get_orders_by_customer(user[0])

                    if len(orders) == 0:
                        print("Brak zamówień")

                    else:
                       
                                                    
                        for index, order in enumerate(orders,start=1):   
                            if order[12] =="Zrealizowane":
                                                    
                                print(f"""
                                                   
                                   === ZAMÓWIENIE NR {index} ===
                               
                              
                               
                               Pojazd: {order[2]}
                               
                               Kierowca: {order[3]}
                               
                               Telefon kierowcy: {order[4]}
                               
                               Trasa: {order[5]} -> {order[6]}
                               
                               Ładunek: {order[7]}
                               
                               Waga: {order[8]} kg
                               
                               Czas transportu: {order[9]} h
                               
                               Rozpoczęto: {str(order[10]).split(".")[0]}
                               
                               Zakończono: {str(order[11]).split(".")[0]}
                               
                               Status: {order[12]}
                               
                               """)
                elif order_choice == "3":
                    break

                else:
                    print("Zły wybór")

        elif customer_panel_choice == "3":

            print("1. Gdańsk -> Warszawa")
            print("2. Gdańsk -> Kraków")
            print("3. Warszawa -> Poznań")
            print("4. Poznań -> Wrocław")
            print("5. Kraków -> Wrocław")

            route_choice = get_valid_input("Wybierz opcję: ", validate_route_choice)

            if route_choice == "1":

                start_city = "Gdańsk"
                end_city = "Warszawa"

            elif route_choice == "2":

                start_city = "Gdańsk"
                end_city = "Kraków"

            elif route_choice == "3":

                start_city = "Warszawa"
                end_city = "Poznań"

            elif route_choice == "4":

                start_city = "Poznań"
                end_city = "Wrocław"

            elif route_choice == "5":

                start_city = "Kraków"
                end_city = "Wrocław"

            cargo_type = get_valid_input("Rodzaj ładunku: ", validate_empty_field)

            
            weight = get_valid_input("Waga ładunku (kg): ", validate_weight)
            weight = int(weight)
            order_id = None

            free_vehicle = None

            available_vehicles = get_available_vehicles()

            for vehicle in available_vehicles:
                if vehicle[4] >= weight:
                    free_vehicle = vehicle
                    break
            travel_hours = get_transport_time(start_city,end_city)
            start_time, finish_time = order_time(travel_hours)
            reamaining_time = get_reamaining_time(finish_time)
            if free_vehicle:
                driver = get_employee_by_id(
                    free_vehicle[6]
                )
                order = Order(
                    order_id,
                    user,
                    free_vehicle,
                    start_city,
                    end_city,
                    cargo_type,
                    weight,
                    travel_hours,
                    start_time,
                    finish_time,
                    "W realizacji",
                    "W trasie"
                )

                


               
                print(f"""

    === PODSUMOWANIE ZAMÓWIENIA ===

    Trasa: {start_city} -> {end_city}

    Ładunek: {cargo_type}

    Waga: {weight} kg

    Pojazd: {free_vehicle[1]}

    Status pojazdu: {free_vehicle[5]}

    Kierowca: {driver[1]} {driver[2]}

    Czas transportu: {travel_hours} h

    Rozpoczęto: {start_time.strftime('%H:%M')}
    Zakończy się o: {finish_time.strftime('%H:%M')}

    Pozostało: {reamaining_time} h

    """)
                confirm = input("Czy wszystkie dane są poprawne? (t/n): ")

                if confirm.lower() == "t":
                    order_to_db(order)

                    update_vehicle_status(
                        free_vehicle[1],
                        "W trasie"
                    )


                    update_driver_status(
                        free_vehicle[6],
                        "Zajęty"
                    )

                    print("Zamówienie zostało utworzone")
                else:

                    print("Powrót do formularza")

                    continue
        

            else:

                print("Brak dostępnych pojazdów")


        

          

        elif customer_panel_choice == "4":

            print("Wylogowano!!!")
            return

        else:

            print("Wybierz od 1 do 4")