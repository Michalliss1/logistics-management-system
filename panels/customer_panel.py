from services.customer_service import get_all_customers, get_customer_by_name


def customer_panel():

    while True:

        print("\n=== KLIENCI ===")

        print("1. Wyświetl klientów")
        print("2. Wyszukaj klienta")
        print("3. Powrót")

        choice = input("Wybierz opcję: ")

        if choice == "1":
            customers = get_all_customers()

            if len(customers) == 0:
                print("Brak klientów w bazie danych.")
            else:

                for customer in customers:
                    print(f"""
            Firma: {customer[1]}
            Osoba kontaktowa: {customer[2]}
            Telefon: {customer[3]}
            Miasto: {customer[4]}
            Login:  {customer[5]} 
            """) 

        elif choice == "2":

            company_name = input("Podaj nazwę firmy: ")

            customers =get_customer_by_name(company_name)
            if not customers:
                print("Nie znaleziono klienta.")
            else:
                for customer in customers:
                    print(f"""
        Firma: {customer[1]}
        Osoba kontaktowa: {customer[2]}
        Telefon: {customer[3]}
        Miasto: {customer[4]}
        Login:  {customer[5]} 
        """)  
                
                

        elif choice == "3":
            break

        else:
            print("Zła opcja: ")






  