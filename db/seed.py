from db.database import kursor, moja_baza
def seed_employees():
    employees = kursor.execute(
        "SELECT * FROM employees"
    ).fetchall()

    if len(employees) == 0:

        kursor.execute("""
        INSERT INTO employees(
            first_name,
            last_name,
            phone,
            salary,
            working_hours,
            status
        )
        VALUES
        ('Jan','Kowalski','123456789',7000,160,'Dostępny'),
        ('Adam','Nowak','234567891',7200,168,'Dostępny'),
        ('Piotr','Wiśniewski','345678912',6900,155,'Dostępny'),
        ('Marek','Zieliński','456789123',7400,170,'Dostępny'),
        ('Tomasz','Lewandowski','567891234',7100,162,'Dostępny')
        """)

        moja_baza.commit()


def seed_vehicles():
    vehicles = kursor.execute(
        "SELECT * FROM vehicles"
    ).fetchall()

    if len(vehicles) == 0:

        kursor.execute("""
        INSERT INTO vehicles(
            registration,
            brand,
            model,
            capacity,
            status,
            driver_id
        )
        VALUES
        ('GD12345','Scania','R450',3500,'Dostępny',1),
        ('GD23456','Volvo','FH16',12000,'Dostępny',2),
        ('GD34567','MAN','TGX',10000,'Dostępny',3),
        ('GD45678','DAF','XF',24000,'Dostępny',4),
        ('GD56789','Mercedes','Actros',18000,'Dostępny',5)
        """)


        moja_baza.commit()