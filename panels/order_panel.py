from datetime import datetime
from services.customer_service import get_customer_by_id
from services.order_service import get_all_orders, update_transport_status
from services.time_service import  get_reamaining_time


def order_panel():

    while True:

        print("\n=== ZAMÓWIENIA ===")
        print("1. W realizacji")
        print("2. Zrealizowane")
        print("3. Powrót")
        choice = input("Wybierz opcję: ")
        update_transport_status()

        if choice == "1":
            print("=== W REALIZACJI ===")
            orders =get_all_orders()
           
            if len(orders) == 0:

                print("Brak zamówień")

            else:
                
                active_order_found = False

                for order in orders:
                   if order[12] == "W realizacji":
                        customer = get_customer_by_id(order[1])
                        finish_time = order[11]
                        finish_time = datetime.strptime(
                            finish_time,
                            "%Y-%m-%d %H:%M:%S.%f"
                        )

                    
            

                        reamaining_time = get_reamaining_time(finish_time)

                        
                        active_order_found =True
                    
                        print(f"""

                

    === ZAMÓWIENIE NR {order[0]} ===

Klient: {customer[1]}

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
                        

        elif choice == "2":
            print("=== ZREALIZOWANE ZAMÓWIENIA ===")
            orders = get_all_orders()

            if len(orders) == 0:
        
                print("Brak zamówień")
        
            else:
                for order in orders:
                    if order[12] == "Zrealizowane":
                        customer = get_customer_by_id(order[1])

                        print(f"""
                    
    === ZAMÓWIENIE NR {order[0]} ===

Klient: {customer[1]}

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

      

        elif choice == "3":
            break

        else:
            print("Zła opcja")