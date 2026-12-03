class Employee:
    def __init__(self,first_name,last_name,phone,salary,working_hours,status):
        self.first_name = first_name
        self.last_name = last_name      
        self.phone =  phone
        self.salary = salary
        self.working_hours = working_hours
        self.status = status


    def introduce(self):
        print(f"Nazywam się: {self.first_name} {self.last_name}")

    def show_salary(self):
        print(f"Zarobki: {self.salary}")

    def show_working_hours(self):
        print(f"Godziny pracy:  {self.working_hours}")
        

    def add_working_hours(self,hours):
        self.working_hours += hours

  




