from datetime import datetime,timedelta

def order_time(travel_hours):

    start_time  = datetime.now()
    
    finish_time = start_time + timedelta(hours=travel_hours)

    return start_time, finish_time

   

routes = {

    ("Gdańsk", "Warszawa"): 0.05,

    ("Gdańsk", "Kraków"): 8,

    ("Warszawa", "Poznań"): 4,

    ("Poznań", "Wrocław"): 3,

    ("Kraków", "Wrocław"): 4

}


def get_transport_time(start_city,end_city):
    route = (start_city,end_city)

    return routes[route]


def get_reamaining_time(finish_time):
    current_time = datetime.now()

  

    reamaining_time = finish_time - current_time
    reamaining_time = str(reamaining_time).split(".")[0]
    return reamaining_time