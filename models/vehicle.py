class Vehicle:
    def __init__(self,registration,brand,model,capacity,status,driver):
        self.registration = registration
        self.brand = brand
        self.model = model
        self.capacity = capacity
        self.status = status
        self.driver = driver

    def show_info(self):

        print(f"""
    Samochód: {self.brand} {self.model}
    Rejestracja: {self.registration}
    Ładowność: {self.capacity}
    Kierowca: {self.driver.first_name} {self.driver.last_name}
    Status: {self.status}
    """)

    def show_status(self):
        print(f"Status: {self.status}")

    def change_status(self,new_status):
        self.status =  new_status
