class Customer:
    def __init__(self,company_name,contact_person,phone,city,login,password):
        self.company_name = company_name
        self.contact_person = contact_person
        self.phone = phone
        self.city = city
        self.login = login
        self.password = password



    def show_info(self):
        print(f"""
            Firma: {self.company_name}
            Osoba kontaktowa: {self.contact_person}
            Telefon: {self.phone}
            Miasto: {self.city}
            """)
