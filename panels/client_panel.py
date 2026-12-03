from panels.customer_account_panel import customer_account_panel
from services.validation_service import *
from models.customer import Customer
from services.order_service import get_orders_by_customer
from services.customer_service import add_customer_to_db
from services.customer_service import customer_login

from datetime import datetime


def client_panel():


    while True:
    
        print("\n=== PANEL KLIENTA ===")

        print("1. Rejestracja")
        print("2. Logowanie")
        print("3. Powrót")

        client_choice = input("Wybierz opcję: ")


        if client_choice == "1":
            while True:
                try:
                    company_name = get_valid_input("Podaj nazwę firmy (0 - powrót): ", validate_empty_field)
                    
                    if company_name == "0":
                        break
                   

                
                    contact_person = get_valid_input("Podaj osobę kontaktową: ", validate_empty_field)

                    
                    phone = get_valid_input("Podaj numer telefonu: ", validate_phone_number)
                   
                    city = get_valid_input("Podaj miasto: ", validate_empty_field)
                         
                    login = get_valid_input("Podaj login: ", validate_login)
                    
                    password = get_valid_input("Podaj hasło: ", validate_password)
                    

                except ValueError as error:
                    print(f"Błąd: {error}")
                    continue
                
                
              
          


                customer =Customer(
                    company_name, 
                    contact_person, 
                    phone, 
                    city,
                    login,
                    password

                )


                result = add_customer_to_db(customer)
                if result is True:
                    print("Klient został zarejestrowany.")
                    break
                else:
                    print("Rejestracja nie powiodła się. Spróbuj ponownie.")
                    continue

        
        elif client_choice == "2":
            login = get_valid_input("Login (0 - powrót): ", validate_empty_field)  
          
            if login == "0":
                continue
            
            password = get_valid_input("Password: ", validate_empty_field)  

            user = customer_login(login,password)

            if  user:
                login_time = datetime.now().strftime("%H:%M")
                orders = get_orders_by_customer(user[0])
                print(f"""

================================

Witaj {user[1]}!

Godzina logowania: {login_time}

Zlecenia w realizacji: {len(orders)}

================================

""")
                customer_account_panel(user)
                
            else:
                print("Błędny login lub hasło")

        elif client_choice == "3":
            break

        else:
                    print("Zła opcja")
