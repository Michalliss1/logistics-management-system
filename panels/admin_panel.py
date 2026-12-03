
from panels.employee_panel import employee_panel
from panels.vehicle_panel import vehicle_panel
from panels.order_panel import order_panel
from panels.customer_panel import customer_panel
from panels.report_panel import report_panel
from services.order_service import update_transport_status

def admin_panel():
     while True:

        print("\n=== PANEL ADMINISTRATORA ===")
        print("1. Zarządzanie klientami")
        print("2. Zarządzanie pracownikami")
        print("3. Zarządzanie pojazdami")
        print("4. Zarządzanie zamówieniami")
        print("5. Raporty")
        print("6. Powrót")

        choice = input("Wybierz opcję: ")

        update_transport_status()

        if choice == "1":

            customer_panel()

        elif choice == "2":
            employee_panel()

        elif choice == "3":
            vehicle_panel()

        elif choice == "4":
            order_panel()

        elif choice == "5":
            report_panel()

        elif choice == "6":
            break

        else:
            print("Wybierz opcję od 1 do 6")