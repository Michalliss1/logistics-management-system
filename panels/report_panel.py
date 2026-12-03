from services.order_service import get_all_orders

def report_panel():
    while True:
   
        print("\n=== RAPORTY ===")
        print("1. Statystyka zamówień")
        print("2. Powrót")

        choice = input("Wybierz opcję: ")

        if choice == "1":
            print("Statystyka zamówień")

            orders = get_all_orders()

            if len(orders) == 0:
                    
                            print("Brak zamówień")

            else:
                orders = get_all_orders()
                total_orders =len(orders)
               

                completed = 0
                in_progress = 0
                for order in orders:
                    
                    if order[12] == "Zrealizowane":
                        completed += 1
                    elif order[12] == "W realizacji":
                        in_progress += 1

                print(f"Wszystkich zamówień: {total_orders}")
                print(f"Zrealizowanych: {completed}")
                print(f"W realizacji: {in_progress}")
           

        elif choice == "2":
            break

        else:
            print("Zła opcja")
