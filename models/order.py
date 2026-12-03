class Order:
    def __init__(self, order_id, customer, vehicle, start_city, end_city, cargo_type,weight, travel_hours,start_time,finish_time, status,vehicle_status):
        self.order_id = order_id
        self.customer = customer
        self.vehicle = vehicle
        self.start_city = start_city
        self.end_city = end_city
        self.cargo_type = cargo_type
        self.weight = weight
        self.travel_hours =travel_hours
        self.start_time = start_time
        self.finish_time = finish_time
        self.status = status
        self.vehicle_status = vehicle_status
    

    def show_info(self):
        print(f"""
        Numer zamówienia: {self.order_id}
        Klient: {self.customer[1]}
        Kierowca: {self.vehicle.driver.first_name} {self.vehicle.driver.last_name}
        Samochód o nr: {self.vehicle.registration}
        Start: {self.start_city}
        Koniec: {self.end_city}
        Czas zlecenia: { self.travel_hours}
        Godzina rozpoczęcia: {self.start_time}
        Godzina zakończenia: {self.finish_time}
        Status: {self.status}
        Status pojazdu: {self.vehicle_status}

        
        
        """)
      

    def change_status(self, new_status):
        self.status = new_status

