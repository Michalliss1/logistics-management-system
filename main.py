


from panels.admin_panel import admin_panel
from panels.client_panel import client_panel

from services.order_service import  update_transport_status

from db.seed import seed_employees, seed_vehicles

seed_vehicles()
seed_employees()
update_transport_status()

while True:

   
    print("1. Panel administratora")
    print("2. Panel klienta")
    print("3. Wyjście")

    main_choice = input("Wybierz opcję: ")

    if main_choice == "1":
        admin_panel()

    elif main_choice == "2":
        client_panel()
    
    elif main_choice == "3":
        break
    else:

        print("Wybierz opcję od 1 do 3")






     



        
    





   
    







